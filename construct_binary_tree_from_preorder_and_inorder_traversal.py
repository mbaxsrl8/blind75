# Tags: tree, recursion, divide-and-conquer
"""Construct Binary Tree from Preorder and Inorder Traversal."""

from typing import List, Optional

from tree_node import TreeNode


class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        positions: dict[int, int] = {
            value: index for index, value in enumerate(inorder)
        }
        
        def buildTreeWithBoundary(preBoundary: list[int], inBoundary: list[int]) -> Optional[TreeNode]:
            treeSize = preBoundary[1] - preBoundary[0]
            if treeSize == 0:
                return None
            root = TreeNode(preorder[preBoundary[0]])
            inIndex = positions[preorder[preBoundary[0]]]
            leftTreeSize = inIndex - inBoundary[0]
            rightTreeSize = treeSize - 1- leftTreeSize
            root.left = buildTreeWithBoundary([preBoundary[0] + 1, preBoundary[0] + 1 + leftTreeSize],
                                              [inBoundary[0], inBoundary[0] + leftTreeSize])
            root.right = buildTreeWithBoundary([preBoundary[0] + leftTreeSize + 1, preBoundary[0] + leftTreeSize + 1 + rightTreeSize],
                                               [inIndex + 1, inIndex + 1 + rightTreeSize])
            
            return root

        return buildTreeWithBoundary([0, len(preorder)], [0, len(preorder)])


if "__main__" == __name__:
    sol = Solution()
    print(sol.buildTree(preorder=[1, 2, 3, 4], inorder=[2, 1, 3, 4]))
