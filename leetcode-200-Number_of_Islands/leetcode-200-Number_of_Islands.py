from collections import deque


class Solution:
    def numIslands(self, grid: list[list[str]]) -> int:
        row_len: int = len(grid)
        col_len: int = len(grid[0])
        islands: int = 0
        for row in range(row_len):
            for col in range(col_len):
                if grid[row][col] == '1':
                    islands += 1
                    next_cell: deque = deque([(row, col)])
                    grid[row][col] = '0'
                    while next_cell:
                        curr_row, curr_col = next_cell.popleft()
                        if curr_row - 1 >= 0 and grid[curr_row - 1][curr_col] == '1':
                            grid[curr_row - 1][curr_col] = '0'
                            next_cell.append((curr_row - 1, curr_col))
                        if curr_col - 1 >= 0 and grid[curr_row][curr_col - 1] == '1':
                            grid[curr_row][curr_col - 1] = '0'
                            next_cell.append((curr_row, curr_col - 1))
                        if curr_row + 1 < row_len and grid[curr_row + 1][curr_col] == '1':
                            grid[curr_row + 1][curr_col] = '0'
                            next_cell.append((curr_row + 1, curr_col))
                        if curr_col + 1 < col_len and grid[curr_row][curr_col + 1] == '1':
                            grid[curr_row][curr_col + 1] = '0'
                            next_cell.append((curr_row, curr_col + 1))
        return islands


if __name__ == "__main__":
    grid: list[list[str]] = [["1","1","1","1","0"],
                             ["1","1","0","1","0"],
                             ["1","1","0","0","0"],
                             ["0","0","0","0","0"]]

    result = Solution().numIslands(grid)
    print(result)
