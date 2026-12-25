"""Builds MIDI tracks from notes placed at absolute times.

A MIDI file stores the time since the previous event, but it is easier to write
a song by saying at what moment each note falls. ``Track`` does the conversion.
"""

import mido

TICKS_PER_BEAT = 480
EIGHTH = TICKS_PER_BEAT // 2
DRUMS = 9  # General MIDI channel 10, counted from 0

KICK, SNARE, HIHAT = 36, 38, 42


class Track:
    """One instrument. The program is its General MIDI sound; drums have none."""

    def __init__(self, name, channel, program=None):
        self.name = name
        self.channel = channel
        self.program = program
        self._events = []

    def note(self, pitch, start, duration, velocity=80):
        # At the same moment notes end before others start, so a repeated note is not cut.
        self._events.append((start, 1, mido.Message("note_on", channel=self.channel, note=pitch, velocity=velocity)))
        self._events.append((start + duration, 0, mido.Message("note_off", channel=self.channel, note=pitch, velocity=0)))

    def chord(self, pitches, start, duration, velocity=80):
        for pitch in pitches:
            self.note(pitch, start, duration, velocity)

    def build(self):
        track = mido.MidiTrack([mido.MetaMessage("track_name", name=self.name)])
        if self.program is not None:
            track.append(mido.Message("program_change", channel=self.channel, program=self.program))
        previous = 0
        for time, _, message in sorted(self._events, key=lambda event: event[:2]):
            track.append(message.copy(time=time - previous))
            previous = time
        return track


def song(tracks, bpm, numerator, denominator):
    """Joins the tracks in one MIDI file. The first track has the tempo and the time signature."""
    midi = mido.MidiFile(type=1, ticks_per_beat=TICKS_PER_BEAT)
    midi.tracks.append(mido.MidiTrack([
        mido.MetaMessage("set_tempo", tempo=mido.bpm2tempo(bpm)),
        mido.MetaMessage("time_signature", numerator=numerator, denominator=denominator),
    ]))
    midi.tracks.extend(track.build() for track in tracks)
    return midi
