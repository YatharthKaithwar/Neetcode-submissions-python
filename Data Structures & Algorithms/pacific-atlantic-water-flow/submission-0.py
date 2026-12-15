class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        if not heights or not heights[0]:
            return []
        
        rows=len(heights)
        cols=len(heights[0])
        pacific = set()
        atlantic = set()

        def DFS(r,c,visited):
            visited.add((r,c))
            directions = [(0,1),(0,-1),(1,0),(-1,0)]

            for dr,dc in directions:
                nr = r+dr
                nc = c+dc
                if(0<=nr<rows and 0<=nc<cols and (nr,nc) not in visited and heights[nr][nc]>=heights[r][c]):
                    DFS(nr,nc,visited)
        for c in range(cols):
            DFS(0,c,pacific)
            DFS(rows-1,c,atlantic)
        for r in range(rows):
            DFS(r,0,pacific)
            DFS(r,cols-1,atlantic)
        return list(pacific & atlantic)

