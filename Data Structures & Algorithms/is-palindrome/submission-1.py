class Solution:
    def isPalindrome(self, s: str) -> bool:
        n = 0
        m = len(s) - 1
        while n < m:
            while n < m and not self.isAlphaNum(s[n]):
                n +=1
            while n < m and not self.isAlphaNum(s[m]):
                m -=1
            if s[n].lower() != s[m].lower():
                return False
            n +=1
            m -=1
        return True

    def isAlphaNum(self, c: str) -> bool:
        return (ord('A') <= ord(c) <= ord('Z')) or (ord('a') <= ord(c) <= ord('z')) or (ord('0') <= ord(c) <= ord('9'))