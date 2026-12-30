# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

# every node must be balanced 
# a node is balanced when the left/right subtrees differ no more than 1 
# we need to track the 'height' at a given node so we can recursively pass it back upwards


class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        
        def dfs(node) -> int:
            if not node: 
                return 0
            
            leftHeight = dfs(node.left)
            rightHeight = dfs(node.right)

            height = max(leftHeight, rightHeight)

            if abs(leftHeight - rightHeight) > 1 or leftHeight == -1 or rightHeight == -1: 
                return -1

            #return the given height + 1 
            return height + 1 

        return dfs(root) != -1








