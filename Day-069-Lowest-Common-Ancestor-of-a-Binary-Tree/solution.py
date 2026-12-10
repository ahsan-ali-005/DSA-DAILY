# Definition for a binary tree node.
class TreeNode:
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def find_lca(node):
            if not node or node is p or node is q:
                return node
            
            left = find_lca(node.left)
            right = find_lca(node.right)

            if left and right:
                return node
            
            if left : return left
            if right : return right

            return None

        return find_lca(root)