import sys

class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.graph = [[0 for _ in range(vertices)] for _ in range(vertices)]
        self.dept_names = []

    def add_department(self, name):
        self.dept_names.append(name)

    def add_edge(self, u, v, w):
        self.graph[u][v] = w
        self.graph[v][u] = w  # undirected graph

    def print_mst(self, parent):
        total_cost = 0
        print("\nMinimum Spanning Tree using Prim's Algorithm:")
        for i in range(1, self.V):
            print(f"{self.dept_names[parent[i]]} -- {self.dept_names[i]}  --> {self.graph[i][parent[i]]} meters")
            total_cost += self.graph[i][parent[i]]
        print(f"\nTotal distance of MST: {total_cost} meters")

    def min_key(self, key, mst_set):
        min_val = sys.maxsize
        min_index = -1
        for v in range(self.V):
            if key[v] < min_val and not mst_set[v]:
                min_val = key[v]
                min_index = v
        return min_index

    def prim_mst(self):
        key = [sys.maxsize] * self.V
        parent = [None] * self.V
        key[0] = 0
        mst_set = [False] * self.V
        parent[0] = -1

        for _ in range(self.V):
            u = self.min_key(key, mst_set)
            mst_set[u] = True

            for v in range(self.V):
                if self.graph[u][v] > 0 and not mst_set[v] and key[v] > self.graph[u][v]:
                    key[v] = self.graph[u][v]
                    parent[v] = u

        self.print_mst(parent)


# ---------------------- MAIN PROGRAM ----------------------
if __name__ == "__main__":
    print("Enter the number of departments in the campus: ")
    n = int(input())
    g = Graph(n)

    print("\nEnter department names:")
    for i in range(n):
        name = input(f"Department {i + 1}: ")
        g.add_department(name)

    print("\nEnter the number of connections (edges): ")
    e = int(input())

    print("\nEnter connection details (format: src_index dest_index distance):")
    print("Example: 0 1 10 means Dept0 <-> Dept1 distance 10 meters")

    for i in range(e):
        u, v, w = map(int, input(f"Edge {i + 1}: ").split())
        g.add_edge(u, v, w)

    g.prim_mst()
