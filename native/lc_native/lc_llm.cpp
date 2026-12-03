// lc_native: llama.cpp chat models for translation (see lc_native.h). Built without llama.cpp (LC_LLAMA off), the
// functions are stubs: lc_llm_available() returns 0 and lc_llm_load() fails.
#include "lc_native.h"   // not lc_internal.h: it pulls in miniaudio and windows.h

#include <algorithm>
#include <atomic>
#include <chrono>
#include <cstdio>
#include <cstring>
#include <string>
#include <thread>
#include <vector>

// Recognition runs at the moment (lc_whisper_full, or lc_asr_busy from faster-whisper): a translation that yields
// waits between tokens, so it never holds up the captions on a shared GPU.
std::atomic<int> g_lc_asr_busy{0};

#ifdef LC_HAVE_LLAMA

#include "ggml-backend.h"
#include "llama.h"

#include <mutex>

void               LcGgmlLog(enum ggml_log_level level, const char * text, void * user);   // lc_native.cpp
ggml_backend_dev_t LcGetGpuDevice(int index);                                               // lc_native.cpp

struct lc_llm {
    llama_model *            model = nullptr;
    llama_context *          ctx   = nullptr;
    const llama_vocab *      vocab = nullptr;
    llama_sampler *          smpl  = nullptr;
    std::vector<llama_token> cached;   // the tokens whose keys and values are in the context, from position 0
    std::atomic<int>         abort{0};
    int                      n_batch = 512;
};

namespace {

std::once_flag g_llama_once;

void EnsureLlama() {
    std::call_once(g_llama_once, [] {
        llama_log_set(LcGgmlLog, nullptr);
        llama_backend_init();
    });
}

void SetError(char * err, int32_t len, const std::string & msg) {
    if (err && len > 0) snprintf(err, (size_t) len, "%s", msg.c_str());
}

// Tokens of a prompt; special tokens written as text (<|im_start|>, <start_of_turn>) become their ids.
std::vector<llama_token> Tokenize(const llama_vocab * vocab, const char * text) {
    const int32_t len = (int32_t) strlen(text);
    const int32_t n   = -llama_tokenize(vocab, text, len, nullptr, 0, true, true);
    std::vector<llama_token> out(std::max(0, n));
    if (n <= 0 || llama_tokenize(vocab, text, len, out.data(), n, true, true) < 0) out.clear();
    return out;
}

std::string GetPiece(const llama_vocab * vocab, llama_token t) {
    char          buf[256];
    const int32_t n = llama_token_to_piece(vocab, t, buf, sizeof(buf), 0, false);
    if (n >= 0) return std::string(buf, (size_t) n);
    std::string s((size_t) -n, '\0');
    llama_token_to_piece(vocab, t, s.data(), -n, 0, false);
    return s;
}

void WaitForAsr(const lc_llm * m) {
    while (g_lc_asr_busy.load() > 0 && !m->abort.load()) std::this_thread::sleep_for(std::chrono::milliseconds(2));
}

int32_t CopyOut(const std::string & s, char * out, int32_t out_len) {
    if (!out || out_len <= 0) return -(int32_t) s.size() - 1;
    if ((int32_t) s.size() >= out_len) return -(int32_t) s.size() - 1;
    memcpy(out, s.data(), s.size());
    out[s.size()] = '\0';
    return (int32_t) s.size();
}

} // namespace

