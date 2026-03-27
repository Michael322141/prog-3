import unittest
from unittest import TestCase

from iter import FibonacciIter, FibonacciGetItem

class TestFibonacciIter(TestCase):
    def test_zero(self):
        self.assertEqual(list(FibonacciIter(range(0))), [])
        self.assertEqual(list(FibonacciGetItem(range(0))), [])
        
    def test_one(self):
        self.assertEqual(list(FibonacciIter(range(1))), [0])
        self.assertEqual(list(FibonacciGetItem(range(1))), [0])
        
    def test_n(self):
        self.assertEqual(list(FibonacciIter(range(6))), [0, 1, 2, 3, 5])
        self.assertEqual(list(FibonacciGetItem(range(6))), [0, 1, 2, 3, 5])

if __name__ == "__main__":
    unittest.main()
