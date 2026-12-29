class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        position = 0

        for num in s:
            if num in t[position:]:
                position += t[position:].index(num) + 1
            else:
                return False

        return True
