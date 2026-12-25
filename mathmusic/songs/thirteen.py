"""A kick drum in 13/8, with the bar divided as 2 + 3 + 2 + 3 + 3."""

from mathmusic.midi import DRUMS, EIGHTH, KICK, Track, song

NAME = "thirteen"
BPM = 82
BARS = 1
DESCRIPTION = (
    "Un bombo en 13/8 para repetir en bucle, dividido en 2 + 3 + 2 + 3 + 3",
    "A kick drum in 13/8 to play in a loop, divided as 2 + 3 + 2 + 3 + 3",
)

PATTERN = [1, 0, 1, 0, 0, 1, 0, 1, 0, 1, 0, 1, 0]


def create(bpm, bars, rng):
    kick = Track("Kick", DRUMS)
    for step, hit in enumerate(PATTERN * bars):
        if hit:
            kick.note(KICK, step * EIGHTH, 120, 100)
    return {"reaper_inject_13_8.mid": song([kick], bpm, 13, 8)}
