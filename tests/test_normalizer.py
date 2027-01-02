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

    def test_punctuation_never_joins_words(self):
        # Punctuation with no space around it used to glue words together.
        self.assertEqual(self.normalizer.normalize("hello,world"), "hello world")
        self.assertEqual(self.normalizer.normalize("well-known"), "well known")
        self.assertEqual(self.normalizer.normalize("10/10"), "10 10")
        self.assertEqual(
            self.normalizer.normalize("hello\u2014world"), "hello world"
        )

    def test_apostrophe_and_decimal_numbers_survive(self):
        self.assertEqual(self.normalizer.normalize("don't stop"), "dont stop")
        self.assertEqual(
            self.normalizer.normalize("pi is 3.14 not 1,000"),
            "pi is 3.14 not 1,000",
        )

    def test_letters_without_ascii_decomposition(self):
        # NFKD alone deleted these letters entirely.
        self.assertEqual(self.normalizer.normalize("straße"), "strasse")
        self.assertEqual(self.normalizer.normalize("Æsop and Œuvre"), "aesop and oeuvre")
        self.assertEqual(self.normalizer.normalize("Łódź"), "lodz")
        self.assertEqual(self.normalizer.normalize("smørrebrød"), "smorrebrod")

    def test_typographic_punctuation_becomes_ascii(self):
        gentle = TextNormalizer(lowercase=False, strip_punctuation=False)
        self.assertEqual(gentle.normalize("“quoted” text"), '"quoted" text')
        self.assertEqual(gentle.normalize("it’s fine"), "it's fine")
        self.assertEqual(gentle.normalize("wait… what"), "wait... what")
        self.assertEqual(gentle.normalize("hello\u2014world"), "hello-world")

    def test_invisible_and_control_characters(self):
        self.assertEqual(self.normalizer.normalize("a\u200bb"), "a b")
        self.assertEqual(self.normalizer.normalize("a\x00b"), "a b")
        self.assertEqual(self.normalizer.normalize("hello\U0001f44bworld"), "hello world")

    def test_characters_without_ascii_form_still_dropped(self):
        self.assertEqual(self.normalizer.normalize("中文 test 中文"), "test")

if __name__ == "__main__":
    unittest.main()
