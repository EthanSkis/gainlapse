# Rendered TikTok videos

Each video is an HTML page with a `render(t)` function that draws one exact frame. `render.js` steps
through every frame in headless Chromium and pipes them to ffmpeg; `audio.py` synthesizes the music
bed and sound effects from the cue list the page exports, so every sound lands on its frame.

Needs Node with Playwright, ffmpeg, Python 3 with numpy, scipy and Pillow.

```bash
python3 prep.py
node render.js scale.html out/scale_v.mp4
python3 audio.py out/scale_v.cues.json out/scale.wav 20 100 scale
ffmpeg -i out/scale.wav -af loudnorm=I=-14:TP=-1.5:LRA=9 -ar 48000 out/scale_n.wav
ffmpeg -i out/scale_v.mp4 -i out/scale_n.wav -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/scale.mp4
```

For the Wrapped video use `wrapped.html`, duration 18, 120 BPM and style `wrapped`.
Check a few frames first with `node render.js page.html out/x.mp4 --still 0,5.5,12`.

| Page | Script | Length |
|---|---|---|
| `scale.html` | #2 Your scale is lying | 20 s |
| `wrapped.html` | #6 Your 2026 gym wrapped | 18 s |

Rendered MP4s stay out of git (`out/` and `assets/` are ignored).
