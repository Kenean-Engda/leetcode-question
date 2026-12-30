class Solution:
    def removeStars(self, s: str) -> str:
        new_s = []

        for char in s:
            if char != "*":
                new_s.append(char)
            elif char == "*":
                new_s.pop()

        return "".join(new_s)
