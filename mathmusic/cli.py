"""The console: options, menu and messages in Spanish and English."""

import argparse
import locale
import os
import random
import sys
import webbrowser
from datetime import datetime
from pathlib import Path

from mathmusic import __version__
from mathmusic.songs import SONGS

SUPPORT_URL = "https://github.com/croketworld/MathMusic/issues/new"
_spanish = True


def tr(spanish, english):
    return spanish if _spanish else english


def use_language(code):
    global _spanish
    _spanish = code == "es"


def _system_language():
    code = os.environ.get("LC_ALL") or os.environ.get("LC_MESSAGES") or os.environ.get("LANG") or locale.getlocale()[0] or ""
    return "es" if code.lower().startswith(("es", "spanish")) else "en"


def _between(low, high):
    def parse(text):
        value = int(text) if text.isascii() and text.isdigit() else -1
        if not low <= value <= high:
            raise argparse.ArgumentTypeError(tr(f"tiene que ser un número de {low} a {high}", f"it has to be a number from {low} to {high}"))
        return value
    return parse


_ARGPARSE = {
    "usage: ": "uso: ",
    "positional arguments": "canciones",
    "options": "opciones",
    "argument %(argument_name)s: %(message)s": "opción %(argument_name)s: %(message)s",
    "expected one argument": "falta su valor",
    "ignored explicit argument %r": "no admite el valor %r",
    "invalid choice: %(value)r (choose from %(choices)s)": "%(value)r no vale; elige entre %(choices)s",
    "unrecognized arguments: %s": "opciones desconocidas: %s",
}

# argparse only has its own messages in English and takes them from this function.
argparse._ = lambda text: tr(_ARGPARSE.get(text, text), text)


class _Parser(argparse.ArgumentParser):

    def error(self, message):
        self.print_usage(sys.stderr)
        self.exit(2, f"Error: {message}\n")


def _parser():
    parser = _Parser(prog="mathmusic", add_help=False, allow_abbrev=False, formatter_class=argparse.RawDescriptionHelpFormatter,
                     description=tr("Crea canciones con código y matemáticas y las guarda en archivos MIDI.",
                                    "Creates songs with code and maths and saves them as MIDI files."),
                     epilog=tr("Canciones:\n", "Songs:\n") + _song_list())
    parser.add_argument("songs", nargs="*", metavar=tr("canción", "song"), help=tr("nombre de la canción, o «all» para todas", "name of the song, or \"all\" for every one"))
    options = parser.add_argument_group(tr("opciones", "options"))
    options.add_argument("-o", "--output-dir", type=Path, default=Path("."), metavar=tr("CARPETA", "FOLDER"), help=tr("carpeta de los archivos MIDI", "folder for the MIDI files"))
    options.add_argument("--bpm", type=_between(20, 300), metavar="N", help=tr("velocidad, de 20 a 300", "speed, from 20 to 300"))
    options.add_argument("--bars", type=_between(1, 500), metavar="N", help=tr("número de compases, de 1 a 500", "number of bars, from 1 to 500"))
    options.add_argument("--seed", type=_between(0, 2**32), metavar="N", help=tr("número que repite el mismo azar", "number that repeats the same chance"))
    options.add_argument("--overwrite", action="store_true", help=tr("reemplaza los archivos que ya existan", "replaces the files that already exist"))
    options.add_argument("--silent", action="store_true", help=tr("solo muestra los errores", "only shows errors"))
    options.add_argument("--log", type=Path, metavar=tr("ARCHIVO", "FILE"), help=tr("añade los mensajes a un archivo", "adds the messages to a file"))
    options.add_argument("--lang", choices=("es", "en"), help=tr("idioma", "language"))
    options.add_argument("--list", action="store_true", help=tr("muestra las canciones", "shows the songs"))
    options.add_argument("--menu", action="store_true", help=tr("abre el menú", "opens the menu"))
    options.add_argument("--support", action="store_true", help=tr("abre la página para informar de un problema", "opens the page to report a problem"))
    options.add_argument("--version", action="store_true", help=tr("muestra la versión", "shows the version"))
    options.add_argument("-h", "--help", action="help", help=tr("muestra esta ayuda", "shows this help"))
    return parser


