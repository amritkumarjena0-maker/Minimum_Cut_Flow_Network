from collections import deque

class MinimumCutFlowNetwork:
    
    def __init__(self, vertices):
        self.vertices = vertices
        self.graph = [[0] * vertices for _ in range(vertices)]
        
    def add_edge(self, source, destination, capacity):
        self.graph[source][destination] = capacity
        
    def bfs(self, residual, source, sink, parent):
        visited = [False] * self.vertices
        queue = deque([source])
        visited[source] = True
        
        while queue:
            u = queue.popleft()
            
            for v in range(self.vertices):
                if not visited[v] and residual[u][v] > 0:
                    queue.append(v)
                    visited[v] = True
                    parent[v] = u
                    
        return visited[sink]
    
    def min_cut(self, source, sink):
        residual = [row[:] for row in self.graph]
        parent = [-1] * self.vertices
        max_flow = 0
        
        while self.bfs(residual, source, sink, parent):
            path_flow = float('inf')
            v = sink
            
            while v != source:
                u = parent[v]
                path_flow = min(path_flow, residual[u][v])
                v = u
                
            v = sink
            
            while v != source:
                u = parent[v]
                residual[u][v] -= path_flow
                residual[v][u] += path_flow
                v = u
                
            max_flow += path_flow
        
        visited = [False] * self.vertices
        queue = deque([source])
        visited[source] = True
        
        while queue:
            u = queue.popleft()
            
            for v in range(self.vertices):
                if not visited[v] and residual[u][v] > 0:
                    visited[v] = True
                    queue.append(v)
                    
        print("\n========== MINIMUM CUT ==========")
        print("Maximum Flow:", max_flow)
        
        print("\nMinimum Cut Edges:")
        
        cut_capacity = 0
        
        for u in range(self.vertices):
            for v in range(self.vertices):
                if visited[u] and not visited[v] and self.graph[u][v] > 0:
                    print(f"{u} -> {v} : {self.graph[u][v]}")
                    cut_capacity += self.graph[u][v]
        
        print("\nMinimum Cut Capacity:", cut_capacity)

if __name__ == "__main__":

    vertices = 6
    network = MinimumCutFlowNetwork(vertices)

    network.add_edge(0, 1, 16)
    network.add_edge(0, 2, 13)
    network.add_edge(1, 2, 10)
    network.add_edge(1, 3, 12)
    network.add_edge(2, 1, 4)
    network.add_edge(2, 4, 14)
    network.add_edge(3, 2, 9)
    network.add_edge(3, 5, 20)
    network.add_edge(4, 3, 7)
    network.add_edge(4, 5, 4)

    source = 0
    sink = 5

    print("===================================")
    print("     MINIMUM CUT FLOW NETWORK")
    print("===================================")

    network.min_cut(source, sink)
