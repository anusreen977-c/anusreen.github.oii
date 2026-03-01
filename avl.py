class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right)

    def right_rotate(self, y):
        x = y.left
        T2 = x.right

        x.right = y
        y.left = T2

        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))

        return x

    def left_rotate(self, x):
        y = x.right
        T2 = y.left

        y.left = x
        x.right = T2

        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def insert(self, root, key):
        if not root:
            return Node(key)

        if key < root.key:
            root.left = self.insert(root.left, key)
        elif key > root.key:
            root.right = self.insert(root.right, key)
        else:
            return root

        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        balance = self.balance(root)

        # LL
        if balance > 1 and key < root.left.key:
            return self.right_rotate(root)

        # RR
        if balance < -1 and key > root.right.key:
            return self.left_rotate(root)

        # LR
        if balance > 1 and key > root.left.key:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL
        if balance < -1 and key < root.right.key:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def delete(self, root, key):
        if not root:
            return root

        if key < root.key:
            root.left = self.delete(root.left, key)
        elif key > root.key:
            root.right = self.delete(root.right, key)
        else:
            if not root.left:
                return root.right
            elif not root.right:
                return root.left

            temp = self.min_value_node(root.right)
            root.key = temp.key
            root.right = self.delete(root.right, temp.key)

        if not root:
            return root

        root.height = 1 + max(self.height(root.left),
                              self.height(root.right))

        balance = self.balance(root)

        # LL
        if balance > 1 and self.balance(root.left) >= 0:
            return self.right_rotate(root)

        # LR
        if balance > 1 and self.balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RR
        if balance < -1 and self.balance(root.right) <= 0:
            return self.left_rotate(root)

        # RL
        if balance < -1 and self.balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    def print_tree(self, root, level=0, prefix="Root: "):
        if root:
            result = " " * (level * 4) + prefix + str(root.key) + "\n"
            result += self.print_tree(root.left, level + 1, "L--- ")
            result += self.print_tree(root.right, level + 1, "R--- ")
            return result
        return ""


# ================= MAIN PROGRAM =================

avl = AVLTree()

# ---------------- TREE 1 ----------------
root1 = None
values1 = [78, 67, 90, 50, 75]

for val in values1:
    root1 = avl.insert(root1, val)

tree1_initial = "Tree 1 - Initial AVL:\n"
tree1_initial += avl.print_tree(root1)

# Insert 70
root1 = avl.insert(root1, 70)

tree1_after_insert = "\nTree 1 - After Inserting 70:\n"
tree1_after_insert += avl.print_tree(root1)


# ---------------- TREE 2 ----------------
root2 = None
values2 = [50, 40, 60, 30, 45, 55, 10]

for val in values2:
    root2 = avl.insert(root2, val)

tree2_initial = "\nTree 2 - Initial AVL:\n"
tree2_initial += avl.print_tree(root2)

# Delete 55
root2 = avl.delete(root2, 55)

tree2_after_delete = "\nTree 2 - After Deleting 55:\n"
tree2_after_delete += avl.print_tree(root2)


# Print Results
print(tree1_initial)
print(tree1_after_insert)
print(tree2_initial)
print(tree2_after_delete)

# Save to file
with open("avl_results.txt", "w", encoding="utf-8") as f:
    f.write(tree1_initial)
    f.write(tree1_after_insert)
    f.write(tree2_initial)
    f.write(tree2_after_delete)

print("\nResults saved to avl_results.txt")