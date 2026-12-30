class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:

        if not grid:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        visited = set()
        numIslands = 0

        def bfs(r, c):
            q = collections.deque([(r, c)])
            while q:
                row, col = q.popleft()
                for d in directions:
                    coord = (row + d[0], col + d[1])
                    newr = row + d[0]
                    newc = col + d[1]
                    if coord not in visited and newr >= 0 and newr < rows and newc >= 0 and newc < cols and grid[newr][newc] == "1":
                        visited.add(coord)
                        q.append(coord)
        
        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    if (r, c) not in visited:
                        visited.add((r, c))
                        numIslands += 1
                    bfs(r, c)

        return numIslands