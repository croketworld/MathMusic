import contextlib
import io
import random
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import mido

from mathmusic import cli
from mathmusic.midi import Track
from mathmusic.songs import SONGS, fibonacci


def run(*arguments, keys=None):
    """Runs the console and returns its code, its output and its errors."""
    output, errors = io.StringIO(), io.StringIO()
    typed = mock.patch("builtins.input", side_effect=[*(keys or []), EOFError])
    with contextlib.redirect_stdout(output), contextlib.redirect_stderr(errors), typed:
        try:
            code = cli.main(list(arguments))
        except SystemExit as exit_:
            code = exit_.code
    return code, output.getvalue(), errors.getvalue()


class TrackTests(unittest.TestCase):
    def test_times_become_differences(self):
        track = Track("Test", 0, 5)
        track.note(60, 0, 240)
        track.note(64, 120, 360)
        self.assertEqual([(m.type, m.note, m.time) for m in track.build()[2:]], [
            ("note_on", 60, 0), ("note_on", 64, 120), ("note_off", 60, 120), ("note_off", 64, 240)])

    def test_a_repeated_note_ends_before_it_starts_again(self):
        track = Track("Test", 0)
        track.note(60, 240, 240)
        track.note(60, 0, 240)
        self.assertEqual([m.type for m in track.build()[1:]], ["note_on", "note_off", "note_on", "note_off"])


class SongTests(unittest.TestCase):
    def test_every_note_ends_and_the_length_follows_bars_and_speed(self):
        for name, song in SONGS.items():
            for file, midi in song.create(song.BPM, song.BARS, random.Random(1)).items():
                with self.subTest(file):
                    for track in midi.tracks:
                        sounding = set()
                        for message in track:
                            self.assertGreaterEqual(message.time, 0)
                            if message.type == "note_on":
                                self.assertNotIn(message.note, sounding)
                                sounding.add(message.note)
                            elif message.type == "note_off":
                                sounding.remove(message.note)
                        self.assertFalse(sounding)
                    signature = next(m for m in midi.tracks[0] if m.type == "time_signature")
                    bar = signature.numerator * 60 / song.BPM / 2
                    self.assertAlmostEqual(midi.length, bar * song.BARS, delta=bar)
                    double = song.create(song.BPM * 2, song.BARS, random.Random(1))[file]
                    self.assertAlmostEqual(double.length, midi.length / 2, places=1)
                    self.assertGreater(song.create(song.BPM, song.BARS * 2, random.Random(1))[file].length, midi.length * 1.4)

    def test_euclidean_rhythm(self):
        self.assertEqual(fibonacci.euclidean(3, 8), [True, False, False, True, False, False, True, False])
        self.assertEqual([step for step, hit in enumerate(fibonacci.euclidean(5, 13, 2)) if hit], [0, 3, 5, 8, 10])


class ConsoleTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.folder = Path(temporary.name)

    def test_all_songs_can_be_read_back(self):
        code, output, errors = run("all", "-o", str(self.folder / "new"), "--lang", "en")
        self.assertEqual((code, errors), (0, ""))
        files = list((self.folder / "new").glob("*.mid"))
        self.assertEqual(len(files), 7)
        for file in files:
            self.assertGreater(mido.MidiFile(file).length, 4)
            self.assertIn(file.name, output)

    def test_the_seed_repeats_the_song(self):
        contents = []
        for folder, seed in (("a", 7), ("b", 7), ("c", 8)):
            run("fibonacci", "-o", str(self.folder / folder), "--seed", str(seed), "--silent")
            contents.append((self.folder / folder / "track_cello.mid").read_bytes())
        self.assertEqual(contents[0], contents[1])
        self.assertNotEqual(contents[0], contents[2])

    def test_files_are_only_replaced_with_permission(self):
        file = self.folder / "reaper_inject_13_8.mid"
        file.write_text("mine")
        code, _, errors = run("thirteen", "-o", str(self.folder), "--lang", "en")
        self.assertEqual((code, file.read_text()), (1, "mine"))
        self.assertIn("--overwrite", errors)
        self.assertEqual(run("thirteen", "-o", str(self.folder), "--overwrite")[0], 0)
        self.assertGreater(mido.MidiFile(file).length, 4)

    def test_silent_and_log(self):
        log = self.folder / "log.txt"
        self.assertEqual(run("thirteen", "-o", str(self.folder), "--silent", "--log", str(log)), (0, "", ""))
        self.assertIn("reaper_inject_13_8.mid", log.read_text(encoding="utf-8"))

    def test_wrong_options(self):
        for arguments in (["none"], ["thirteen", "--bpm", "0"], ["thirteen", "--bars", "x"], ["--nothing"], ["thirteen", "--lang", "fr"]):
            with self.subTest(arguments):
                self.assertEqual(run(*arguments)[0], 2)
        blocked = self.folder / "file"
        blocked.write_text("")
        self.assertEqual(run("thirteen", "-o", str(blocked))[0], 1)

    def test_languages(self):
        self.assertIn("Crea canciones", run("--help", "--lang", "es")[1])
        self.assertIn("Creates songs", run("--help", "--lang=en")[1])
        self.assertIn("no hay ninguna canción", run("none", "--lang", "es")[2])
        self.assertNotIn("arguments", run("--help", "--lang", "es")[1])
        for arguments, spanish, english in (
            (["--seed"], "falta su valor", "expected one argument"),
            (["--nothing"], "opciones desconocidas: --nothing", "unrecognized arguments: --nothing"),
            (["--silent=1"], "no admite el valor '1'", "ignored explicit argument '1'"),
        ):
            with self.subTest(arguments):
                self.assertIn(spanish, run("--lang", "es", *arguments)[2])
                self.assertIn(english, run("--lang", "en", *arguments)[2])

    def test_menu(self):
        code, output, _ = run("--menu", "--lang", "es", keys=["9", "3", str(self.folder), "5", "6", "0"])
        self.assertEqual(code, 0)
        self.assertTrue((self.folder / "reaper_inject_13_8.mid").exists())
        for text in ("Esa opción no está", "Crea canciones", "Language: English"):
            self.assertIn(text, output)
        with mock.patch("webbrowser.open") as browser:
            run("--support")
        browser.assert_called_once_with(cli.SUPPORT_URL)


if __name__ == "__main__":
    unittest.main()
