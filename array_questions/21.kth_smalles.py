class TreeNode:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key
        self.count = 1  

def insert(root, key):
    if root is None:
        return TreeNode(key)
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    root.count += 1
    return root

def kth_smallest(root, k):
    if root is None:
        return None

    left_count = root.left.count if root.left else 0

    if k <= left_count:
        return kth_smallest(root.left, k)
    elif k > left_count + 1:
        return kth_smallest(root.right, k - left_count - 1)
    else:
        return root.val


root = None
elements = [7, 3, 1, 5, 9, 8, 2]
for el in elements:
    root = insert(root, el)

k = 3
print(f"The {k}th smallest element is: {kth_smallest(root, k)}")