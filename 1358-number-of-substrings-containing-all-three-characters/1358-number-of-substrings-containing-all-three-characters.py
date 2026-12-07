class Solution:
    def numberOfSubstrings(self, s: str) -> int:
        cc={'a':0,'b':0,'c':0}
        ans=0
        l=0
        for r in range(len(s)):
            cc[s[r]]+=1
            while cc['a']>0 and cc['b']>0 and cc['c']>0:
                ans+=len(s)-r
                cc[s[l]]-=1
                l+=1
        return ans