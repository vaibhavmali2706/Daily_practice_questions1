class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        n = len(nums)
        present = [False] * (n+1)
        r = []
        for v in nums:
            present[v] = True                 
        return [i for i in range(1, n+1) if not present[i]]