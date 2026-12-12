class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        a,b,c,d = nums[-2],nums[-1],nums[0],nums[1]
        low,high = (-1)* 10 ** 5, 10 ** 5
        return max(low * a * b, high * a * b, low * c * d, high * c * d, low * a * d, high * a * d, low * a * c, high * a * c, low * b * d, high * b * d, low * b * c, high * b * c)
        # I am personally embarassed that this is my solution.
