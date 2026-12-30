class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        c=Counter(arr)
        t=[]
        for i in c.keys():
            if c[i]==1:
                t.append(i)
        print(t)
        if k>len(t) or t==[]:
            return ''
        else:
            return t[k-1]