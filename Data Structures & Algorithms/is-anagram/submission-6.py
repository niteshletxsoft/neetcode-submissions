class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        data = {}
        for i in range(0, len(s)):
            if s[i] not in data:
                data[s[i]] = 1
            else:
                data[s[i]] +=1
            if t[i] not in data:
                data[t[i]] = -1
            else:
                data[t[i]] -= 1
        for i, a in data.items():
            if a > 0:
                return False
        return True