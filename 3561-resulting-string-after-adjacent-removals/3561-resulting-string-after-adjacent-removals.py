class Solution:
    def resultingString(self, s: str) -> str:
        l=list(s)
        stack=[]
        for i in l:
            stack.append(i)
            while(stack and len(stack)>=2 and (abs((ord(stack[-1])-ord('a') +1)%26 - (ord(stack[-2])-ord('a')+1)%26) ==1 or abs((ord(stack[-1])-ord('a') +1) - (ord(stack[-2])-ord('a')+1)) ==1)):
                    stack.pop()
                    stack.pop()
            
        ans=''.join(stack)
        print(ans)
        return ans