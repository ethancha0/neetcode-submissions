# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not root: 
            return False  
        
        if root.val == subRoot.val: 
            if self.dfs(root, subRoot):
                return True
        
        left = self.isSubtree(root.left, subRoot)
        right = self.isSubtree(root.right, subRoot)

        return left or right
        


    


    def dfs(self, node1, node2) -> bool: 
        if not node1 and not node2: 
            return True
        if not node1 or not node2:
            return False
        
        if node1.val != node2.val: 
            return False
        
        return self.dfs(node1.left, node2.left) and self.dfs(node1.right, node2.right)