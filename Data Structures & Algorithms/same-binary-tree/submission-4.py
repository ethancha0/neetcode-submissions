# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        # head must be same 
        # all other nodes also must be the same 

        def dfs(head1, head2) -> bool:
            #check that if one is None, the other also must be none
            #2 cases: 1 is none, both are none 
            if not head1 and not head2:
                return True
            if not head1 or not head2: 
                return False

            if head1.val != head2.val:
                return False
            
            
            left = dfs(head1.left, head2.left)
            right = dfs(head1.right, head2.right)

            return left and right

        return dfs(p, q)