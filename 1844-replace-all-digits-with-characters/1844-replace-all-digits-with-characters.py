class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(ch,val):
            val=int(val)
            return chr((ord('a')+(ord(ch)+val)%97))
        s=list(s)
        for i in range(1,len(s),2):
            s[i]=shift(s[i-1],s[i])
        print(ord('z'))
        return ''.join(s)