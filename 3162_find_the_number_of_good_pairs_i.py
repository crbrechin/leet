class Solution:
    def numberOfPairs(self, nums1: List[int], nums2: List[int], k: int) -> int:
        consistent = 0
        for i in nums1:
            for j in nums2:
                if i % (j * k) == 0:
                    print(f'({i}, {j})') # DEBUG
                    consistent += 1
        return consistent
