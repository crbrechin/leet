class Solution:
    def createTargetArray(self, nums: list[int], index: list[int]) -> list[int]:
        output = []
        for i, n in zip(index, nums):
            output.insert(i, n)
        return output
