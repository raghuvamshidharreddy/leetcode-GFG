class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:

        def successor(root):
            root = root.right
            while root.left:
                root = root.left
            return root

        def delete(root, key):
            if not root:
                return None

            if key < root.val:
                root.left = delete(root.left, key)

            elif key > root.val:
                root.right = delete(root.right, key)

            else:
                # Case 1: No left child
                if not root.left:
                    return root.right

                # Case 2: No right child
                if not root.right:
                    return root.left

                # Case 3: Two children
                temp = successor(root)
                root.val = temp.val
                root.right = delete(root.right, temp.val)

            return root

        return delete(root, key)