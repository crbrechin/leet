class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        mx = 0
        for sentence in sentences:
            mx = max(mx, len(sentence.split(" ")))
        return mx
