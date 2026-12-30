# Gary voice catalog

Voices 1 to 5 start from an ElevenLabs text-to-speech download (library voice "Mike - 2D, 3D, POV Storytime").
For every new video: generate the script through the ElevenLabs API with voice ID `zfc8CJQpe8Kqyl0vvCzo` (stability 0.5, similarity 0.75), then apply the recipe.

First step for all of them: shorten any silence longer than about 0.13 s (keep 0.16 s for long pauses).

| # | Voice | Sample | Recipe (ffmpeg audio filter) |
|---|---|---|---|
| 1 | Slightly deeper | `1-slightly-deeper.mp3` | `rubberband=tempo=1.07:pitch=0.9439:formant=preserved:pitchq=quality:window=short` |
| 2 | Slightly higher | `2-slightly-higher.mp3` | `rubberband=tempo=1.07:pitch=1.0595:formant=preserved:pitchq=quality:window=short` |
| 3 | Warmer | `3-warmer.mp3` | `atempo=1.07,bass=g=3:f=170:w=0.7,equalizer=f=3200:t=q:w=1:g=-1.5,treble=g=-2:f=7500` |
| 4 | Faster (used in the shark pillow video) | `4-faster.mp3` | `atempo=1.13` |
| 5 | Dramatic pauses | `5-dramatic-pauses.mp3` | `atempo=1.07`, plus 0.2 to 0.4 s of extra silence before punch lines |
| 6 | Own narrator (test) | `6-test-my-own-voice.mp3` | Kokoro voice 14 with a mood per line, see `my-narrator-moods.py` |

Tempo is a starting point. Aim for about 5 to 5.3 syllables a second.
