# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

#1. ans root, p, q are on both sides
#2. p or q, one of them LCA
#3. same as #1 but in the middle


class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def dfs(root, p, q) -> TreeNode:
            if root == p or root == q or root == None:
                return root
            
            left = dfs(root.left, p, q)
            right = dfs(root.right, p, q)

            # p and q found somewhere in the left/right, meaning the root is the split
            if left and right: 
                return root
            #if only one side came back with p or q
            if left: 
                return left
            if right: 
                return right


        return dfs(root, p, q)










            