# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def constructMaximumBinaryTree(self, nums: list[int]) -> TreeNode | None:
        def rec(nums):
            if not nums:
                return 
            maxi=max(nums)
            root=TreeNode(maxi)
            root.right=rec(nums[nums.index(maxi)+1:])
            root.left=rec(nums[:nums.index(maxi)])
            return root
        root=rec(nums)
        return root
        