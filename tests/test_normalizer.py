import unittest
from src.normalizer import TextNormalizer

class TestTextNormalizer(unittest.TestCase):
    def setUp(self):
        self.normalizer = TextNormalizer(lowercase=True, strip_punctuation=True)

    def test_unicode_normalization(self):
        raw = "Mötley Crüe"
        expected = "motley crue"
        self.assertEqual(self.normalizer.normalize(raw), expected)

    def test_whitespace_collapsing(self):
        raw = "  hello   \n\t world  "
        expected = "hello world"
        self.assertEqual(self.normalizer.normalize(raw), expected)

    def test_punctuation_stripping(self):
        raw = "Hello, world!!! How's it going?"
        # Note: "How's" becomes "Hows" because punctuation is stripped
        expected = "hello world hows it going"
        self.assertEqual(self.normalizer.normalize(raw), expected)

    def test_no_lowercase_or_punct(self):
        custom_norm = TextNormalizer(lowercase=False, strip_punctuation=False)
        raw = "HELLO, World! \n\t "
        expected = "HELLO, World!"
        self.assertEqual(custom_norm.normalize(raw), expected)

    def test_non_string_inputs(self):
        self.assertEqual(self.normalizer.normalize(None), "")
        self.assertEqual(self.normalizer.normalize(12345), "12345")

if __name__ == "__main__":
    unittest.main()
