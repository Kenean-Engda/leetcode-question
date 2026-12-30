class Solution:
    def maxVowels(self, s: str, k: int) -> int:
        vowels = ["a", "e", "i", "o", "u"]
        num_v = 0

        for i in range(k):
            if s[i] in vowels:
                num_v += 1

        max_num_v = num_v

        for i in range(k, len(s)):
            if s[i-k] in vowels:
                num_v -= 1

            if s[i] in vowels:
                num_v += 1

            max_num_v = max(max_num_v, num_v)

        return max_num_v
