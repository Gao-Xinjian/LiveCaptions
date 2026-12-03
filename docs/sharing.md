# Sharing

LiveCaptions can serve the live captions to browsers and other programs from a small read-only web server in the app.
Nothing can be sent to the app through it.

## Turning it on

On the **Sharing** page, turn on *Share the captions in a web page*, then open `http://127.0.0.1:8765/` on this
computer, for example as an OBS browser source. The port can be changed on the same page.

## Local network

With *Allow devices on the local network*, the Sharing page shows links for phones and computers on the same network.
The links carry a 6-digit access code; this computer never needs it. The code can be turned off, and then anyone on the
network can read the captions. Windows asks to let the app through its firewall the first time.

## Addresses

| Address | Content |
|---|---|
| `/` | the live caption page (font size, light/dark, layout with translation, follows the newest text) |
| `/events` | Server-Sent Events, see [below](#events) |
| `/transcript.txt` | the final text of the current session |
| `/transcript.json` | the same as JSON, with timed lines, their translations and the unfinished text |
| `/api/state` | session state, number of connections, last event number |

From another device, add `?code=<access code>` while the code is on.

## Events

| Event | Content |
|---|---|
| `snapshot` | everything so far |
| `final` | newly final text; `\n` ends a line |
| `partial` | the grey unfinished text, replacing the previous one (by default at most every 0.5 s) |
| `line` | a finished line with its id and its start and end in seconds |
| `translation` | the translation of a finished line, by its id |
| `tpartial` | the grey preview translation of the unfinished line, replacing the previous one |
| `layout` | translation switched on or off, and the layout the page suggests |
| `session` | started, paused, running or stopped |
| `ping` | every 10 s while nothing happens: the session, the last event number and the length of the final text |

## Reconnecting

Events have ids, so a client that reconnects with `Last-Event-ID` gets only what it missed.

The caption page reconnects by itself, and reloads the whole text, when it hears nothing for 25 s, when it returns from
the background, or when a ping does not match what it has, so phones that slept catch up.
