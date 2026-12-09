class Solution:
    def search(self, nums: List[int], target: int) -> int:
        l = 0
        h = len(nums) -1
        while l<=h:
            m = (l + h) // 2
            g = nums[m]
            if g == target:
                return m
            elif g < target:
                l = m + 1
            else:
                h = m -1
        return -1