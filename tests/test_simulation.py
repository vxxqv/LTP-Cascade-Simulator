import os
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest

import numpy as np
from PIL import Image


SCRIPT = Path(__file__).resolve().parents[1] / "LTP-Simulation.py"


class SimulationTests(unittest.TestCase):
    def test_original_trace_checkpoints(self):
        trace = runpy.run_path(str(SCRIPT))["simulate"]()
        self.assertEqual(trace.shape, (2000, 6))
        self.assertEqual(
            list(trace.colnames),
            ["time", "Glu", "Ca", "Ca_CaM", "active_CaMKII", "AMPA_surf"],
        )
        self.assertTrue(np.isfinite(trace).all())

        # Rows from the original script at 8a30489, using the pinned solver.
        baseline = [
            [0, 0.05, 0.05, 0, 0, 3],
            [21.0105052526, 6.5452483075, 0.9572833834, 1.2942492217, 23.7407688023, 17.0933584278],
            [25.0325162581, 0.05, 0.9231218169, 4.8012609881, 24.3187168101, 17.1174423321],
            [120, 0.05, 0.0717000977, 0.0225622605, 23.5094267725, 17.0912927163],
        ]
        np.testing.assert_allclose(
            trace[[0, 350, 417, 1999]], baseline, rtol=3e-5, atol=1e-8
        )

    def test_cli_writes_valid_png_without_display(self):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "LTP result.png"
            env = {key: value for key, value in os.environ.items() if key not in {
                "DISPLAY", "WAYLAND_DISPLAY", "MPLBACKEND"
            }}
            env["MPLCONFIGDIR"] = directory
            subprocess.run(
                [sys.executable, str(SCRIPT), "--output", output.name],
                cwd=directory, env=env, check=True, capture_output=True, timeout=60,
            )
            with Image.open(output) as image:
                self.assertEqual(image.format, "PNG")
                self.assertEqual(image.size, (700, 900))
                image.verify()

    def test_cli_rejects_non_png_target(self):
        result = subprocess.run(
            [sys.executable, str(SCRIPT), "--output", "result.txt"],
            capture_output=True, text=True, timeout=10,
        )
        self.assertEqual(result.returncode, 2)
        self.assertIn(".png", result.stderr)


if __name__ == "__main__":
    unittest.main()
