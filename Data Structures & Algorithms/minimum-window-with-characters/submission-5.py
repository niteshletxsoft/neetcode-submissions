from collections import defaultdict
class Solution:
    def minWindow(self, s: str, t: str) -> str:
        _t = defaultdict(int)
        _len = len(t)
        for l in t:
            _t[l] += 1
        l = 0
        best_l = 0
        best_len = float("inf")
        for r,c in enumerate(s):
            if _t.get(c, 0) > 0:
                _len -= 1
            _t[c] = _t.get(c, 0) - 1
            while _len == 0:
                if r - l + 1 < best_len:
                    best_len = r - l + 1
                    best_l = l
                _t[s[l]] +=1
                if _t[s[l]] > 0:
                    _len +=1
                l +=1
        if best_len == float("inf"):
            return ""
        else:
            return s[best_l:best_l+best_len]