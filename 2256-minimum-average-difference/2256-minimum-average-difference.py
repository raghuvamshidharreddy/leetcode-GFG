class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        n=len(nums)
        pre_sum=[0]*n
        pre_sum[0]=nums[0]
        for i in range(1,n):
            pre_sum[i]=nums[i]+pre_sum[i-1]
        temp=float('inf')
        ans=0
        for idx,num in enumerate(pre_sum):
            if idx<n-1:
                t=abs(num//(idx+1)-(pre_sum[-1]-num)//(n-idx-1))
                if t<temp:
                    ans=idx
                    temp=t
        print(temp)
        if sum(nums)//n <temp:
            return n-1
        return ans 
