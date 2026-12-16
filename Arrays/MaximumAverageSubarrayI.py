class Solution:
    def findMaxAverage(self, nums: List[int], k: int) -> float:
        total=0
        for i in range(k):
            total+=nums[i]
        max_sum=total
        for i in range(k,len(nums)):
            total=total-nums[i-k]+nums[i]
            max_sum=max(max_sum,total)

        return max_sum/k
