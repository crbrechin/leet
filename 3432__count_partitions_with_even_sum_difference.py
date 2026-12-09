class Solution:
    def countPartitions(self, nums: List[int]) -> int:
        left,right = 0, sum(nums)
        count = 0

        for i in range(len(nums) - 1):
            left += nums[i]
            right -= nums[i]
            d = (right - left) % 2
            if d == 0:
                count += 1
        return count