# Advanced Scientific Calculator

A modular Python desktop scientific calculator with a dark-first Tkinter interface, safe expression parsing, symbolic algebra, numerical matrices, statistics, graphing and persistent JSON history.

**Developer:** Inam Ur Rehman  
**Python:** 3.10+

## Features

- Basic arithmetic, powers, roots, factorial, percentages and constants.
- Scientific trigonometry (DEG/RAD), logarithms, exponentials and hyperbolic functions.
- Symbolic simplification, solving, factoring, expansion, differentiation, integration, limits and Taylor series.
- Complex arithmetic, conjugates, modulus, polar form and square roots.
- NumPy matrix arithmetic, determinant, inverse, rank, eigenvalues/eigenvectors and powers.
- Descriptive statistics, quartiles, permutations, combinations and probability helper.
- Base conversion (2–36) and binary arithmetic.
- Multi-function Matplotlib plots with zoom/pan toolbar and graph export via Matplotlib's save control.
- Persistent searchable history, individual deletion and JSON export.
- Memory keys, Ans, clipboard copy, keyboard input, theme and precision preferences.

## Installation (Windows / VS Code)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

Tkinter is included with most standard Windows Python installations. If unavailable, rerun the Python installer and enable **tcl/tk and IDLE**.

## Usage

- Enter `2*(3+4)^2`, `sin(30)`, `sqrt(81)`, `log(100)` or `factorial(5)`.
- Scientific names: `sin`, `cos`, `tan`, `asin`, `acos`, `atan`, `sinh`, `cosh`, `tanh`, `sqrt`, `cbrt`, `log`, `ln`, `log2`, `exp`, `abs`, `factorial`, `floor`, `ceil`, `gcd`, `lcm`.
- Constants: `pi`, `e`, `tau`, `i`, and previous result `Ans`.
- Complex inputs use Python notation such as `2+3j`.
- Matrix rows: `1,2;3,4`.
- Statistics data: `2,4,4,7,9`.
- Graph expressions are comma-separated, e.g. `sin(x), x**2/10`.

The expression engine validates an AST and evaluates only explicitly supported numeric operations and functions. It does **not** call Python `eval()`.

## Project structure

```text
AdvancedScientificCalculator/
├── main.py, calculator.py, config.py
├── core/                 # safe parser, validation, engine
├── interface/            # Tkinter UI and theme
├── scientific/           # scientific helpers
├── algebra/               # SymPy algebra and calculus
├── complex_numbers/
├── matrix/
├── statistics_module/
├── number_system/
├── graphing/
├── history/
├── utils/
├── data/
└── tests/
```

## Tests

```powershell
python -m pytest -q
```

## Screenshots

Add screenshots of the running app here, for example `docs/screenshots/main.png`.

## Notes

- History and settings are stored in `data/` beside the application.
- Matrix input currently accepts real-valued matrices; complex matrix support is not included.
- Symbolic algebra tools accept SymPy-compatible expressions. Avoid untrusted symbolic input in deployments exposed to remote users.
- The GUI is designed for desktop use. Run it on Windows with a graphical desktop session.
