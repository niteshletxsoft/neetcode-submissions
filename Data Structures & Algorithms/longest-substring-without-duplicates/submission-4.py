class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        passed = set()
        l = 0
        max_str = 0
        for r in range(len(s)):
            while s[r] in passed:
                passed.remove(s[l])
                l +=1
            passed.add(s[r])
            max_str = max(max_str, r - l + 1)
        return max_str