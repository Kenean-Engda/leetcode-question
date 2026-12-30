class Solution:
    def largestAltitude(self, gain: list[int]) -> int:
        highest = 0
        points = 0

        for i in gain:
            points += i

            if points > highest:
                highest = points

        return highest
