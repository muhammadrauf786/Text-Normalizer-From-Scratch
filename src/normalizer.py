import re
import string
import unicodedata

# Letters that NFKD does not decompose into ASCII, so the ASCII step below
# used to delete them: "straße" became "strae" and "Łódź" became "odz".
_SPECIAL_LETTERS = {
    "ß": "ss",
    "ẞ": "SS",
    "æ": "ae",
    "Æ": "AE",
    "œ": "oe",
    "Œ": "OE",
    "ø": "o",
    "Ø": "O",
    "đ": "d",
    "Đ": "D",
    "ð": "d",
    "Ð": "D",
    "ł": "l",
    "Ł": "L",
    "þ": "th",
    "Þ": "TH",
    "ı": "i",
    "ŋ": "n",
    "Ŋ": "N",
    "ħ": "h",
    "Ħ": "H",
    "ŧ": "t",
    "Ŧ": "T",
}

# Typographic punctuation becomes its ASCII equivalent first, so the
# strip_punctuation flag still decides whether it stays or goes. Deleting
# it outright used to join words: an em dash between two words glued
# them into one.
_TYPOGRAPHIC_PUNCTUATION = {
    "\u2018": "'",
    "\u2019": "'",
    "\u201a": "'",
    "\u201b": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\u201e": '"',
    "\u00ab": '"',
    "\u00bb": '"',
    "\u2010": "-",
    "\u2011": "-",
    "\u2013": "-",
    "\u2014": "-",
    "\u2015": "-",
    "\u2212": "-",
    "\u2026": "...",
    "\u00b7": ".",
    "\u2022": ".",
    "\u2032": "'",
    "\u2033": '"',
}

# Invisible characters: a zero width space is a word break, while the
# joiners, byte order mark and soft hyphen sit inside a word and must
# simply disappear.
_INVISIBLE = {
    "\u200b": " ",
    "\u200c": "",
    "\u200d": "",
    "\ufeff": "",
    "\u00ad": "",
}

_TRANSLATION_TABLE = str.maketrans(
    {**_SPECIAL_LETTERS, **_TYPOGRAPHIC_PUNCTUATION, **_INVISIBLE}
)


class TextNormalizer:
    def __init__(self, lowercase: bool = True, strip_punctuation: bool = True):
        """
        Initializes the normalizer with configuration flags.
        """
        self.lowercase = lowercase
        self.strip_punctuation = strip_punctuation
        self.punctuation = set(string.punctuation)

    def _normalize_unicode(self, text: str) -> str:
        """
        Normalizes unicode characters to their closest ASCII equivalents.

        Characters with no ASCII form are dropped, but a punctuation mark,
        symbol, separator or control character becomes a space instead of
        vanishing, so the words around it are never glued together.
        """
        text = text.translate(_TRANSLATION_TABLE)
        # NFKD normalization decomposes characters (e.g., é -> e + ´)
        normalized = unicodedata.normalize("NFKD", text)
        kept = []
        for char in normalized:
            if ord(char) < 128:
                # Keep printable ASCII and whitespace. Other control
                # characters (NUL and friends) act as separators.
                if char.isspace() or unicodedata.category(char) != "Cc":
                    kept.append(char)
                else:
                    kept.append(" ")
                continue
            category = unicodedata.category(char)
            if category.startswith("M"):
                # Combining accent left over from decomposition: drop it.
                continue
            if category[0] in "PSZC":
                # Punctuation, symbol, separator or format character with
                # no ASCII equivalent: keep the word boundary.
                kept.append(" ")
            # Letters and numbers with no ASCII decomposition (for example
            # Chinese characters) are deleted, as documented.
        return "".join(kept)

    def _strip_punctuation(self, text: str) -> str:
        """
        Removes ASCII punctuation without joining the words around it.

        Punctuation becomes a space, so "hello,world" and "well-known"
        stay two words. Two exceptions keep their meaning: an apostrophe
        between letters is deleted ("don't" -> "dont") and a dot or comma
        between digits is kept ("3.14" and "1,000" stay intact).
        """
        result = []
        for index, char in enumerate(text):
            if char not in self.punctuation:
                result.append(char)
                continue
            previous = text[index - 1] if index > 0 else ""
            following = text[index + 1] if index + 1 < len(text) else ""
            if char == "'" and previous.isalpha() and following.isalpha():
                continue
            if char in ".," and previous.isdigit() and following.isdigit():
                result.append(char)
                continue
            result.append(" ")
        return "".join(result)

    def _collapse_whitespace(self, text: str) -> str:
        """
        Replaces multiple spaces, tabs, and newlines with a single space.
        """
        return re.sub(r"\s+", " ", text).strip()

    def normalize(self, text: str) -> str:
        """
        Applies the full normalization pipeline to the input text.
        """
        if not isinstance(text, str):
            if text is None:
                return ""
            text = str(text)

        # 1. Unicode normalization
        text = self._normalize_unicode(text)

        # 2. Lowercase (optional)
        if self.lowercase:
            text = text.lower()

        # 3. Punctuation removal (optional)
        if self.strip_punctuation:
            text = self._strip_punctuation(text)

        # 4. Collapse whitespace
        text = self._collapse_whitespace(text)

        return text


if __name__ == "__main__":
    raw_texts = [
        "Café au lait is very good!",
        "This    has\n\n\ttoo much   whitespace.",
        "Hello, World! How are you doing today??",
        "Well-known words\u2013like straße\u2013stay readable.",
    ]

    normalizer = TextNormalizer(lowercase=True, strip_punctuation=True)

    print("Normalizing texts:")
    for raw in raw_texts:
        normalized = normalizer.normalize(raw)
        print(f"Raw: '{raw}' -> Normalized: '{normalized}'")
