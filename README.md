# LTP Cascade Simulator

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

The quickstart targets Windows and Linux on x86-64 with CPython 3.14. From the repository root, create a virtual environment and install the versions in [requirements.txt](requirements.txt).

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install --only-binary=:all: -r requirements.txt
.\.venv\Scripts\python.exe LTP-Simulation.py --output ltp.png
```

```sh
python3.14 -m venv .venv
.venv/bin/python -m pip install --only-binary=:all: -r requirements.txt
.venv/bin/python LTP-Simulation.py --output ltp.png
```

Open `ltp.png` to see the three-panel result. The save command runs without a display. Omit `--output ltp.png` to open the original interactive plot on a desktop. Use `--help` to see the command options.

## Example output

The first panel shows the input and calcium response, the second shows kinase activity, and the third shows the simulated potentiation over time. The repository includes a [saved example figure](LTP-Simulation-Figure.png) for viewing without running Python.

## Verify the example

In a terminal using the same virtual environment, run `python -m unittest discover -s tests -v`. The checks run the headless command and compare numerical checkpoints with the original 2,000-row example.

### Dependency metadata

The tested Tellurium installation pulls in [PhraSED-ML 1.3.0](https://pypi.org/project/phrasedml/1.3.0/). The Windows wheel uses a generic Python 3 filename, while its internal metadata declares a CPython 3.9 tag. On Windows with CPython 3.14, `python -m pip check` therefore reports `phrasedml 1.3.0 is not supported on this platform`. The simulator smoke tests exercise the Antimony and libRoadRunner path used by this quickstart.

## Repository files

- [LTP-Simulation.py](LTP-Simulation.py) defines the model, runs it, and displays or saves the plot.
- [requirements.txt](requirements.txt) records the dependency versions.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