extern "C" {

int32_t lc_llm_available(void) { return 1; }

lc_llm * lc_llm_load(const char * path_utf8, int32_t use_gpu, int32_t gpu_device, int32_t n_ctx, int32_t n_threads,
                     char * err, int32_t err_len) {
    EnsureLlama();
    llama_model_params mp = llama_model_default_params();
    ggml_backend_dev_t devs[2] = {nullptr, nullptr};   // no device = CPU only; else the one GPU, as for whisper
    if (use_gpu) devs[0] = LcGetGpuDevice(gpu_device);
    mp.devices      = devs;
    mp.n_gpu_layers = devs[0] ? 999 : 0;
    mp.split_mode   = LLAMA_SPLIT_MODE_NONE;
    mp.main_gpu     = 0;
    auto * m        = new lc_llm();
    m->model        = llama_model_load_from_file(path_utf8, mp);
    if (!m->model) {
        SetError(err, err_len, std::string("cannot load the model: ") + path_utf8);
        delete m;
        return nullptr;
    }
    llama_context_params cp = llama_context_default_params();
    cp.n_ctx                = (uint32_t) std::max(512, (int) n_ctx);
    cp.n_batch              = (uint32_t) m->n_batch;
    cp.n_ubatch             = (uint32_t) m->n_batch;
    cp.n_seq_max            = 1;
    cp.n_threads            = std::max(1, (int) n_threads);
    cp.n_threads_batch      = cp.n_threads;
    cp.no_perf              = true;
    cp.abort_callback       = [](void * ud) { return static_cast<lc_llm *>(ud)->abort.load() != 0; };
    cp.abort_callback_data  = m;
    m->ctx                  = llama_init_from_model(m->model, cp);
    if (!m->ctx) {
        SetError(err, err_len, "cannot create the llama.cpp context (out of memory?)");
        llama_model_free(m->model);
        delete m;
        return nullptr;
    }
    m->vocab = llama_model_get_vocab(m->model);
    m->smpl  = llama_sampler_chain_init(llama_sampler_chain_default_params());
    llama_sampler_chain_add(m->smpl, llama_sampler_init_greedy());   // a translation wants the likeliest text
    return m;
}

void lc_llm_free(lc_llm * m) {
    if (!m) return;
    if (m->smpl) llama_sampler_free(m->smpl);
    if (m->ctx) llama_free(m->ctx);
    if (m->model) llama_model_free(m->model);
    delete m;
}

void lc_llm_abort(lc_llm * m, int32_t flag) { m->abort = flag; }

int32_t lc_llm_n_ctx(lc_llm * m) { return (int32_t) llama_n_ctx(m->ctx); }

int32_t lc_llm_count_tokens(lc_llm * m, const char * text_utf8) { return (int32_t) Tokenize(m->vocab, text_utf8).size(); }

int32_t lc_llm_meta(lc_llm * m, const char * key, char * out, int32_t out_len) {
    return llama_model_meta_val_str(m->model, key, out, (size_t) out_len);
}

int32_t lc_llm_chat(lc_llm * m, int32_t n, const char ** roles, const char ** contents, char * out, int32_t out_len) {
    std::vector<llama_chat_message> msgs((size_t) n);
    for (int32_t i = 0; i < n; i++) msgs[(size_t) i] = {roles[i], contents[i]};
    const char * tmpl = llama_model_chat_template(m->model, nullptr);
    const int32_t need = llama_chat_apply_template(tmpl ? tmpl : "chatml", msgs.data(), msgs.size(), true, out, out_len);
    if (need < 0) return 0;   // a template llama.cpp does not know
    return need >= out_len ? -need - 1 : need;
}

int32_t lc_llm_generate(lc_llm * m, const char * prompt_utf8, int32_t max_tokens, int32_t flags, char * out,
                        int32_t out_len) {
    const bool               yield = (flags & 2) != 0;
    std::vector<llama_token> toks  = Tokenize(m->vocab, prompt_utf8);
    if (toks.empty()) return -2;
    const int32_t n_ctx = (int32_t) llama_n_ctx(m->ctx);
    max_tokens          = std::min(max_tokens, n_ctx - (int32_t) toks.size());
    if (max_tokens < 4) return -1;   // the prompt does not fit
    // The start the prompt shares with the last one (instructions, earlier lines) stays in the context.
    size_t keep = 0;
    while (keep < m->cached.size() && keep + 1 < toks.size() && m->cached[keep] == toks[keep]) keep++;
    llama_memory_t mem = llama_get_memory(m->ctx);
    if (!llama_memory_seq_rm(mem, 0, (llama_pos) keep, -1)) {
        llama_memory_clear(mem, true);
        keep = 0;
    }
    m->cached.resize(keep);
    for (size_t i = keep; i < toks.size(); i += (size_t) m->n_batch) {
        if (yield) WaitForAsr(m);
        if (m->abort.load()) return -3;
        const int32_t n = (int32_t) std::min((size_t) m->n_batch, toks.size() - i);
        if (llama_decode(m->ctx, llama_batch_get_one(toks.data() + i, n)) != 0) {
            llama_memory_clear(mem, true);
            m->cached.clear();
            return m->abort.load() ? -3 : -2;
        }
        m->cached.insert(m->cached.end(), toks.begin() + (long) i, toks.begin() + (long) i + n);
    }
    std::string text;
    llama_sampler_reset(m->smpl);
    for (int32_t k = 0; k < max_tokens; k++) {
        llama_token t = llama_sampler_sample(m->smpl, m->ctx, -1);
        if (llama_vocab_is_eog(m->vocab, t)) break;
        text += GetPiece(m->vocab, t);
        const size_t nl = text.find('\n');
        if ((flags & 1) && nl != std::string::npos && text.find_first_not_of(" \t\r\n") < nl) break;   // one line
        if (yield) WaitForAsr(m);
        if (m->abort.load()) break;
        if (llama_decode(m->ctx, llama_batch_get_one(&t, 1)) != 0) {
            llama_memory_clear(mem, true);
            m->cached.clear();
            break;
        }
        m->cached.push_back(t);
    }
    if (m->abort.load() && text.empty()) return -3;
    return CopyOut(text, out, out_len);
}

void lc_asr_busy(int32_t delta) {
    if ((g_lc_asr_busy += delta) < 0) g_lc_asr_busy = 0;
}

} // extern "C"

#else   // built without llama.cpp

struct lc_llm {};

extern "C" {

int32_t  lc_llm_available(void) { return 0; }
lc_llm * lc_llm_load(const char *, int32_t, int32_t, int32_t, int32_t, char * err, int32_t err_len) {
    if (err && err_len > 0) snprintf(err, (size_t) err_len, "lc_native was built without llama.cpp");
    return nullptr;
}
void    lc_llm_free(lc_llm *) {}
void    lc_llm_abort(lc_llm *, int32_t) {}
int32_t lc_llm_n_ctx(lc_llm *) { return 0; }
int32_t lc_llm_count_tokens(lc_llm *, const char *) { return 0; }
int32_t lc_llm_meta(lc_llm *, const char *, char *, int32_t) { return -1; }
int32_t lc_llm_chat(lc_llm *, int32_t, const char **, const char **, char *, int32_t) { return 0; }
int32_t lc_llm_generate(lc_llm *, const char *, int32_t, int32_t, char *, int32_t) { return -2; }
void    lc_asr_busy(int32_t delta) {
    if ((g_lc_asr_busy += delta) < 0) g_lc_asr_busy = 0;
}

} // extern "C"

#endif
