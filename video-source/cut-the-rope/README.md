# Source for cut-the-rope.mp4

- `lines.py`, `tts.py`, `vo.py`: script and voiceover (Kokoro voice 14), with word timings in `t.json`. The voice dictionary needs otis, elevators, wants and fifties added, or those words are skipped.
- `lib.py`, `sets.py`: Blender sets. `chars.js`: hand-inked characters.
- `engine.js`, `run.js`: every shot, the captions, and the frame export. `derive.sh`: blurred backgrounds.
- `audio.py`: music, sound effects and the mix. `warp.json`: maps the animation onto the voiceover timing.

The scripts expect the original working folders (rendered sets, characters, caption font and voice models), which are not stored here.
