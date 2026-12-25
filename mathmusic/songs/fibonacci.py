"""Five instruments in 13/8, each one with its own idea: chance, Fibonacci, sine, Markov and Euclid."""

import math

from mathmusic.midi import DRUMS, EIGHTH, HIHAT, KICK, SNARE, Track, song

NAME = "fibonacci"
BPM = 82
BARS = 13
DESCRIPTION = (
    "Cinco archivos en 13/8 hechos con azar, Fibonacci, Markov y ritmo euclidiano",
    "Five files in 13/8 made with chance, Fibonacci, Markov and a Euclidean rhythm",
)

STEPS = 13
SCALE = [40, 41, 43, 45, 47, 48, 50]  # Phrygian mode of E


def euclidean(pulses, steps, turn=0):
    """Spreads the pulses over the steps as evenly as possible. The turn moves where the pattern starts."""
    return [(step * pulses + turn) % steps < pulses for step in range(steps)]


def fibonacci(count):
    numbers = [0, 1]
    while len(numbers) < count:
        numbers.append(numbers[-1] + numbers[-2])
    return numbers


def create(bpm, bars, rng):
    total = bars * STEPS * EIGHTH
    tracks = {
        "track_drums.mid": _drums(total, rng),
        "track_bass.mid": _bass(total),
        "track_cello.mid": _strings(Track("Cello", 1, 42), 12, total, rng),
        "track_violin.mid": _strings(Track("Violin", 2, 40), 24, total, rng),
        "track_guitar.mid": _guitar(total),
    }
    return {name: song([track], bpm, STEPS, 8) for name, track in tracks.items()}


def _drums(total, rng):
    """Chance decides whether each hit sounds; the accents group the bar as 4 + 5 + 4."""
    track = Track("Drums", DRUMS)
    for now in range(0, total, EIGHTH):
        step = now // EIGHTH % STEPS
        if step in (0, 4, 9) and rng.random() > 0.2:
            track.note(KICK, now, 120, 110)
        if step in (2, 7, 11) and rng.random() > 0.3:
            track.note(SNARE, now, 120, 90)
        if rng.random() > 0.6:
            track.note(HIHAT, now, 120, 60)
    return track


def _bass(total):
    """The Fibonacci numbers choose the note and a sine wave the strength."""
    track = Track("Bass", 0, 32)
    numbers = fibonacci(50)
    for now in range(0, total, EIGHTH * 2):
        note = SCALE[numbers[now // EIGHTH % len(numbers)] % len(SCALE)]
        track.note(note + 24, now, EIGHTH, max(40, int(60 + 40 * math.sin(now / 1000))))
    return track


def _strings(track, shift, total, rng):
    """A Markov chain: each note only depends on the previous one, and prefers to move little."""
    index = now = 0
    while now < total:
        length = min(EIGHTH * rng.choice([1, 2, 3]), total - now)
        track.note(SCALE[index] + shift, now, length, 75)
        index = (index + rng.choice([-1, 1, 0, 2])) % len(SCALE)
        now += length
    return track


def _guitar(total):
    """A chord of E minor on the five beats of a Euclidean rhythm."""
    track = Track("Guitar", 3, 25)
    rhythm = euclidean(5, STEPS, 2)
    for now in range(0, total, EIGHTH):
        if rhythm[now // EIGHTH % STEPS]:
            track.chord([40, 43, 47, 52], now, 200, 85)
    return track
