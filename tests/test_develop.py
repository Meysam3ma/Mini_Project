import unittest

from Develop import check_value, format_output


class TestCheckValue(unittest.TestCase):
    """Tests for the check_value function."""

    def test_returns_value_when_four(self):
        result = check_value(4)
        self.assertEqual(result, 4)

    def test_returns_none_when_not_four(self):
        result = check_value(5)
        self.assertIsNone(result)

    def test_returns_none_for_zero(self):
        result = check_value(0)
        self.assertIsNone(result)

    def test_returns_none_for_negative(self):
        result = check_value(-4)
        self.assertIsNone(result)

    def test_returns_none_for_string(self):
        result = check_value("4")
        self.assertIsNone(result)

    def test_returns_none_for_float_four(self):
        result = check_value(4.0)
        # 4.0 == 4 in Python, so this should return 4.0
        self.assertEqual(result, 4.0)

    def test_returns_none_for_none_input(self):
        result = check_value(None)
        self.assertIsNone(result)

    def test_returns_none_for_large_number(self):
        result = check_value(400)
        self.assertIsNone(result)

    def test_returns_none_for_three(self):
        result = check_value(3)
        self.assertIsNone(result)

    def test_returns_none_for_five(self):
        result = check_value(5)
        self.assertIsNone(result)


class TestFormatOutput(unittest.TestCase):
    """Tests for the format_output function."""

    def test_returns_string_when_four(self):
        result = format_output(4)
        self.assertEqual(result, "4")

    def test_returns_empty_string_when_not_four(self):
        result = format_output(5)
        self.assertEqual(result, "")

    def test_returns_empty_string_for_zero(self):
        result = format_output(0)
        self.assertEqual(result, "")

    def test_returns_empty_string_for_negative(self):
        result = format_output(-1)
        self.assertEqual(result, "")

    def test_returns_string_for_float_four(self):
        # 4.0 == 4 in Python
        result = format_output(4.0)
        self.assertEqual(result, "4.0")

    def test_returns_empty_string_for_none(self):
        result = format_output(None)
        self.assertEqual(result, "")

    def test_returns_empty_for_string_four(self):
        result = format_output("4")
        self.assertEqual(result, "")

    def test_return_type_is_string(self):
        result = format_output(4)
        self.assertIsInstance(result, str)

    def test_return_type_empty_string(self):
        result = format_output(10)
        self.assertIsInstance(result, str)


if __name__ == '__main__':
    unittest.main()
