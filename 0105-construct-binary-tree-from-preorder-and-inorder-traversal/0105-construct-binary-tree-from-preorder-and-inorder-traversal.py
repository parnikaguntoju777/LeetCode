
class Solution:
    def buildTree(self, preorder, inorder):
        positions = {value: i for i, value in enumerate(inorder)}
        self.index = 0

        def build(left, right):
            if left > right:
                return None

            value = preorder[self.index]
            self.index += 1

            root = TreeNode(value)
            mid = positions[value]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)

            return root

        return build(0, len(inorder) - 1)
