import heapq

class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        n: int = len(points)
        
        # Calc the distances between each point
        adjacency_list = {i:[] for i in range(n)}

        for i in range(n):
            for j in range(i + 1, n):
                dist = (abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1]))
                adjacency_list[i].append((dist, j))
                adjacency_list[j].append((dist, i))
        
        visited = set()
        
        # (node #, cost)
        min_heap = [(0, 0)]

        cost = 0

        # continue until all nodes are added
        while (len(visited) < n):
            dist, node = heapq.heappop(min_heap)
            if (node in visited):
                continue

            # Add cost and visited
            cost += dist
            visited.add(node)
            
            
            # add new edges to heap
            for nei_cost, nei in adjacency_list[node]:
                if nei not in visited:
                    heapq.heappush(min_heap, (nei_cost, nei))
            

        return cost