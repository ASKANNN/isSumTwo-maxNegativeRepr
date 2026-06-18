from unittest import TestCase, main
from hw_4 import isSumTwo, maxNegativeRepr


class TestHW04(TestCase):

    def test_is_sum_two(self):
        self.assertTrue(isSumTwo([1, 2, 3, 4], 4))
        self.assertFalse(isSumTwo([1, 2, 3, 4], 2))

    def test_max_negative_repr(self):
        self.assertEqual(100, maxNegativeRepr([100, 4, 1, -1, -4, -100]))
        self.assertEqual(1, maxNegativeRepr([100, 4, 1, 1, 4, 100, -1]))
        self.assertEqual(-1, maxNegativeRepr([100, 4, 1, 1, 4, 100, 1, -2]))


if __name__ == '__main__':
    main()
