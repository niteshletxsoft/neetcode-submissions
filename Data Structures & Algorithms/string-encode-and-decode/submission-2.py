import re
class Solution:
    def encode(self, strs: List[str]) -> str:
        encoded = ""
        for str in strs:
            encoded += f"{len(str)}#{str}"
        return encoded

    def decode(self, s: str) -> List[str]:
        result = []
        index = 0
        while (len(s) > 0):
            _len = re.compile(r'\d+').search(s, pos=index).group()
            result.append(s[index + len(_len) + 1: index + len(_len) + 1 + int(_len)])
            index += int(_len) + len(_len) + 1
            if (len(s) == index):
                break
        return result