class Solution:
    def minSteps(self, s: str, t: str) -> int:
        from collections import Counter
        cs=Counter(s)
        ct=Counter(t)
        ans=0
        for i,j in cs.items():
            if i in ct:
                ans+=(j-ct[i]) if j-ct[i]>0 else 0
            else:
                ans+=j
        return ans