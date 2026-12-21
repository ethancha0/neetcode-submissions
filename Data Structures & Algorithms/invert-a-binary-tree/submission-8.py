# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        # go down to bottom using dfs and reverse? 

        #base case 
        if root == None: 
            return 
        
        left = self.invertTree(root.left)
        right = self.invertTree(root.right)

        root.left, root.right = root.right, root.left

        return root


