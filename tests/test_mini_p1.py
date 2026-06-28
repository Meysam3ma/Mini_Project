import unittest
from unittest.mock import patch

from Mini_P1 import check_guess, generate_random_number, play_game


class TestGenerateRandomNumber(unittest.TestCase):
    """Tests for the generate_random_number function."""

    def test_returns_integer(self):
        result = generate_random_number(1, 100)
        self.assertIsInstance(result, int)

    def test_within_range(self):
        for _ in range(100):
            result = generate_random_number(1, 100)
            self.assertGreaterEqual(result, 1)
            self.assertLess(result, 100)

    def test_custom_range(self):
        for _ in range(100):
            result = generate_random_number(10, 20)
            self.assertGreaterEqual(result, 10)
            self.assertLess(result, 20)

    def test_single_value_range(self):
        result = generate_random_number(5, 6)
        self.assertEqual(result, 5)

    @patch('Mini_P1.random.randrange', return_value=42)
    def test_uses_random_module(self, mock_randrange):
        result = generate_random_number(1, 100)
        self.assertEqual(result, 42)
        mock_randrange.assert_called_once_with(1, 100)


class TestCheckGuess(unittest.TestCase):
    """Tests for the check_guess function."""

    def test_guess_too_high(self):
        result = check_guess(50, 75)
        self.assertEqual(result, 'low')

    def test_guess_too_low(self):
        result = check_guess(50, 25)
        self.assertEqual(result, 'high')

    def test_correct_guess(self):
        result = check_guess(50, 50)
        self.assertEqual(result, 'correct')

    def test_off_by_one_high(self):
        result = check_guess(50, 51)
        self.assertEqual(result, 'low')

    def test_off_by_one_low(self):
        result = check_guess(50, 49)
        self.assertEqual(result, 'high')

    def test_minimum_values(self):
        result = check_guess(1, 1)
        self.assertEqual(result, 'correct')

    def test_maximum_values(self):
        result = check_guess(99, 99)
        self.assertEqual(result, 'correct')

    def test_large_difference_high(self):
        result = check_guess(1, 99)
        self.assertEqual(result, 'low')

    def test_large_difference_low(self):
        result = check_guess(99, 1)
        self.assertEqual(result, 'high')


class TestPlayGame(unittest.TestCase):
    """Tests for the play_game function."""

    @patch('Mini_P1.generate_random_number', return_value=50)
    @patch('builtins.input', return_value='50')
    @patch('builtins.print')
    def test_win_on_first_guess(self, mock_print, mock_input, mock_gen):
        result = play_game()
        self.assertTrue(result)
        mock_print.assert_any_call(" you are winner")

    @patch('Mini_P1.generate_random_number', return_value=50)
    @patch('builtins.input', side_effect=['75', '25', '50'])
    @patch('builtins.print')
    def test_win_on_third_guess(self, mock_print, mock_input, mock_gen):
        result = play_game()
        self.assertTrue(result)
        mock_print.assert_any_call(" you are winner")

    @patch('Mini_P1.generate_random_number', return_value=50)
    @patch('builtins.input', side_effect=['10', '20', '30', '40', '45', '48', '49'])
    @patch('builtins.print')
    def test_lose_after_max_attempts(self, mock_print, mock_input, mock_gen):
        result = play_game()
        self.assertFalse(result)
        mock_print.assert_any_call("you are loser")

    @patch('Mini_P1.generate_random_number', return_value=50)
    @patch('builtins.input', side_effect=['75', '60'])
    @patch('builtins.print')
    def test_guess_too_high_message(self, mock_print, mock_input, mock_gen):
        # Guess 75, then 60 (still too high), then won't finish - but we test the message
        with patch('builtins.input', side_effect=['75', '60', '55', '52', '51', '50', '50']):
            result = play_game()
        mock_print.assert_any_call(" enter low number")

    @patch('Mini_P1.generate_random_number', return_value=50)
    @patch('builtins.input', side_effect=['25', '40', '45', '48', '49', '50', '50'])
    @patch('builtins.print')
    def test_guess_too_low_message(self, mock_print, mock_input, mock_gen):
        result = play_game()
        mock_print.assert_any_call("enter hight number")

    @patch('Mini_P1.generate_random_number', return_value=42)
    @patch('builtins.input', side_effect=['42'])
    @patch('builtins.print')
    def test_custom_max_attempts(self, mock_print, mock_input, mock_gen):
        result = play_game(max_attempts=1)
        self.assertTrue(result)

    @patch('Mini_P1.generate_random_number', return_value=5)
    @patch('builtins.input', side_effect=['5'])
    @patch('builtins.print')
    def test_custom_number_range(self, mock_print, mock_input, mock_gen):
        result = play_game(number_range=(1, 10))
        self.assertTrue(result)
        mock_gen.assert_called_once_with(1, 10)


if __name__ == '__main__':
    unittest.main()
