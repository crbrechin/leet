class Solution:
    def decodeMessage(self, key: str, message: str) -> str:
        translation = {' ': ' '}
        code = [c for c in key]
        alphabet = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
        while alphabet:
            k = code.pop(0)
            if k not in translation:
                translation[k] = alphabet.pop(0)
        
        return "".join([translation[c] for c in message])