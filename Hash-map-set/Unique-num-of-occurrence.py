class Solution:
    def uniqueOccurrences(self, arr: list[int]) -> bool:
        count = {}
        seen = set()

        for num in arr:
            count[num] = count.get(num, 0) + 1

        for v in count.values():
            if v in seen:
                return False
            seen.add(v)

        return True
