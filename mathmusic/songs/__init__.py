"""The songs. To add one, write its module and put it in ``SONGS``.

Each module has ``NAME``, ``BPM``, ``BARS``, ``DESCRIPTION`` (Spanish, English) and
``create(bpm, bars, rng)``, which returns the MIDI files by file name.
"""

from mathmusic.songs import eclipse, fibonacci, thirteen

SONGS = {module.NAME: module for module in (eclipse, fibonacci, thirteen)}
