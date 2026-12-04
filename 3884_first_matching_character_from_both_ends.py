class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        for x,(i,j) in enumerate(zip(s, s[::-1])):
            if i == j:
                return x
        return -1
