---
title: MathMusic
subtitle: Manual de usuario · versión 0.0.1
lang: es-ES
---

# Qué hace

MathMusic crea canciones con código y matemáticas y las guarda en archivos MIDI. Un archivo MIDI no guarda sonido, sino las notas: qué instrumento toca, cuándo y con qué fuerza. Por eso puedes abrirlo en un programa de música y cambiarlo todo.

![Notas de «Eclipsis en el jardín de silicio». Cada color es un instrumento.](../images/eclipse.svg)

# Instalar

Necesitas [Python](https://www.python.org/downloads/) 3.11 o posterior y [Git](https://git-scm.com/downloads).

1. Abre una consola: PowerShell en Windows, o la terminal en Linux y macOS.
2. Descarga el programa y prepara su entorno:

   ```
   git clone https://github.com/croketworld/MathMusic.git
   cd MathMusic
   python -m venv .venv
   ```

3. Activa el entorno. En Windows:

   ```
   .venv\Scripts\Activate.ps1
   ```

   En Linux y macOS:

   ```
   source .venv/bin/activate
   ```

4. Instala el programa:

   ```
   python -m pip install .
   ```

Cada vez que abras una consola nueva, entra en la carpeta y repite el paso 3.

# Crear canciones con el menú

Escribe `mathmusic` y pulsa Intro.

![Menú de MathMusic](../images/menu-es.png)

1. Escribe el número de una canción, o el 4 para crearlas todas.
2. Escribe la carpeta donde quieres guardarlas, o pulsa Intro para usar la actual.
3. El programa muestra cada archivo creado y cuánto dura.

El menú también tiene la ayuda, el idioma y la página para informar de un problema. Con el 0 sales.

# Crear canciones con órdenes

![Lista de canciones y creación de todas](../images/consola-es.png)

| Quiero… | Escribo… |
| --- | --- |
| Ver las canciones | `mathmusic --list` |
| Crear una | `mathmusic eclipse` |
| Crear todas en una carpeta | `mathmusic all --output-dir musica` |
| Cambiar la velocidad | `mathmusic eclipse --bpm 90` |
| Hacerla más larga | `mathmusic eclipse --bars 16` |
| Repetir una versión | `mathmusic fibonacci --seed 7` |
| Reemplazar archivos que ya existen | `mathmusic all --overwrite` |
| Usar el programa en inglés | `mathmusic --menu --lang en` |

## Repetir una versión

La canción `fibonacci` usa el azar, así que cambia cada vez. El programa muestra una **semilla**, que es el número con el que la ha creado. Si una versión te gusta, apunta su semilla y úsala con `--seed` para obtener la misma.

# Escuchar y cambiar el resultado

1. Abre tu programa de música y crea un proyecto.
2. Arrastra el archivo `.mid` a la ventana del proyecto.
3. Si te pregunta si quieres usar el tempo del archivo, acepta.
4. Elige un instrumento para cada pista.

La canción `fibonacci` tiene cinco archivos, uno por instrumento. Colócalos todos al principio del proyecto, cada uno en su pista. La pista de batería usa el canal 10, el habitual de la percusión.

# Si algo no va bien

| Qué pasa | Qué puedes hacer |
| --- | --- |
| La consola no encuentra `mathmusic` | Activa el entorno: paso 3 de «Instalar». |
| Windows no deja activar el entorno | Escribe `Set-ExecutionPolicy -Scope Process RemoteSigned` y repite el paso. Solo cambia esa consola. |
| Dice que el archivo ya existe | Usa otra carpeta o añade `--overwrite`. |
| Se oye todo con piano | Elige un instrumento para cada pista en tu programa de música. |
| Es otra cosa | Escribe `mathmusic --support` para abrir la página donde contarlo. |

# Desinstalar

Borra la carpeta `MathMusic`. El programa no guarda nada fuera de ella, salvo las canciones que hayas creado en otras carpetas.