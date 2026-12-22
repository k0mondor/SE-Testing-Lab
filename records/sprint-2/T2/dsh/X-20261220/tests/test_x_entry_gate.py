"""执行入口四结论判据的红测。"""
import sys
import unittest
from pathlib import Path

TASK_ROOT = Path(__file__).resolve().parents[1]
if str(TASK_ROOT) not in sys.path:
    sys.path.insert(0, str(TASK_ROOT))

from harness.x_entry_gate import classify_run


KEYS_5 = ("login", "device_report", "rule_trigger", "dashboard", "update")
PASS_5 = {key: "PASS" for key in KEYS_5}


class EntryGateTest(unittest.TestCase):
    def assert_verdict(self, result, expected):
        self.assertEqual(result["status"], expected)
        reasons = result["reasons"]
        self.assertIsInstance(reasons, list)
        self.assertTrue(reasons)
        self.assertTrue(all(isinstance(reason, str) and reason for reason in reasons))

    def test_x01_all_skipped_is_invalid(self):
        result = classify_run(
            0,
            "Ran 4 tests in 0.001s\n\nOK (skipped=4)\n",
            required_keys=("login", "device_report", "rule_trigger", "display"),
            key_results={
                "login": "SKIP",
                "device_report": "SKIP",
                "rule_trigger": "SKIP",
                "display": "SKIP",
            },
        )
        self.assert_verdict(result, "无效")

    def test_x02_required_assertion_skipped_is_insufficient(self):
        result = classify_run(
            0,
            "Ran 2 tests in 0.001s\n\nOK (skipped=1)\n",
            required_keys=("login", "device_report"),
            key_results={"login": "PASS", "device_report": "SKIP"},
        )
        self.assert_verdict(result, "证据不足")

    def test_x03_zero_discovery_is_invalid(self):
        result = classify_run(
            0,
            "Ran 0 tests in 0.000s\n\nOK\n",
            required_keys=(),
            key_results={},
        )
        self.assert_verdict(result, "无效")

    def test_x04_all_executed_and_passed_is_pass(self):
        result = classify_run(
            0,
            "Ran 5 tests in 0.001s\n\nOK\n",
            required_keys=KEYS_5,
            key_results=PASS_5,
            blocked=False,
        )
        self.assert_verdict(result, "通过")

    def test_key_assertion_fail_is_failure_even_when_exit_zero(self):
        result = classify_run(
            0,
            "Ran 5 tests in 0.001s\n\nOK\n",
            required_keys=KEYS_5,
            key_results={**PASS_5, "device_report": "FAIL"},
        )
        self.assert_verdict(result, "失败")

    def test_blocked_is_insufficient(self):
        result = classify_run(
            0,
            "Ran 5 tests in 0.001s\n\nOK\n",
            required_keys=KEYS_5,
            key_results=PASS_5,
            blocked=True,
        )
        self.assert_verdict(result, "证据不足")

    def test_missing_required_key_result_is_insufficient(self):
        result = classify_run(
            0,
            "Ran 5 tests in 0.001s\n\nOK\n",
            required_keys=KEYS_5,
            key_results={key: "PASS" for key in KEYS_5[:-1]},
        )
        self.assert_verdict(result, "证据不足")

    def test_nonzero_exit_is_failure(self):
        result = classify_run(
            1,
            "Ran 5 tests in 0.001s\n\nOK\n",
            required_keys=KEYS_5,
            key_results=PASS_5,
        )
        self.assert_verdict(result, "失败")


if __name__ == "__main__":
    unittest.main()
