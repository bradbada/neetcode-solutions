# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # # hashmap to find root's position from inorder when creating a tree
        # # time: O(n)
        # # space: O(n)
        # if not preorder or not inorder:
        #     return None

        # inMap = {}
        # for i, e in enumerate(inorder):
        #     inMap[e] = i
        # preIdx = 0

        # def dfs(l: int, r: int) -> Optional[TreeNode]:
        #     nonlocal preIdx
            
        #     if l > r:
        #         return None
        #     root = TreeNode(preorder[preIdx])
        #     preIdx += 1
        #     mid = inMap[root.val]

        #     root.left = dfs(l, mid-1)
        #     root.right = dfs(mid+1, r)
        #     return root

        # return dfs(0, len(preorder) - 1)

        # time: O(n)
        # space: O(n) recursion stack
        # using limit instead of hash map from inorder position
        preIdx = 0 # index of root from preorder
        inIdx = 0 # index of start of subtree, if reach limit, subtree built successfully
        def dfs(limit: int) -> Optional[TreeNode]:
            nonlocal preIdx, inIdx
            if preIdx >= len(preorder):
                return None
            if inorder[inIdx] == limit:
                inIdx += 1
                return None
            # now we can built tree
            root = TreeNode(preorder[preIdx])
            preIdx += 1
            root.left = dfs(root.val)
            root.right = dfs(limit) # leftsub root rightsub limit, for left root.val is a litmit and right inf is a 
            return root

        return dfs(float('inf'))
                

        