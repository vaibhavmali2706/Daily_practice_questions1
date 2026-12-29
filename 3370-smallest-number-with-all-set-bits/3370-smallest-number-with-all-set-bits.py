class Solution:
    def smallestNumber(self, n: int) -> int:
        s=n
        while s>0:
            n=n|s
            s=s>>1
        return n
        