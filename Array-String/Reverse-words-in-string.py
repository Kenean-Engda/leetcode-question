class Solution:
    def reverseWords(self, s: str) -> str:
        new_s = s.split()
        new_s.reverse()
        return " ".join(new_s)
