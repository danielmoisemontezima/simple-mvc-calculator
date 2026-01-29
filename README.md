# Calculator (MVC CLI)

A minimal command-line calculator demonstrating an MVC-style structure in Python.

## Features

- Simple arithmetic operations via `main.py`.
- Interactive REPL-style calculator via `main_interactive.py`.
- Clear separation between `model.py`, `view.py`, and `controller.py`.

## Requirements

- Python 3.8+

## Installation (Windows PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
# No external packages required; runs with the standard library
```

## Usage

- Run the non-interactive CLI:

```powershell
python main.py
```

- Run the interactive calculator:

```powershell
python main_interactive.py
```

## Project Structure

- `main.py` — entry script for CLI usage.
- `main_interactive.py` — starts an interactive REPL.
- `controller.py` — handles input parsing and coordinates between view and model.
- `model.py` — performs calculation logic.
- `view.py` — formats input/output for the user.

## Contributing

Contributions are welcome — open an issue or submit a PR with improvements or fixes.

## License

This project is provided without a license. Add a license file if you plan to distribute it.
