class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        if not grid:
            return 0
        
        rows, cols = len(grid), len(grid[0])
        visited = set()
        numIslands = 0
        directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

        def bfs(r, c):
            q = collections.deque()
            q.append((r, c))
            visited.add((r, c))

            while q:
                row, col = q.popleft()
                """if (row, col) not in visited:
                    visited.append((r, c))"""
            
                for d in directions:
                    newr = row + d[0]
                    newc = col + d[1]
                    if (newr, newc) not in visited and newr >= 0 and newr < rows and newc >= 0 and newc < cols and grid[newr][newc] == "1":
                        q.append((newr, newc))
                        visited.add((newr, newc))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1" and (r, c) not in visited:
                    bfs(r, c)
                    numIslands += 1
        
        return numIslands