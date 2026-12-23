# LTP Cascade Simulator

[![Repository checks](https://github.com/vxxqv/LTP-Cascade-Simulator/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vxxqv/LTP-Cascade-Simulator/actions/workflows/ci.yml)

[Verification and examples](docs/verification.md) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md)

[Project overview and example output](https://vxxqv.github.io/#ltp-cascade-simulator)

A compact kinetic simulation of the molecular cascade behind long-term potentiation (LTP), built with Python, Tellurium, and Matplotlib.

This model follows how a short high-frequency stimulation pulse can trigger glutamate release, calcium influx, CaM activation, persistent CaMKII phosphorylation, and increased surface AMPA receptor expression. The aim is to represent the core postsynaptic signalling events that help convert brief synaptic activity into longer-lasting synaptic strengthening.

## What it simulates

- Glutamate input and clearance
- NMDA-linked calcium influx
- Calcium-calmodulin complex formation
- CaMKII activation and autophosphorylation
- AMPA receptor insertion into the postsynaptic membrane
- A plotted 3-panel figure showing input, kinase activation, and LTP expression over time

## Install and run

Extract the v0.1.1 source ZIP and run the commands from its root. The release includes a saved figure and `SHA256SUMS.txt` for checking downloaded files. [LTP Cascade Simulator v0.1.1](https://github.com/vxxqv/LTP-Cascade-Simulator/releases/tag/v0.1.1)

The tested setup uses CPython 3.14 on x86-64 Windows and Linux. Create a virtual environment and install the wheels for the packages pinned in [requirements.txt](requirements.txt).

### Windows PowerShell

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe LTP-Simulation.py --output ltp.png
```

### Linux

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python LTP-Simulation.py --output ltp.png
```

`--output` accepts a `.png` path and selects the Agg renderer, so saving works without a display. The example writes `ltp.png` in the current directory. Omit `--output ltp.png` to open the interactive plot on a desktop. Use `--help` to see the command options.

## Example output

The first panel shows the input and calcium response, the second shows kinase activity, and the third shows the simulated potentiation over time. The repository includes a [saved example figure](LTP-Simulation-Figure.png) for viewing without running Python.

## Verify the example

Run the tests with the same interpreter used for the headless example.

```powershell
.\.venv\Scripts\python.exe -B -m unittest discover -s tests -v
```

```sh
.venv/bin/python -B -m unittest discover -s tests -v
```

The tests verify a 700 × 900 PNG and compare four numerical checkpoints with the original 2,000-row trace. The release checks passed on Windows and Ubuntu. [Recorded release checks](https://github.com/vxxqv/LTP-Cascade-Simulator/actions/runs/46305752929)

### Dependency metadata

The tested Tellurium installation pulls in PhraSED-ML 1.3.0. The Windows wheel uses a generic Python 3 filename, while its internal metadata declares a CPython 3.9 tag. On Windows with CPython 3.14, `python -m pip check` therefore reports `phrasedml 1.3.0 is not supported on this platform`. Use the simulation tests above to verify the Antimony and libRoadRunner path exercised by the quickstart. [PhraSED-ML release](https://pypi.org/project/phrasedml/1.3.0/) · [Upstream wheel issue](https://github.com/sys-bio/phrasedml/issues/10)

## Repository files

- [LTP-Simulation.py](LTP-Simulation.py) defines the model, runs it, and displays or saves the plot.
- [requirements.txt](requirements.txt) records the dependency versions.
- [SECURITY.md](SECURITY.md) explains how to report a security issue privately.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
