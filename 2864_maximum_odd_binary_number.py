class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        chars = Counter(s)

        return '1' * (chars['1'] - 1) + '0' * chars['0'] + '1'
