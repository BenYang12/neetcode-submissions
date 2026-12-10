class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        ROWS, COLS = len(grid), len(grid[0])


        def bfs(r, c):
            q = deque()
            visit = set()

            q.append((r,c))
            visit.add((r,c))

            while q:
                for i in range(len(q)):
                    r, c = q.popleft()
                    directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]

                    for dr, dc in directions:
                        nr, nc = r + dr, c + dc

                        if min(nr, nc) < 0 or nr == ROWS or nc == COLS or (nr, nc) in visit or grid[nr][nc] == "0":
                            continue
                        
                        q.append((nr, nc))
                        visit.add((nr,nc))
                        grid[nr][nc] = "0"
                        





        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    res += 1
                    bfs(r,c)
        
        return res
        