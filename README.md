# Ron Swanson Quotes App

Tkinter GUI app that fetches and displays random Ron Swanson quotes from the public REST API.

Click a photo of Ron Swanson and a fresh quote appears on the canvas. For example, clicking once might show _"Fishing relaxes me. It's like yoga, except I still get to kill something."_ and clicking again swaps it for _"Give me all the bacon and eggs you have."_ Each click fires a live GET request to the Ron Swanson Quotes API and updates the canvas text in place.

Two builds are included. The **original** build is a verbatim transcription of the course exercise — a single-file tkinter script that exactly matches what the course produces. The **advanced** build refactors the app into a `QuoteApp` class with all magic values extracted to `config.py`, making the structure easier to extend and reason about.

The app uses the [Ron Swanson Quotes API](https://ron-swanson-quotes.herokuapp.com/v2/quotes) — a free, public REST API that returns a JSON array containing one random quote per request. No authentication or API key is required.

---

## Table of Contents

1. [Quick start](#1-quick-start)
2. [Builds comparison](#2-builds-comparison)
3. [Usage](#3-usage)
4. [Data flow](#4-data-flow)
5. [Features](#5-features)
6. [Navigation flow](#6-navigation-flow)
7. [Architecture](#7-architecture)
8. [Module reference](#8-module-reference)
9. [Configuration reference](#9-configuration-reference)
10. [Design decisions](#10-design-decisions)
11. [Course context](#11-course-context)
12. [Dependencies](#12-dependencies)

---

## 1. Quick start

```bash
git clone https://github.com/xavier-oc-programming/ron-swanson-quotes.git
cd ron-swanson-quotes
pip install -r requirements.txt
python menu.py
```

---

## 2. Builds comparison

| Feature     | Original                   | Advanced                       |
| ----------- | -------------------------- | ------------------------------ |
| Entry point | `original/main.py`         | `advanced/main.py`             |
| Structure   | Single script              | `QuoteApp` class + `config.py` |
| Constants   | Inline                     | Centralised in `config.py`     |
| Asset paths | Fixed via `Path(__file__)` | Fixed via `Path(__file__)`     |
| Logic       | Procedural                 | Object-oriented                |

---

## 3. Usage

Run the menu to choose a build:

```
python menu.py
```

```
,-.----.                                  .--.--.
\    /  \                                /  /    '.
;   :    \   ,---.        ,---,         |  :  /`. /          .---.                  ,---,              ,---.        ,---,
|   | .\ :  '   ,'\   ,-+-. /  |        ;  |  |--`          /. ./|              ,-+-. /  | .--.--.    '   ,'\   ,-+-. /  |
.   : |: | /   /   | ,--.'|'   |        |  :  ;_         .-'-. ' |  ,--.--.    ,--.'|'   |/  /    '  /   /   | ,--.'|'   |
|   |  \ :.   ; ,. :|   |  ,"' |         \  \    `.     /___/ \: | /       \  |   |  ,"' |  :  /`./ .   ; ,. :|   |  ,"' |
|   : .  /'   | |: :|   | /  | |          `----.   \ .-'.. '   ' ..--.  .-. | |   | /  | |  :  ;_   '   | |: :|   | /  | |
;   | |  \'   | .; :|   | |  | |          __ \  \  |/___/ \:     ' \__\/: . . |   | |  | |\  \    `.'   | .; :|   | |  | |
|   | ;\  \   :    ||   | |  |/          /  /`--'  /.   \  ' .\    ," .--.; | |   | |  |/  `----.   \   :    ||   | |  |/
:   ' | \.'\   \  / |   | |--'          '--'.     /  \   \   ' \ |/  /  ,.  | |   | |--'  /  /`--'  /\   \  / |   | |--'
:   : :-'   `----'  |   |/                `--'---'    \   \  |--";  :   .'   \|   |/     '--'.     /  `----'  |   |/
|   |.'             '---'                              \   \ |   |  ,     .-./'---'        `--'---'           '---'
`---'                                                   '---"     `--`---'

                   Q U O T E S   A P P  —  D a y  3 3
          "Give me all the bacon and eggs you have."  — R. Swanson

────────────────────────────────────────
1. Original  — course build (single file)
2. Advanced  — refactored with QuoteApp class
q. Quit

Choose a build:
```

A tkinter window opens. Click the Ron Swanson button to fetch a quote. Close the window to return to the menu.

---

## 4. Data flow

```
User clicks button
      │
      ▼
GET https://ron-swanson-quotes.herokuapp.com/v2/quotes
      │
      ▼
JSON response: ["Quote text here"]
      │
      ▼
Extract data[0]
      │
      ▼
canvas.itemconfig() → update text on screen
```

---

## 5. Features

**Both builds**

- Live quote fetch on every button click
- Canvas background image with overlaid text
- Ron Swanson photo as a clickable button
- Graceful fallback if background image is missing

**Advanced only**

- All UI constants extracted to `config.py`
- Logic encapsulated in `QuoteApp` class
- Asset path resolution via `Path(__file__)` (no working-directory dependency)

---

## 6. Navigation flow

```
python menu.py
├── 1 → original/main.py  (tkinter window opens; returns to menu on close)
├── 2 → advanced/main.py  (tkinter window opens; returns to menu on close)
└── q → exit
```

Execution flow:

```
menu.py
  └── subprocess.run([python, path], cwd=path.parent)
        └── QuoteApp().run()  [advanced]  /  window.mainloop()  [original]
              └── get_quote() on button click
                    └── requests.get(RON_API)
                          └── canvas.itemconfig(quote_item, text=quote)
```

---

## 7. Architecture

```
ron-swanson-quotes/
├── menu.py               # Build selector — launches original or advanced
├── art.py                # LOGO ASCII art
├── requirements.txt      # pip dependencies
├── .gitignore
├── README.md
├── background.png        # Canvas background asset
├── ron swanson.png       # Button image asset
│
├── original/
│   └── main.py           # Verbatim course build (single file)
│
├── advanced/
│   ├── config.py         # All constants (API URL, UI dimensions, fonts)
│   └── main.py           # QuoteApp class — orchestrates UI and fetching
│
└── docs/
    └── COURSE_NOTES.md   # Original exercise description
```

---

## 8. Module reference

### `advanced/main.py` — `QuoteApp`

| Method        | Returns | Description                                                                |
| ------------- | ------- | -------------------------------------------------------------------------- |
| `__init__()`  | `None`  | Builds the tkinter window, canvas, background, quote text item, and button |
| `get_quote()` | `None`  | GETs the API, parses JSON, updates the canvas text item                    |
| `run()`       | `None`  | Enters the tkinter event loop (`mainloop()`)                               |

---

## 9. Configuration reference

All constants live in `advanced/config.py`.

| Constant            | Default                                              | Description                            |
| ------------------- | ---------------------------------------------------- | -------------------------------------- |
| `RON_API`           | `https://ron-swanson-quotes.herokuapp.com/v2/quotes` | Quote API endpoint                     |
| `REQUEST_TIMEOUT`   | `10`                                                 | HTTP request timeout in seconds        |
| `WINDOW_TITLE`      | `"Ron Swanson Says..."`                              | Tkinter window title                   |
| `WINDOW_PADX`       | `50`                                                 | Horizontal window padding (px)         |
| `WINDOW_PADY`       | `50`                                                 | Vertical window padding (px)           |
| `CANVAS_WIDTH`      | `300`                                                | Canvas width in pixels                 |
| `CANVAS_HEIGHT`     | `414`                                                | Canvas height in pixels                |
| `QUOTE_FONT`        | `("Arial", 22, "bold")`                              | Font tuple for the canvas text item    |
| `QUOTE_FILL`        | `"white"`                                            | Text colour                            |
| `QUOTE_WRAP`        | `250`                                                | Text wrap width in pixels              |
| `QUOTE_PLACEHOLDER` | `"Click Ron for a quote"`                            | Initial canvas text before first fetch |

---

## 10. Design decisions

**`QuoteApp` class over procedural script**
The course solution is a flat script with module-level state (canvas, quote_text) referenced inside a function. Wrapping everything in a class eliminates implicit globals and makes the data flow explicit: the button command is `self.get_quote`, which updates `self._quote_item` on `self.canvas`.

**Constants extracted to `config.py`**
Canvas dimensions, font tuples, colours, and the API URL are values that may need tuning (e.g. resizing the window, changing the font). Keeping them in one place means a single edit propagates everywhere.

**Asset paths resolved via `Path(__file__).parent.parent`**
The original course code uses bare filenames (`"background.png"`), which only work when the script is run from the repo root. Both builds resolve the path relative to the script's own location so they work correctly when launched by `menu.py` via `subprocess.run(cwd=path.parent)`.

**`PhotoImage` references stored on `self`**
tkinter garbage-collects `PhotoImage` objects when no Python reference is kept. Assigning them to instance attributes (`self._bg_img`, `self._ron_img`) keeps them alive for the lifetime of the window.

**No separate fetcher/processor module**
The fetch and parse logic is a one-liner (`data[0]`). Splitting it into a dedicated module would add indirection with no benefit. The right amount of structure is what the task actually requires.

---

## 11. Course context

**Course:** 100 Days of Code: The Complete Python Pro Bootcamp (Dr. Angela Yu)
**Day:** 33 — Part 2
**Topic:** REST APIs with `requests`, tkinter GUI

The exercise introduces making live API calls from a desktop GUI — connecting an HTTP GET response directly to a UI update without any intermediate state.

---

## 12. Dependencies

| Module         | Used in                                | Purpose                                              |
| -------------- | -------------------------------------- | ---------------------------------------------------- |
| `requests`     | `original/main.py`, `advanced/main.py` | HTTP GET to the Ron Swanson Quotes API               |
| `tkinter`      | `original/main.py`, `advanced/main.py` | Desktop GUI (window, canvas, button)                 |
| `pathlib.Path` | All Python files                       | Resolve asset and module paths portably              |
| `subprocess`   | `menu.py`                              | Launch build scripts as child processes              |
| `os`, `sys`    | `menu.py`                              | Cross-platform clear command, Python executable path |
