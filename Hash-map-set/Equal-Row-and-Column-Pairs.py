class Solution:
    def equalPairs(self, grid: list[list[int]]) -> int:
        n = len(grid)
        count = 0

        for i in range(n):
            for j in range(n):
                column = []

                for k in range(n):
                    column.append(grid[k][j])

                if grid[i] == column:
                    count += 1

        return count
