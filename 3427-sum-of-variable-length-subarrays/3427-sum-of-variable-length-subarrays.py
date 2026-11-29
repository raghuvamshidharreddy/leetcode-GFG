class Solution:
    def subarraySum(self, nums: List[int]) -> int:
        pre=[0]*len(nums)
        pre[0]=nums[0]
        for i in range(1,len(nums)):
            pre[i]=pre[i-1]+nums[i]
        ans=0
        for i,j in enumerate(nums):
            start=max(0,i-j)
            ans+=pre[i]-(pre[start-1] if start>=1 else 0)
        return ans