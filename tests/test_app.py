import unittest
from app_mod import detect_verbosity_bias
class T(unittest.TestCase):
    def test_bias(self):
        res = detect_verbosity_bias([(200, 50, 'A'), (30, 180, 'B'), (150, 40, 'A'), (20, 90, 'B')])
        self.assertTrue(res['biased'])
if __name__ == '__main__': unittest.main()
