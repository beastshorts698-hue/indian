def heapify(a, n, i):
    l = 2 * i + 1
    r = 2 * i + 2
    largest = i

    # Check if left child exists and is greater than root
    if l < n and a[l] > a[largest]:
        largest = l

    # Check if right child exists and is greater than largest so far
    if r < n and a[r] > a[largest]:
        largest = r

    # Change root if needed
    if largest != i:
        a[i], a[largest] = a[largest], a[i]
        heapify(a, n, largest)  # Recursively heapify the affected subtree


def heapSort(a):
    n = len(a)

    # Build a maxheap
    for i in range(n // 2 - 1, -1, -1):
        heapify(a, n, i)

    # Extract elements one by one
    for i in range(n - 1, 0, -1):
        a[i], a[0] = a[0], a[i]  # Swap
        heapify(a, i, 0)


# Input and output
a = list(map(int, input("Enter numbers separated by space: ").split()))
heapSort(a)
print("Sorted:", a)
