class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        queue = deque()
        fresh = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1
        
        if fresh == 0:
            return 0
        
        minutes = 0
        directions = [(1,0),(-1,0),(0,-1),(0,1)]
        
        while queue:
            spread = False
            size = len(queue)

            for _ in range(size):
                 r,c = queue.popleft()
                 
                 for dr,dc in directions:
                    nx, ny = r + dr, c + dc
                    
                    if 0 <= nx < rows and 0 <= ny < cols and grid[nx][ny] == 1:
                        grid[nx][ny] = 2
                        spread = True
                        fresh -= 1
                        queue.append((nx,ny))
                    
            if spread:
                minutes += 1
            
        return minutes if fresh == 0 else -1

