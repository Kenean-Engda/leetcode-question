class Solution:
  def mergeAlternately(self, word1: str, word2: str) -> str:
    mergedword = word1 + word2
    w1 = 0
    w2 = len(word1)
    result = ""
    while w1 < len(word1) or w2 < len(mergedword):
      if w1 < len(word1):
        result += mergedword[w1]
        w1 += 1
      if w2 < len(mergedword):
        result += mergedword[w2]
        w2 += 1
    return result
