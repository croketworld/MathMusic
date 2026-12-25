"""Eclipsis en el jardín de silicio: eight instruments in 7/8, in the Phrygian mode of E."""

from mathmusic.midi import DRUMS, EIGHTH, HIHAT, KICK, SNARE, Track, song

NAME = "eclipse"
BPM = 115
BARS = 4
DESCRIPTION = (
    "Eclipsis en el jardín de silicio: ocho instrumentos en 7/8 y modo frigio de mi",
    "Eclipsis en el jardín de silicio: eight instruments in 7/8 and the Phrygian mode of E",
)

BAR = 7 * EIGHTH

BASS = [52, 52, 55, 52, 57, 52, 59]
RHYTHM_CHORDS = [[52, 55, 59], [52, 55, 59], [55, 59, 62], [52, 55, 59], [57, 60, 64], [52, 55, 59], [59, 62, 65]]
MOOG = [(52, 960), (59, 480), (60, 240), (62, 720)]  # longer than the bar, so each phrase overlaps the next one
HARP = [72, 69, 67, 65, 64, 62, 60]
GLITCH = [76, 79, 81, 84, 83, 81, 79]
CHOIR = [52, 55, 59, 64]
LEAD = [(64, 360), (62, 120), (60, 240), (64, 480), (67, 480)]


def create(bpm, bars, rng):
    drums = Track("Drums", DRUMS)
    bass = Track("Bass", 0, 33)
    rhythm = Track("Rhythm Gtr", 1, 29)
    moog = Track("Moog Synth", 2, 81)
    harp = Track("Baroque Harp", 3, 46)
    glitch = Track("Glitch 8-Bit", 4, 80)
    choir = Track("Opera Choir", 5, 52)
    lead = Track("Lead Gtr", 6, 30)

    for bar in range(bars):
        start = bar * BAR
        for step in range(7):
            now = start + step * EIGHTH
            drums.note(HIHAT, now, 200, 120)
            if step in (0, 3, 5):
                drums.note(KICK, now, 200, 127)
            if step in (2, 6):
                drums.note(SNARE, now, 200, 110)
            bass.note(BASS[step] - 12, now, 220, 100)
            rhythm.chord(RHYTHM_CHORDS[step], now, 200, 70)
            harp.note(HARP[step], now, 200, 85)
            glitch.note(GLITCH[step], now + EIGHTH // 2, 100, 60)  # off the beat
        choir.chord([note + 12 for note in CHOIR], start, BAR, 75)
        _phrase(moog, [(note + 12, length) for note, length in MOOG], start, 90)
        if bar >= bars // 2:  # the lead guitar waits for the second half
            _phrase(lead, LEAD, start, 100)

    tracks = [drums, bass, rhythm, moog, harp, glitch, choir, lead]
    return {"Eclipsis_en_el_Jardin_de_Silicio.mid": song(tracks, bpm, 7, 8)}


def _phrase(track, notes, start, velocity):
    for note, length in notes:
        track.note(note, start, length, velocity)
        start += length
