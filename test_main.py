import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys

from main import Calculator, CalculatorUI

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_numbers(self):
        self.assertEqual(self.calculator.add(5, 3), 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_add_negative_numbers(self):
        self.assertEqual(self.calculator.add(-5, -3), -8)
        self.assertEqual(self.calculator.getResult(), -8)

    def test_add_mixed_numbers(self):
        self.assertEqual(self.calculator.add(5, -3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_add_zero(self):
        self.assertEqual(self.calculator.add(5, 0), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_subtract_positive_numbers(self):
        self.assertEqual(self.calculator.subtract(5, 3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_subtract_negative_numbers(self):
        self.assertEqual(self.calculator.subtract(-5, -3), -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_subtract_mixed_numbers(self):
        self.assertEqual(self.calculator.subtract(5, -3), 8)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_subtract_zero(self):
        self.assertEqual(self.calculator.subtract(5, 0), 5)
        self.assertEqual(self.calculator.getResult(), 5)

    def test_multiply_positive_numbers(self):
        self.assertEqual(self.calculator.multiply(5, 3), 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_negative_numbers(self):
        self.assertEqual(self.calculator.multiply(-5, -3), 15)
        self.assertEqual(self.calculator.getResult(), 15)

    def test_multiply_mixed_numbers(self):
        self.assertEqual(self.calculator.multiply(5, -3), -15)
        self.assertEqual(self.calculator.getResult(), -15)

    def test_multiply_zero(self):
        self.assertEqual(self.calculator.multiply(5, 0), 0)
        self.assertEqual(self.calculator.getResult(), 0)

    def test_divide_positive_numbers(self):
        self.assertEqual(self.calculator.divide(6, 3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_divide_negative_numbers(self):
        self.assertEqual(self.calculator.divide(-6, -3), 2)
        self.assertEqual(self.calculator.getResult(), 2)

    def test_divide_mixed_numbers(self):
        self.assertEqual(self.calculator.divide(6, -3), -2)
        self.assertEqual(self.calculator.getResult(), -2)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            self.calculator.divide(6, 0)

    def test_getResult(self):
        self.calculator.add(5, 3)
        self.assertEqual(self.calculator.getResult(), 8)

    def test_clear(self):
        self.calculator.add(5, 3)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)

class TestCalculatorUI(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)

    @patch('builtins.input', side_effect=['1', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_addition(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 + 3.0 = 8.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['2', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_subtraction(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 - 3.0 = 2.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['3', '5', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_multiplication(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("5.0 * 3.0 = 15.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '6', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("6.0 / 3.0 = 2.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['4', '6', '0', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_division_by_zero(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Error: Cannot divide by zero", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['5', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_clear(self, mock_stdout, mock_input):
        self.ui.calculator.add(5,5)
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Calculator cleared!", output)
        self.assertIn("Current result: 0.0", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['7', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_choice(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Invalid choice! Please enter 1-6.", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=['1', 'invalid', '3', '6'])
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_invalid_input(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Please enter a valid number!", output)
        self.assertIn("Thank you for using Calculator!", output)

    @patch('builtins.input', side_effect=KeyboardInterrupt)
    @patch('sys.stdout', new_callable=StringIO)
    def test_start_keyboard_interrupt(self, mock_stdout, mock_input):
        self.ui.start()
        output = mock_stdout.getvalue()
        self.assertIn("Goodbye!", output)

if __name__ == '__main__':
    unittest.main()