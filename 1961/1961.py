class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        if s == "":
            return True
        l = len(s)
        o = ""
        for word in words:
            o += word
            if len(o) == len(s):
                return o == s

            if len(o) > len(s):
                return False
        return False
      
