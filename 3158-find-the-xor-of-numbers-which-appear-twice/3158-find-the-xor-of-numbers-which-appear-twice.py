class Solution:
    def duplicateNumbersXOR(self, nums: List[int]) -> int:
        dict = {}
        for i in nums:
            if i in dict:
                dict[i] += 1
            else:
                dict[i] = 1
        res = 0
        for key, value in dict.items():
            if value == 2:
                res = res ^ key
        return res