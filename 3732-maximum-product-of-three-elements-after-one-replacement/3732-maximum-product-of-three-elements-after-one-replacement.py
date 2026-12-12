class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # if len(nums)==3:
        #     if nums.count(0)>1:
        #         return 0
        #     else:
        #         if 0 in nums:
        #             nums.remove(0)
        #             t=nums[-1]*nums[-2]*10**5 
        #             return t if t>0 else t*-1
        #         else:
        #             nums.sort()
        #             f=max(nums[0],nums[1],nums[2])
        #             if nums.count(f)==2:
        #                 s=f
        #             else:
        #                 s=float('-inf')
        #                 for i in nums:
        #                     if i<f:
        #                         s=max(abs(i),s)
        #             c=f*(s if s!=float('-inf') else f)
        #             return c*10**5 if c>0 else c*-1
        # nums.sort()
        # l=[nums[-1],nums[-2],nums[0],nums[1]]
        # ans=[0,0]
        # sign1=1
        # sign2=1
        # if l[0]<abs(l[-2]):
        #     ans[0]=l[-2]
        #     sign1=-1
        # else:
        #     ans[0]=l[0]
        # if l[1]<abs(l[-1]):
        #     ans[1]=l[-1]
        #     sign2=-1
        # else:
        #     ans[1]=l[1]
        # return ans[0]*ans[1]*sign1*sign2*10**5
        n = [abs(i) for i in nums]
        n.sort()
        return n[-1]*n[-2]*10**5
