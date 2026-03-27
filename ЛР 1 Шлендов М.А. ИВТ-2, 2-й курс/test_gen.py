import unittest
from unittest import TestCase

from gen import my_genn, fib_coroutine

class TestGenFib(TestCase):
    def setUp(self):
        self.gen = fib_coroutine(my_genn)()
    
    def test_zero(self):
        self.assertEqual(self.gen.send(0), [])
        
    def test_one(self):
        self.assertEqual(self.gen.send(1), [0])
        
    def test_n(self):
        self.assertEqual(self.gen.send(6), [0, 1, 1, 2, 3, 5])
        
if __name__ == "__main__":
    unittest.main()