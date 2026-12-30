class Solution:
    def closeStrings(self, word1: str, word2: str) -> bool:
        if set(word1) == set(word2) and len(word1) == len(word2):
            count_word1 = {}
            count_word2 = {}

            for num in word1:
                count_word1[num] = count_word1.get(num, 0) + 1

            for num in word2:
                count_word2[num] = count_word2.get(num, 0) + 1

            return sorted(count_word1.values()) == sorted(count_word2.values())

        return False
