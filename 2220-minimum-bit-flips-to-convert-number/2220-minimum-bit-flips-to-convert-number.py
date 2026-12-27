class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        cnt = 0
        tr = start ^ goal
        for i in range(32):
            if tr & 1 == 1:
                cnt += 1
            tr = tr >> 1
        return cnt