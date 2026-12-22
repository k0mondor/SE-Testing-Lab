"""Regression tests for the UTC milliseconds / runId history contract."""
import unittest

from verify_t2_contract import assert_history_order


def row(time, suffix):
    return {"createdAt": f"2026-12-19T12:34:{time}Z",
            "runId": f"00000000-0000-4000-8000-{suffix:012d}"}


class HistoryOrderTest(unittest.TestCase):
    def test_whole_second_after_fraction(self):
        assert_history_order([row("13.031", 1), row("13", 2), row("12.999", 3)])

    def test_wrong_order_across_whole_second(self):
        with self.assertRaises(AssertionError):
            assert_history_order([row("13", 2), row("13.031", 1)])

    def test_equal_instants_use_run_id(self):
        assert_history_order([row("13.000", 2), row("13", 1)])
        with self.assertRaises(AssertionError):
            assert_history_order([row("13", 1), row("13.000", 2)])

    def test_same_millisecond(self):
        assert_history_order([row("13.031", 2), row("13.031", 1)])
        with self.assertRaises(AssertionError):
            assert_history_order([row("13.031", 1), row("13.031", 2)])

    def test_empty_and_single_pages(self):
        assert_history_order([])
        assert_history_order([row("13", 1)])


class StablePagesTest(unittest.TestCase):
    def scan(self, change=None):
        from copy import deepcopy
        from unittest.mock import patch
        from verify_t2_contract import Response, check_stable_pages

        rows = [row("13.031", i) for i in range(101, 0, -1)]
        pages = [dict(totalElements=101, totalPages=2, hasNext=i == 0,
                      data=deepcopy(rows[i*100:(i+1)*100])) for i in range(2)]
        if change:
            change(pages[1])
        with patch("verify_t2_contract.request", side_effect=[Response(200, p, b"") for p in pages]):
            self.assertEqual(check_stable_pages("unused", "", 101), rows)

    def test_complete_scan(self):
        self.scan()

    def test_duplicate_across_pages(self):
        with self.assertRaises(AssertionError):
            self.scan(lambda page: page.update(data=[row("13.031", 2)]))

    def test_missing_tail(self):
        with self.assertRaises(AssertionError):
            self.scan(lambda page: page.update(data=[]))

    def test_changed_total(self):
        with self.assertRaises(AssertionError):
            self.scan(lambda page: page.update(totalElements=102))

    def test_out_of_order_across_pages(self):
        with self.assertRaises(AssertionError):
            self.scan(lambda page: page.update(data=[row("13.032", 1)]))
