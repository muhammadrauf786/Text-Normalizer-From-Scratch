import re
import string
import unicodedata

class TextNormalizer:
    def __init__(self, lowercase: bool = True, strip_punctuation: bool = True):
        """
        Initializes the normalizer with configuration flags.
        """
        self.lowercase = lowercase
        self.strip_punctuation = strip_punctuation
        # Create an optimized translation table for punctuation removal
        self.punct_table = str.maketrans('', '', string.punctuation)

    def _normalize_unicode(self, text: str) -> str:
        """
        Normalizes unicode characters to their closest ASCII equivalents.
        """
        # NFKD normalization decomposes characters (e.g., é -> e + ´)
        normalized = unicodedata.normalize('NFKD', text)
        # Encode to ascii ignoring errors to drop diacritics, then decode back
        return normalized.encode('ascii', 'ignore').decode('utf-8')

    def _collapse_whitespace(self, text: str) -> str:
        """
        Replaces multiple spaces, tabs, and newlines with a single space.
        """
        return re.sub(r'\s+', ' ', text).strip()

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
            text = text.translate(self.punct_table)

        # 4. Collapse whitespace
        text = self._collapse_whitespace(text)

        return text

if __name__ == "__main__":
    raw_texts = [
        "Café au lait is very good!",
        "This    has\n\n\ttoo much   whitespace.",
        "Hello, World! How are you doing today??"
    ]
    
    normalizer = TextNormalizer(lowercase=True, strip_punctuation=True)
    
    print("Normalizing texts:")
    for raw in raw_texts:
        normalized = normalizer.normalize(raw)
        print(f"Raw: '{raw}' -> Normalized: '{normalized}'")
