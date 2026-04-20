from collections import deque


class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def level_order_traversal(root):
    if not root:
        return []

    queue = deque([root])
    result = []

    while queue:
        level_size = len(queue)
        current_level = []

        for _ in range(level_size):
            node = queue.popleft()
            current_level.append(node.val)

            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)

        result.append(current_level)

    return result


if __name__ == "__main__":
    t1 = TreeNode(1, TreeNode(2, TreeNode(4), TreeNode(5)), TreeNode(3, TreeNode(6), TreeNode(7)))
    assert level_order_traversal(t1) == [[1], [2, 3], [4, 5, 6, 7]]

    t2 = TreeNode(10, TreeNode(20, TreeNode(40)), TreeNode(30, right=TreeNode(60)))
    assert level_order_traversal(t2) == [[10], [20, 30], [40, 60]]

    t3 = TreeNode(5, TreeNode(3, TreeNode(1), TreeNode(4)), TreeNode(8, right=TreeNode(9, right=TreeNode(7))))
    assert level_order_traversal(t3) == [[5], [3, 8], [1, 4, 9], [7]]