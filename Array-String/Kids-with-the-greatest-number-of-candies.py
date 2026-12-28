class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatest = max(candies)
        new_list = [num + extraCandies for num in candies]
        result = []
        for i in new_list:
            if i >= greatest:
                result.append(True)
            else:
                result.append(False)
        return result
