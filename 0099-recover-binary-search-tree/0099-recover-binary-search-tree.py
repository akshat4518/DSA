class Solution:
    def recoverTree(self, root: TreeNode | None) -> None:
        A = []

        def f(node):
            if not node:
                return

            f(node.left)
            A.append(node)
            f(node.right)

        f(root)

        first = None
        second = None

        for i in range(len(A) - 1):
            if A[i].val > A[i + 1].val:
                if first is None:
                    first = A[i]

                second = A[i + 1]

        if first and second:
            first.val, second.val = second.val, first.val