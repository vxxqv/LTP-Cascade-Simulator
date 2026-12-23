# Contributing to LTP Cascade Simulator

Check [open issues](https://github.com/vxxqv/LTP-Cascade-Simulator/issues) before filing a report. For a bug, include the version or commit, your environment, the command you ran, and the output you expected. A small example that others can run is especially useful.

Create a feature or fix branch and run the checks from the repository root in a clean Python 3.14 environment.

```bash
python -m pip install --only-binary=:all: -r requirements.txt
python -B -m unittest discover -s tests -v
```

In your pull request, describe the change, link any relevant issue, and list the checks you ran. If a change affects a result, state which result, identify the inputs, and explain how you verified it. See [Verification and examples](docs/verification.md) for project-specific guidance.

For plot problems, include the output command and affected panel. For trace differences, include the time point, variable and observed value from the bundled example.

Follow the [Code of Conduct](CODE_OF_CONDUCT.md), and report security issues through the [Security Policy](SECURITY.md).
