from collections import defaultdict
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        data = defaultdict(int)
        left = 0
        right = 0
        max_len = 0
        maxf = 0
        while right < len(s):
            data[s[right]] += 1
            # check if the condition is match for length of the window - most frequent character <= k
            _len = right - left + 1
            maxf = max(maxf, data[s[right]])
            if (_len - maxf > k):
                data[s[left]] -=1
                left +=1
            else:
                max_len = _len
            right +=1
        return max_len