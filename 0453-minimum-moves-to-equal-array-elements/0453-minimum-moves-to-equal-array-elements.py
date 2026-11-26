class Solution:
    def minMoves(self, nums: list[int]) -> int:
        u = min(nums)
        moves = 0
        for i in nums:
            moves+=i-u
        return moves