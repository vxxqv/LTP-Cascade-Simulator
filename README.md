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

## File structure

```text
LTP-Cascade-Simulator/
├── LTP-Simulation.py
├── LTP-Simulation-Figure.png
└── Requirements

## Run locally

Install Tellurium and Matplotlib with `python -m pip install tellurium matplotlib`. Run `python LTP-Simulation.py` and compare with the [saved example figure](LTP-Simulation-Figure.png).

## License

The [MIT License](LICENSE) covers simulation code and its software documentation.
