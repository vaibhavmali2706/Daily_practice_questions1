class Solution:
    def firstMissingPositive(self, nums: list[int]) -> int:
        ert=[0]*(len(nums)+1)
        for i in nums:
            if i>0 and i<=len(nums):
                ert[i]=1
        for i in range(1,len(ert)):
            if ert[i]==0:
                return i
        return len(ert)
        