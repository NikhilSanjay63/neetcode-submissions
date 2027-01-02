class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        graph = defaultdict(list)
        courses = prerequisites
        order = []

        for a,b in courses:
            graph[a].append(b)
        
        UNVISITED, VISITING, VISITED = 0, 1, 2

        states = [UNVISITED] * numCourses

        def dfs(node):
            state = states[node]

            if state == VISITING:
                return False
            elif state == VISITED:
                return True
            
            states[node] = VISITING

            for neighbour in graph[node]:
                if not dfs(neighbour):
                    return False
            
            states[node] = VISITED
            order.append(node)
            return True
        
        for i in range(numCourses):
            if not dfs(i):
                return []
        
        return order