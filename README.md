# OpenMotion Studio

An early Python prototype for animated educational title cards. It renders a moving, bouncing character and a custom title to a vertical 720×1280 MP4 at 30 fps.

## Quick start

Install Python 3.10+ and the DejaVu Sans font, then run:

```sh
pip install -r requirements.txt
python openmotion.py --title "Learn with motion" --output demo.mp4
```

Use `--seconds` to set the duration (up to 60 seconds). Short titles work best; automatic text wrapping is not implemented yet.

## Status

Version 0.1 prototype. Captions, scene editing and camera transitions are future ideas, not implemented features. Feedback and genuine contributions are welcome.

## License

MIT; see LICENSE.
