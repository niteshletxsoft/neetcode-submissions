from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        _t = defaultdict(int)
        _s = defaultdict(int)
        _len = len(t)
        for l in t:
            _t[l] += 1
        l = 0
        matches = 0
        res = ''
        for r in range(len(s)):
            if s[r] in t:
                _s[s[r]] += 1
                if _t[s[r]] >= _s[s[r]]:
                    matches += 1
            while matches == _len:
                if len(res) == 0:
                    res = s[l:r+1]
                if len(res) > len(s[l:r+1]):
                    res = s[l:r+1]
                if s[l] in t:
                    _s[s[l]] -=1
                    if _t[s[l]] > _s[s[l]]:
                        matches -=1
                l +=1
        return res