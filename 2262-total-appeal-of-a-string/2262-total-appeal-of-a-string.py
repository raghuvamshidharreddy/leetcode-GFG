class Solution:
    def appealSum(self, s: str) -> int:
        dic = [0] * len(s)
        seen = {}

        for i, ch in enumerate(s):
            if ch in seen:
                dic[i] = dic[i-1] + i - seen[ch]
            else:
                dic[i] = (dic[i-1] if i > 0 else 0) + i + 1

            seen[ch] = i

        return sum(dic)