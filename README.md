# MathMusic

[Español (es-ES)](#español-es-es) · [English (en-GB)](#english-en-gb)

## Español (es-ES)

MathMusic crea canciones con código y matemáticas y las guarda en archivos MIDI. Puedes escucharlas o abrirlas en un programa de música, como Reaper, Ableton Live, FL Studio, Logic Pro o Cubase, y cambiar los instrumentos y las notas.

![Notas de la canción Eclipsis en el jardín de silicio, por instrumentos](docs/images/eclipse.svg)

| Canción | Qué es | Archivos |
| --- | --- | --- |
| `eclipse` | *Eclipsis en el jardín de silicio*: ocho instrumentos en 7/8, en el modo frigio de mi. | 1 |
| `fibonacci` | Cinco instrumentos en 13/8. La batería usa el azar; el bajo, los números de Fibonacci y una onda seno; el violín y el violonchelo, cadenas de Markov; la guitarra, un ritmo euclidiano. | 5 |
| `thirteen` | Un bombo en 13/8 para repetir en bucle, dividido en 2 + 3 + 2 + 3 + 3. | 1 |

El [manual en PDF](docs/MathMusic-manual-es.pdf) explica todos los pasos.

### Instalar

Necesitas [Python](https://www.python.org/downloads/) 3.11 o posterior y Git.

```console
git clone https://github.com/croketworld/MathMusic.git
cd MathMusic
python -m venv .venv
```

Activa el entorno. En Windows, con PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

En Linux y macOS:

```bash
source .venv/bin/activate
```

Instala el programa:

```console
python -m pip install .
```

### Usar

```console
# Crear todas las canciones en la carpeta «musica»
mathmusic all --output-dir musica

# Crear una más lenta y con más compases
mathmusic eclipse --bpm 90 --bars 16

# Repetir una versión que te ha gustado
mathmusic fibonacci --seed 7
```

![mathmusic muestra las canciones y crea los archivos MIDI](docs/images/consola-es.png)

Sin argumentos se abre un menú.

| Opción | Qué hace |
| --- | --- |
| `-o`, `--output-dir <carpeta>` | Carpeta de los archivos. Si no la indicas, la actual. |
| `--bpm <n>` | Velocidad, de 20 a 300. |
| `--bars <n>` | Número de compases, de 1 a 500. |
| `--seed <n>` | Repite el mismo azar. El programa siempre muestra el número que ha usado. |
| `--overwrite` | Reemplaza los archivos que ya existan. |
| `--silent`, `--log <archivo>` | Muestra solo los errores, o añade los mensajes a un archivo. |
| `--lang <es\|en>` | Idioma. Si no lo indicas, el del sistema. |
| `--list`, `--menu`, `--support`, `--version`, `--help` | Canciones, menú, página para informar de un problema, versión y ayuda. |

La orden devuelve `0` si todo ha ido bien, `1` si no ha podido guardar algo y `2` si las opciones no son correctas.

### Crear tu canción

1. Copia `mathmusic/songs/thirteen.py` con otro nombre y cambia `NAME`, `BPM`, `BARS`, `DESCRIPTION` y las notas.
2. Añade tu módulo a `SONGS`, en `mathmusic/songs/__init__.py`.
3. Instala otra vez el programa y crea la canción con su nombre.

`Track.note(nota, inicio, duración, fuerza)` coloca cada nota en su momento. El tiempo se mide en pulsos: 480 son una negra.

### Probar

```console
python -m unittest discover -s tests
```

Probado en Windows 11 y Ubuntu 24.04. En macOS no se ha probado.

### Licencia

[MIT](LICENSE). Usa [Mido](https://github.com/mido/mido), también MIT, que se instala aparte.

---

## English (en-GB)

MathMusic creates songs with code and maths and saves them as MIDI files. You can listen to them or open them in a music program, such as Reaper, Ableton Live, FL Studio, Logic Pro or Cubase, and change the instruments and the notes.

![Notes of the song Eclipsis en el jardín de silicio, by instrument](docs/images/eclipse.svg)

| Song | What it is | Files |
| --- | --- | --- |
| `eclipse` | *Eclipsis en el jardín de silicio*: eight instruments in 7/8, in the Phrygian mode of E. | 1 |
| `fibonacci` | Five instruments in 13/8. The drums use chance; the bass, the Fibonacci numbers and a sine wave; the violin and the cello, Markov chains; the guitar, a Euclidean rhythm. | 5 |
| `thirteen` | A kick drum in 13/8 to play in a loop, divided as 2 + 3 + 2 + 3 + 3. | 1 |

The [PDF manual](docs/MathMusic-manual-en.pdf) explains every step.

### Install

You need [Python](https://www.python.org/downloads/) 3.11 or later and Git.

```console
git clone https://github.com/croketworld/MathMusic.git
cd MathMusic
python -m venv .venv
```

Activate the environment. On Windows, with PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

On Linux and macOS:

```bash
source .venv/bin/activate
```

Install the program:

```console
python -m pip install .
```

### Use

```console
# Create every song in the "music" folder
mathmusic all --output-dir music

# Create a slower one with more bars
mathmusic eclipse --bpm 90 --bars 16

# Repeat a version that you liked
mathmusic fibonacci --seed 7
```

![mathmusic shows the songs and creates the MIDI files](docs/images/console-en.png)

Without arguments a menu opens.

| Option | What it does |
| --- | --- |
| `-o`, `--output-dir <folder>` | Folder for the files. By default, the current one. |
| `--bpm <n>` | Speed, from 20 to 300. |
| `--bars <n>` | Number of bars, from 1 to 500. |
| `--seed <n>` | Repeats the same chance. The program always shows the number that it has used. |
| `--overwrite` | Replaces the files that already exist. |
| `--silent`, `--log <file>` | Only shows errors, or adds the messages to a file. |
| `--lang <es\|en>` | Language. By default, that of the system. |
| `--list`, `--menu`, `--support`, `--version`, `--help` | Songs, menu, page to report a problem, version and help. |

The command returns `0` if everything went well, `1` if something could not be saved and `2` if the options are wrong.

### Create your song

1. Copy `mathmusic/songs/thirteen.py` with another name and change `NAME`, `BPM`, `BARS`, `DESCRIPTION` and the notes.
2. Add your module to `SONGS`, in `mathmusic/songs/__init__.py`.
3. Install the program again and create the song by its name.

`Track.note(pitch, start, duration, velocity)` places each note at its moment. Time is measured in ticks: 480 are a crotchet.

### Test

```console
python -m unittest discover -s tests
```

Tested on Windows 11 and Ubuntu 24.04. It has not been tested on macOS.

### Licence

[MIT](LICENSE). It uses [Mido](https://github.com/mido/mido), also MIT, which is installed separately.