---
title: MathMusic
subtitle: User manual · version 0.0.1
lang: en-GB
---

# What it does

MathMusic creates songs with code and maths and saves them as MIDI files. A MIDI file does not store sound, but notes: which instrument plays, when and how strongly. That is why you can open it in a music program and change everything.

![Notes of "Eclipsis en el jardín de silicio". Each colour is an instrument.](../images/eclipse.svg)

# Install

You need [Python](https://www.python.org/downloads/) 3.11 or later and [Git](https://git-scm.com/downloads).

1. Open a console: PowerShell on Windows, or the terminal on Linux and macOS.
2. Download the program and prepare its environment:

   ```
   git clone https://github.com/croketworld/MathMusic.git
   cd MathMusic
   python -m venv .venv
   ```

3. Activate the environment. On Windows:

   ```
   .venv\Scripts\Activate.ps1
   ```

   On Linux and macOS:

   ```
   source .venv/bin/activate
   ```

4. Install the program:

   ```
   python -m pip install .
   ```

Each time you open a new console, go to the folder and repeat step 3.

# Create songs with the menu

Type `mathmusic` and press Enter.

![MathMusic menu](../images/menu-en.png)

1. Type the number of a song, or 4 to create them all.
2. Type the folder where you want to save them, or press Enter to use the current one.
3. The program shows each file that it creates and how long it lasts.

The menu also has the help, the language and the page to report a problem. Type 0 to exit.

# Create songs with commands

![List of songs and creation of all of them](../images/console-en.png)

| I want to… | I type… |
| --- | --- |
| See the songs | `mathmusic --list` |
| Create one | `mathmusic eclipse` |
| Create them all in a folder | `mathmusic all --output-dir music` |
| Change the speed | `mathmusic eclipse --bpm 90` |
| Make it longer | `mathmusic eclipse --bars 16` |
| Repeat a version | `mathmusic fibonacci --seed 7` |
| Replace files that already exist | `mathmusic all --overwrite` |
| Use the program in Spanish | `mathmusic --menu --lang es` |

## Repeat a version

The `fibonacci` song uses chance, so it changes every time. The program shows a **seed**, which is the number that it used to create the song. If you like a version, write down its seed and use it with `--seed` to get the same one.

# Listen to the result and change it

1. Open your music program and create a project.
2. Drag the `.mid` file to the project window.
3. If it asks whether you want to use the tempo of the file, accept.
4. Choose an instrument for each track.

The `fibonacci` song has five files, one for each instrument. Place them all at the start of the project, each one on its own track. The drum track uses channel 10, the usual one for percussion.

# If something goes wrong

| What happens | What you can do |
| --- | --- |
| The console does not find `mathmusic` | Activate the environment: step 3 of "Install". |
| Windows does not let you activate the environment | Type `Set-ExecutionPolicy -Scope Process RemoteSigned` and repeat the step. It only changes that console. |
| It says that the file already exists | Use another folder or add `--overwrite`. |
| Everything sounds like a piano | Choose an instrument for each track in your music program. |
| It is something else | Type `mathmusic --support` to open the page where you can report it. |

# Uninstall

Delete the `MathMusic` folder. The program does not store anything outside it, except the songs that you have created in other folders.