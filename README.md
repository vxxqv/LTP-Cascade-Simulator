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

From the repository root, install the Python dependencies and run the example.

```bash
python -m pip install tellurium matplotlib numpy
python LTP-Simulation.py
```

## Example output

The script opens a three-panel Matplotlib window. The first panel shows the input and calcium response, the second shows kinase activity, and the third shows the simulated potentiation over time. The repository includes a [saved example figure](LTP-Simulation-Figure.png) for viewing without running Python.

## Repository files

- [LTP-Simulation.py](LTP-Simulation.py) defines the model, runs it, and opens the plot.
- [Requirements](Requirements) records the dependencies.

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
