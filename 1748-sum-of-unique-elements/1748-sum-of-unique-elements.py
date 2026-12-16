class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        count = {}
        for num in nums:
            count[num] = count.get(num, 0) + 1
            
        unique_sum = sum(num for num, freq in count.items() if freq == 1)
        return unique_sum