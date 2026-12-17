class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        
        ws=sum(nums[:k])
        max_sum=ws
        for i in range(k,len(nums)):
            ws+=nums[i]-nums[i-k]
            max_sum=max(max_sum,ws)
            
        return max_sum/float(k)