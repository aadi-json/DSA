# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        idx = 0

        def solve(start, end):
            nonlocal idx
            if start > end:
                return None
            
            rootVal = preorder[idx]
            idx += 1

            root = TreeNode(rootVal)

            i = inorder.index(rootVal, start, end+1)

            root.left = solve(start, i-1)
            root.right = solve(i+1, end)

            return root
        
        return solve(0, len(inorder)-1)

