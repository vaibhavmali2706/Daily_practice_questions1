class Solution:
    def sumOfUnique(self, nums: list[int]) -> int:
        freq=[0]*101
        for i in nums:
            freq[i]+=1
        sum=0
        for i in range(101):
            if freq[i]==1:
                sum+=i
        return sum