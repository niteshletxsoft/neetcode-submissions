class Solution:
    def isPalindrome(self, string: str) -> bool:
        # We will sove it with the two pointers
        n = 0
        m = len(string) - 1
        while n < m:
            while n < m and not self.isAlphaNum(string[n]):
                n +=1
            while n < m and not self.isAlphaNum(string[m]):
                m -=1
            if string[n].lower() != string[m].lower():
                return False
            n +=1
            m -=1
        return True

    def isAlphaNum(self, chr: str) -> bool:
        if (ord('A') <= ord(chr) <= ord('Z')) or (ord('a') <= ord(chr) <= ord('z')) or (ord('0') <= ord(chr) <= ord('9')):
            return True
        return False