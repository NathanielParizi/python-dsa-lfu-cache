import unittest

from solution import LFUCache


class ExampleTests(unittest.TestCase):
    def test_case_1(self):
        cache = LFUCache(2)
        cache.put('a', 1)
        cache.put('b', 2)
        cache.get('a')
        cache.put('c', 3)
        self.assertIsNone(cache.get('b'))
        self.assertEqual(cache.get('a'), 1)

    def test_case_2(self):
        cache = LFUCache(2)
        for key in 'abc':
            cache.put(key, key)
        self.assertIsNone(cache.get('a'))
        self.assertEqual(cache.get('b'), 'b')


if __name__ == "__main__":
    unittest.main()
