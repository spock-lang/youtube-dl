from __future__ import unicode_literals

import unittest

from youtube_dl.jsinterp import JSInterpreter


class TestJSInterpreterSwitchReturn(unittest.TestCase):
    def test_switch_case_return_int_does_not_crash(self):
        jsi = JSInterpreter("""
        function f(x) {
            switch (x) {
                case 1: return 42;
                case 2: return 99;
            }
            return 0;
        }
        """)
        self.assertEqual(jsi.call_function("f", 1), 42)
        self.assertEqual(jsi.call_function("f", 2), 99)
        self.assertEqual(jsi.call_function("f", 3), 0)

    def test_switch_case_return_two_char_string_does_not_truncate(self):
        jsi = JSInterpreter("""
        function f(x) {
            switch (x) {
                case 1: return "ok";
                default: return "no";
            }
        }
        """)
        self.assertEqual(jsi.call_function("f", 1), "ok")
        self.assertEqual(jsi.call_function("f", 2), "no")

    def test_switch_case_return_list_does_not_corrupt(self):
        jsi = JSInterpreter("""
        function f(x) {
            switch (x) {
                case 1: return [10, 20];
            }
            return [];
        }
        """)
        self.assertEqual(jsi.call_function("f", 1), [10, 20])


if __name__ == "__main__":
    unittest.main()
