class Solution:
    def flatten(self, root):
        if not root:
            return

        stack = [root]
        prev = None

        while stack:
            node = stack.pop()

            if prev:
                prev.left = None
                prev.right = node

            if node.right:
                stack.append(node.right)

            if node.left:
                stack.append(node.left)

            prev = node