"""Offline unit tests for runtime security helper checks."""
from __future__ import annotations

import unittest

from tests.security import check_runtime_security as crs


class LeakDetectionTests(unittest.TestCase):
    def test_clean_error_body_has_no_leaks(self) -> None:
        body = '{"error":{"code":"INVALID_INPUT","message":"loadFactor out of range"}}'
        self.assertEqual(crs.detect_leaks(body), [])

    def test_detects_stacktrace_sql_and_internal_url(self) -> None:
        body = "at com.sconnect.server.SimController(SimController.java:42) SELECT * FROM sc_user http://simulation:8080"
        leaks = crs.detect_leaks(body)
        self.assertIn("java_stacktrace", leaks)
        self.assertIn("sql_fragment", leaks)
        self.assertIn("internal_sim_url", leaks)


if __name__ == "__main__":
    unittest.main()
