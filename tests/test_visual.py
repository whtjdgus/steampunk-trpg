import os

from game.visual import run


def test_visual_runs_one_frame() -> None:
    os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
    assert run(max_frames=1) is None