def _song_list():
    return "\n".join(f"  {name:<10} {tr(*song.DESCRIPTION)}" for name, song in SONGS.items())


class Output:
    """Shows the messages and, if asked, adds them to a file."""

    def __init__(self, silent=False, log=None):
        self.silent = silent
        self.log = log

    def info(self, text):
        self._save(text)
        if not self.silent:
            print(text)

    def error(self, text):
        self._save("Error: " + text)
        print("Error: " + text, file=sys.stderr)

    def _save(self, text):
        if self.log:
            with self.log.open("a", encoding="utf-8") as file:
                file.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} {text}\n")


def generate(names, folder, output, bpm=None, bars=None, seed=None, overwrite=False):
    """Writes the songs. Returns False if any file could not be written."""
    seed = random.randrange(2**32) if seed is None else seed
    folder.mkdir(parents=True, exist_ok=True)
    correct = True
    for name in names:
        song = SONGS[name]
        output.info(f"{name} ({tr('semilla', 'seed')} {seed})")
        for file, midi in song.create(bpm or song.BPM, bars or song.BARS, random.Random(seed)).items():
            path = folder / file
            if path.exists() and not overwrite:
                output.error(tr(f"{path} ya existe. Usa --overwrite para reemplazarlo.", f"{path} already exists. Use --overwrite to replace it."))
                correct = False
                continue
            midi.save(path)
            output.info(f"  {path}  {midi.length:.1f} s")
    return correct


def support():
    print(SUPPORT_URL)
    webbrowser.open(SUPPORT_URL)


def menu():
    names = list(SONGS)
    while True:
        print("\nMathMusic\n")
        for number, name in enumerate(names, 1):
            print(f"  {number}  {tr(*SONGS[name].DESCRIPTION)}")
        extra = [tr("Crear todas", "Create them all"), tr("Ayuda", "Help"), tr("Idioma: español", "Language: English"), tr("Informar de un problema", "Report a problem")]
        for number, text in enumerate(extra, len(names) + 1):
            print(f"  {number}  {text}")
        print(f"  0  {tr('Salir', 'Exit')}")
        try:
            answer = input(tr("Opción: ", "Option: ")).strip()
            if answer == "0":
                return 0
            choice = int(answer) - 1 if answer.isascii() and answer.isdigit() else -1
            if 0 <= choice <= len(names):
                folder = input(tr("Carpeta (vacía para usar la actual): ", "Folder (empty to use the current one): ")).strip().strip('"')
                try:
                    generate(names if choice == len(names) else [names[choice]], Path(folder or "."), Output())
                except OSError as error:
                    Output().error(str(error))
            elif choice == len(names) + 1:
                _parser().print_help()
            elif choice == len(names) + 2:
                use_language("en" if _spanish else "es")
            elif choice == len(names) + 3:
                support()
            else:
                print(tr("Esa opción no está en el menú.", "That option is not in the menu."))
        except EOFError:
            return 0


def main(arguments=None):
    arguments = sys.argv[1:] if arguments is None else arguments
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")
    # The language goes first, so that the help and the errors use it too.
    chosen = [value.partition("=")[2] if "=" in value else following
              for value, following in zip(arguments, [*arguments[1:], ""]) if value.partition("=")[0] == "--lang"]
    use_language(chosen[-1] if chosen and chosen[-1] in ("es", "en") else _system_language())

    try:
        if not arguments:
            return menu()
        parser = _parser()
        options = parser.parse_args(arguments)
        if options.version:
            print(f"mathmusic {__version__}")
        elif options.support:
            support()
        elif options.list:
            print(_song_list())
        elif options.menu or not options.songs:
            return menu()
        else:
            unknown = [name for name in options.songs if name != "all" and name not in SONGS]
            if unknown:
                parser.error(tr(f"no hay ninguna canción «{unknown[0]}»; usa --list para verlas", f"there is no song \"{unknown[0]}\"; use --list to see them"))
            names = list(SONGS) if "all" in options.songs else list(dict.fromkeys(options.songs))
            return 0 if generate(names, options.output_dir, Output(options.silent, options.log), options.bpm, options.bars, options.seed, options.overwrite) else 1
        return 0
    except OSError as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        return 130
