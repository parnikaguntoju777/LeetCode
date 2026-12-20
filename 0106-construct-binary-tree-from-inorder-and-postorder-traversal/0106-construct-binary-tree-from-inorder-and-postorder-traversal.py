class Solution:
    def buildTree(self, inorder: List[int], postorder: List[int]) -> Optional[TreeNode]:
        positions = {value: i for i, value in enumerate(inorder)}
        self.index = len(postorder) - 1

        def build(left, right):
            if left > right:
                return None

            value = postorder[self.index]
            self.index -= 1

            root = TreeNode(value)
            mid = positions[value]

            root.right = build(mid + 1, right)
            root.left = build(left, mid - 1)

            return root

        return build(0, len(inorder) - 1)