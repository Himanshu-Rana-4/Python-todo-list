# Python To-Do CLI

A command-line to-do app written in Python. Tasks are saved in a local JSON file.

## Features
- Add, view, complete, and delete tasks
- Tasks persist between runs (`tasks.json`)
- Handles invalid input and a corrupted data file (backs it up as `.bak`)

## Run
Requires Python 3.8+.

    python todo.py

## Project structure
`todo.py` is split into three layers: storage (file read/write), logic
(add/complete/delete, no input or print), and a text user interface.