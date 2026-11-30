"""Streaming and segmentation: endpointing, LocalAgreement-n, prompt building, text units."""
from livecaptions.streaming.base import Line, PolicyOutput, StreamingPolicy


def create_policy(engine, cfg, terms_text=''):
    """Create the streaming policy selected in the settings."""
    if cfg.stream.policy == 'vad_chunk':
        from livecaptions.streaming.vad_chunk import VadChunkPolicy
        return VadChunkPolicy(engine, cfg, terms_text)
    if cfg.stream.policy == 'sliding_window':
        from livecaptions.streaming.sliding_window import SlidingWindowPolicy
        return SlidingWindowPolicy(engine, cfg, terms_text)
    from livecaptions.streaming.local_agreement import LocalAgreementPolicy
    return LocalAgreementPolicy(engine, cfg, terms_text)
