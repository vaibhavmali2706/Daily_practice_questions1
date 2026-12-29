class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        res = 0
        seen = set()
        for i in nums:
            if i in seen:
                res = res ^ i
            else:
                seen.add(i)
        return res