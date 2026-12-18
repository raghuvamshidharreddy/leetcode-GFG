
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m={}
        for i,j in enumerate(nums):
            m[j]=i
        for i in range(len(nums)):
            t=target-nums[i]
            if(m.get(t)!=None and (i!=m.get(t))):
                return[i,m.get(t)]