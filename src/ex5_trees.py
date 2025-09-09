"""
Exercise 5: Binary Trees and BST Validation
Tree data structure with BST validation algorithms.
"""

from typing import Optional, Union, List, Any


class Tree:
    """Binary tree node class."""
    
    def __init__(self, entry: Any, left: Optional['Tree'] = None, right: Optional['Tree'] = None) -> None:
        """Initialize tree node with entry and optional left/right children."""
        self.entry = entry
        self.left = left
        self.right = right
    
    def __repr__(self) -> str:
        """String representation of tree."""
        if not self.left and not self.right:
            return "Tree({0})".format(repr(self.entry))
        return "Tree({0},{1},{2})".format(repr(self.entry), repr(self.left), repr(self.right))


def build_tree(tree: Union[List, tuple]) -> Optional[Tree]:
    """
    Recursively build tree from nested structure.
    
    Args:
        tree: Nested list/tuple structure (entry, left, right)
        
    Returns:
        Tree object or None
    """
    if len(tree) == 1:
        return Tree(tree[0])
    return Tree(tree[0], build_tree(tree[1]), build_tree(tree[2]))


def max_tree(tree: Optional[Tree]) -> float:
    """
    Find maximum value in tree.
    
    Args:
        tree: Tree to search
        
    Returns:
        Maximum value or -inf if tree is None
    """
    if tree is None:
        return float("-inf")
    else:
        leftMax = max_tree(tree.left)
        rightMax = max_tree(tree.right)
        return max(int(tree.entry), float(leftMax), float(rightMax))


def min_tree(root: Optional[Tree]) -> Any:
    """
    Find minimum value in BST (leftmost node).
    
    Args:
        root: Tree root
        
    Returns:
        Minimum value
    """
    if root is None:
        return None
    if root.left:
        return min_tree(root.left)
    else:
        return root.entry


def is_BST_tree(root: Optional[Tree]) -> bool:
    """
    Check if tree is a valid Binary Search Tree.
    
    Args:
        root: Tree root
        
    Returns:
        True if valid BST, False otherwise
    """
    if root is None:
        return True
    
    # Check left subtree
    if root.left:
        if root.entry <= max_tree(root.left):
            return False
    
    # Check right subtree  
    if root.right:
        if root.entry >= min_tree(root.right):
            return False
    
    # Recursively check both subtrees - Fixed: use 'and' operation
    return is_BST_tree(root.left) and is_BST_tree(root.right)

