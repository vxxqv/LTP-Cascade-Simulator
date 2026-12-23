# Verify the LTP Cascade Simulator

Run one of the following blocks from the repository root. Each uses a local virtual environment and the pinned dependencies. Use a fresh checkout if you already have a file named `ltp.png`.

## Windows PowerShell

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
.\.venv\Scripts\python.exe LTP-Simulation.py --output ltp.png
```

## Linux

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python -B -m unittest discover -s tests -v
.venv/bin/python LTP-Simulation.py --output ltp.png
```

## Check the output

Expect three tests to pass. The tests check four checkpoints in a 2,000-row trace and verify that the headless command writes a readable 700 × 900 PNG. The tested environments are x86-64 Windows and Linux. The command also rejects non-PNG output paths.

Open `ltp.png` and compare it with the [saved example](../LTP-Simulation-Figure.png). The panels show the input and calcium response, kinase activity and simulated potentiation. The [trace checks](../tests/test_simulation.py) compare numerical values independently of how the plot looks.

On Windows, see the [PhraSED-ML wheel note](../README.md#dependency-metadata) if `pip check` reports a platform mismatch. For plot problems, include the output command and affected panel. For trace differences, include the time point, variable and observed value from the bundled example.
