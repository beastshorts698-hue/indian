class DisjointSet:
    def __init__(self, n):
        self.parent = [i for i in range(n)]
        self.rank = [0] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        rootX = self.find(x)
        rootY = self.find(y)
        if rootX != rootY:
            if self.rank[rootX] < self.rank[rootY]:
                self.parent[rootX] = rootY
            elif self.rank[rootX] > self.rank[rootY]:
                self.parent[rootY] = rootX
            else:
                self.parent[rootY] = rootX
                self.rank[rootX] += 1


class Graph:
    def __init__(self, vertices):
        self.V = vertices
        self.edges = []  # store edges in form (weight, src, dest)
        self.dept_names = []

    def add_department(self, name):
        self.dept_names.append(name)

    def add_edge(self, src, dest, weight):
        self.edges.append((weight, src, dest))

    def kruskal_mst(self):
        self.edges.sort()  # sort edges by weight
        ds = DisjointSet(self.V)
        mst = []
        total_cost = 0

        for weight, u, v in self.edges:
            if ds.find(u) != ds.find(v):
                ds.union(u, v)
                mst.append((u, v, weight))
                total_cost += weight

        print("\nMinimum Spanning Tree using Kruskal's Algorithm:")
        for u, v, weight in mst:
            print(f"{self.dept_names[u]} -- {self.dept_names[v]}  --> {weight} meters")
        print(f"\nTotal distance of MST: {total_cost} meters")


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
        src, dest, weight = map(int, input(f"Edge {i + 1}: ").split())
        g.add_edge(src, dest, weight)

    g.kruskal_mst()
