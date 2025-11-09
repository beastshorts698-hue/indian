class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:
    def __init__(self):
        self.root = None

    def insert(self, root, data):
        if root is None:
            return Node(data)
        elif data < root.data:
            root.left = self.insert(root.left, data)
        elif data > root.data:
            root.right = self.insert(root.right, data)
        else:
            print(f"Duplicate value {data} not inserted!")
        return root

    def delete(self, root, key):
        if root is None:
            return root
        if key < root.data:
            root.left = self.delete(root.left, key)
        elif key > root.data:
            root.right = self.delete(root.right, key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            temp = self.find_min(root.right)
            root.data = temp.data
            root.right = self.delete(root.right, temp.data)
        return root

    def find_min(self, root):
        while root.left:
            root = root.left
        return root

    def search(self, root, key):
        if root is None:
            return False
        if root.data == key:
            return True
        elif key < root.data:
            return self.search(root.left, key)
        else:
            return self.search(root.right, key)

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)

    def preorder(self, root):
        if root:
            print(root.data, end=" ")
            self.preorder(root.left)
            self.preorder(root.right)

    def postorder(self, root):
        if root:
            self.postorder(root.left)
            self.postorder(root.right)
            print(root.data, end=" ")

    def depth(self, root):
        if root is None:
            return 0
        return max(self.depth(root.left), self.depth(root.right)) + 1

    def mirror(self, root):
        if root is None:
            return None
        root.left, root.right = self.mirror(root.right), self.mirror(root.left)
        return root

    def copy_tree(self, root):
        if root is None:
            return None
        new_node = Node(root.data)
        new_node.left = self.copy_tree(root.left)
        new_node.right = self.copy_tree(root.right)
        return new_node

    def display_parent_child(self, root):
        if root:
            if root.left or root.right:
                print(f"Parent {root.data} -> ", end="")
                if root.left:
                    print(f"Left: {root.left.data} ", end="")
                if root.right:
                    print(f"Right: {root.right.data}", end="")
                print()
            self.display_parent_child(root.left)
            self.display_parent_child(root.right)

    def display_leaf_nodes(self, root):
        if root:
            if root.left is None and root.right is None:
                print(root.data, end=" ")
            self.display_leaf_nodes(root.left)
            self.display_leaf_nodes(root.right)

    def display_level_wise(self, root):
        if root is None:
            return
        queue = [root]
        while queue:
            size = len(queue)
            for _ in range(size):
                node = queue.pop(0)
                print(node.data, end=" ")
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            print()


if __name__ == "__main__":
    bst = BST()
    root = None

    while True:
        print("\n--- Binary Search Tree Operations ---")
        print("1. Insert\n2. Delete\n3. Search\n4. Traversals\n5. Depth")
        print("6. Mirror\n7. Copy\n8. Parent-Child\n9. Leaf Nodes\n10. Level Wise\n11. Exit")
        choice = int(input("Enter your choice: "))

        if choice == 1:
            val = int(input("Enter value to insert: "))
            root = bst.insert(root, val)
        elif choice == 2:
            val = int(input("Enter value to delete: "))
            root = bst.delete(root, val)
        elif choice == 3:
            val = int(input("Enter value to search: "))
            print("Found!" if bst.search(root, val) else "Not Found!")
        elif choice == 4:
            print("Inorder: ", end=""); bst.inorder(root)
            print("\nPreorder: ", end=""); bst.preorder(root)
            print("\nPostorder: ", end=""); bst.postorder(root)
            print()
        elif choice == 5:
            print("Depth of tree:", bst.depth(root))
        elif choice == 6:
            root = bst.mirror(root)
            print("Mirror image created (Inorder): ", end="")
            bst.inorder(root); print()
        elif choice == 7:
            copy = bst.copy_tree(root)
            print("Copied tree (Inorder): ", end="")
            bst.inorder(copy); print()
        elif choice == 8:
            print("\nParent nodes with their children:")
            bst.display_parent_child(root)
        elif choice == 9:
            print("Leaf nodes: ", end="")
            bst.display_leaf_nodes(root); print()
        elif choice == 10:
            print("Level wise display:")
            bst.display_level_wise(root)
        elif choice == 11:
            print("Exiting...")
            break
        else:
            print("Invalid choice! Try again.")
