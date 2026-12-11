class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        f=defaultdict(int)
        l=0
        ans=0
        for r in range(len(s)):
            f[s[r]]+=1
            maxf=max(f.values())
            c=r-l+1
            if c-maxf<=k:
                ans=max(ans,r-l+1)
            else:
                f[s[l]]-=1
                l+=1
        return ans