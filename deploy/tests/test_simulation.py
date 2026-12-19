"""Offline checks for the optional simulation deployment."""
import json
from pathlib import Path
import shutil
import subprocess
import unittest

from deploy.check_simulation import check_result


DEPLOY = Path(__file__).resolve().parents[1]


class SimulationDeploymentTests(unittest.TestCase):
    @unittest.skipUnless(shutil.which("docker"), "Docker Compose CLI required")
    def test_simulation_shares_core_network_without_publishing_ports(self):
        command = [
            "docker", "compose", "-f", "compose.core.yml", "-f", "compose.simulation.yml",
            "config", "--no-env-resolution", "--format", "json",
        ]
        config = json.loads(subprocess.check_output(command, cwd=DEPLOY, timeout=30))
        services = config["services"]
        self.assertIn("simulation", list(services))
        simulation = services["simulation"]
        self.assertEqual(set(simulation["networks"]), {"infra"})
        self.assertIn("infra", services["core"]["networks"])
        self.assertEqual(config["networks"]["infra"]["name"], "sconnect_net")
        self.assertFalse(simulation.get("ports"))
        self.assertFalse(simulation.get("network_mode"))
        core_cmd = " ".join(services["core"].get("command", []))
        self.assertIn("--install.data_dir=/workspace/deliverable/core/src/application/src/main/data", core_cmd)


class SimulationResultTests(unittest.TestCase):
    def setUp(self):
        self.result = {
            "caseId": "two-bus-20kv-v1",
            "converged": True,
            "buses": [
                {"id": "BUS-LOAD", "voltagePu": 0.9991989968543},
                {"id": "BUS-SLACK", "voltagePu": 1.0},
            ],
            "lines": [{"id": "LINE-1", "loadingPercent": 30.16272930777}],
        }

    def test_accepts_reference_values_by_id(self):
        check_result(self.result)

    def test_g0_rejects_extra_response_fields(self):
        for field in ("runId", "extra"):
            with self.subTest(field=field), self.assertRaises(ValueError):
                check_result({**self.result, field: "unexpected"})

    def test_g0_requires_only_id_and_measurement_in_each_row(self):
        self.result["lines"][0]["extra"] = 1
        with self.assertRaises(ValueError):
            check_result(self.result)

    def test_rejects_wrong_case_and_unconverged_result(self):
        for field, value in (("converged", False), ("caseId", "other")):
            with self.subTest(field=field), self.assertRaises(ValueError):
                check_result({**self.result, field: value})

    def test_rejects_duplicate_bus_and_out_of_tolerance_values(self):
        self.result["buses"][0]["id"] = "BUS-SLACK"
        with self.assertRaises(ValueError):
            check_result(self.result)
        self.result["buses"][0]["id"] = "BUS-LOAD"
        for value in (float("nan"), True, 0.9992):
            self.result["buses"][0]["voltagePu"] = value
            with self.subTest(voltage=value), self.assertRaises(ValueError):
                check_result(self.result)

    def test_rejects_incorrect_loading_units(self):
        self.result["lines"][0]["loadingPercent"] /= 100
        with self.assertRaises(ValueError):
            check_result(self.result)
