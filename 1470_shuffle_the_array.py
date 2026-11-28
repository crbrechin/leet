class Solution:
    def shuffle(self, nums: List[int], n: int) -> List[int]:
        output = []
        for i,j in zip(nums[:n], nums[n:]):
            output.append(i)
            output.append(j)
        return output
