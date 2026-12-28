class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = []
        indexs = []
        new_str = list(s)
        vowel_list = ["a", "e", "i", "o", "u"]

        for i, char in enumerate(s):
            if char.lower() in vowel_list:
                vowels.append(char)
                indexs.append(i)

        vowels.reverse()

        for i, v in enumerate(vowels):
            new_str[indexs[i]] = v

        return "".join(new_str)
