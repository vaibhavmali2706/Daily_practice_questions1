class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        l = 0
        cs = 0
        ml = float('inf')

        for right in range(len(nums)):
            cs += nums[right]

            while cs >= target:
                ml = min(ml, right - l + 1)
                cs -= nums[l]
                l += 1

        if ml == float('inf'):
            return 0
        return ml