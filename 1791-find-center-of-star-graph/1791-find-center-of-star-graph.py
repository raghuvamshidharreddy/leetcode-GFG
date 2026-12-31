class Solution:
    def findCenter(self, edges: list[list[int]]) -> int:
        dic={}
        for i,j in edges:
            dic[i]=dic.get(i,0)+1
            dic[j]=dic.get(j,0)+1
        ne=len(edges)
        print(dic)
        for i,j in dic.items():
            if j==ne:
                return i