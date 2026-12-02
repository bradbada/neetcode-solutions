# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inMap = {}
        for i, e in enumerate(inorder):
            if e not in inMap:
                inMap[e] = i
    
        if not preorder or not inorder:
            return None

        preIdx = 0

        def dfs(l: int, r: int) -> Optional[TreeNode]:
            nonlocal preIdx
            
            if l > r:
                return None
            root = TreeNode(preorder[preIdx])
            preIdx += 1
            mid = inMap[root.val]

            root.left = dfs(l, mid-1)
            root.right = dfs(mid+1, r)
            return root

        return dfs(0, len(preorder) - 1)

        