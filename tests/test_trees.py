"""
Tests for Exercise 5: Binary Trees and BST Validation
"""

import pytest
from src.ex5_trees import Tree, build_tree, max_tree, min_tree, is_BST_tree


class TestTree:
    """Test Tree class functionality."""
    
    def test_tree_creation(self):
        """Test Tree object creation."""
        tree = Tree(5)
        assert tree.entry == 5
        assert tree.left is None
        assert tree.right is None
    
    def test_tree_with_children(self):
        """Test Tree with children."""
        left = Tree(3)
        right = Tree(7)
        tree = Tree(5, left, right)
        assert tree.entry == 5
        assert tree.left == left
        assert tree.right == right
    
    def test_tree_repr(self):
        """Test Tree string representation."""
        tree = Tree(5)
        assert repr(tree) == "Tree(5)"
        
        tree_with_children = Tree(5, Tree(3), Tree(7))
        expected = "Tree(5,Tree(3),Tree(7))"
        assert repr(tree_with_children) == expected


class TestBuildTree:
    """Test tree building from nested structure."""
    
    def test_build_single_node(self):
        """Test building single node tree."""
        tree = build_tree((5,))
        assert tree.entry == 5
        assert tree.left is None
        assert tree.right is None
    
    def test_build_simple_tree(self):
        """Test building simple tree."""
        tree = build_tree((5, (3,), (7,)))
        assert tree.entry == 5
        assert tree.left.entry == 3
        assert tree.right.entry == 7
    
    def test_build_complex_tree(self):
        """Test building complex tree."""
        tree = build_tree((12, (6, (2,), (8,)), (15, (14,), (18,))))
        assert tree.entry == 12
        assert tree.left.entry == 6
        assert tree.right.entry == 15
        assert tree.left.left.entry == 2
        assert tree.left.right.entry == 8
        assert tree.right.left.entry == 14
        assert tree.right.right.entry == 18


class TestMaxTree:
    """Test maximum value finding."""
    
    def test_max_single_node(self):
        """Test max in single node."""
        tree = Tree(5)
        assert max_tree(tree) == 5
    
    def test_max_complex_tree(self):
        """Test max in complex tree."""
        tree = build_tree((12, (6, (2,), (8,)), (15, (14,), (18,))))
        assert max_tree(tree) == 18
    
    def test_max_empty_tree(self):
        """Test max in empty tree."""
        assert max_tree(None) == float("-inf")


class TestMinTree:
    """Test minimum value finding in BST."""
    
    def test_min_single_node(self):
        """Test min in single node."""
        tree = Tree(5)
        assert min_tree(tree) == 5
    
    def test_min_bst(self):
        """Test min in BST (leftmost node)."""
        tree = build_tree((12, (6, (2,), (8,)), (15, (14,), (18,))))
        assert min_tree(tree) == 2
    
    def test_min_empty_tree(self):
        """Test min in empty tree."""
        assert min_tree(None) is None


class TestIsBST:
    """Test BST validation."""
    
    def test_is_bst_single_node(self):
        """Test BST validation for single node."""
        tree = Tree(5)
        assert is_BST_tree(tree) is True
    
    def test_is_bst_valid_tree(self):
        """Test BST validation for valid BST."""
        tree = build_tree((12, (6, (2,), (8,)), (15, (14,), (18,))))
        assert is_BST_tree(tree) is True
    
    def test_is_bst_invalid_tree(self):
        """Test BST validation for invalid BST."""
        tree = build_tree((12, (6, (2,), (8,)), (15, (7,), (20,))))
        assert is_BST_tree(tree) is False
    
    def test_is_bst_empty_tree(self):
        """Test BST validation for empty tree."""
        assert is_BST_tree(None) is True
    
    def test_is_bst_left_violation(self):
        """Test BST validation with left subtree violation."""
        tree = build_tree((10, (15,), (20,)))  # Left child > root
        assert is_BST_tree(tree) is False
    
    def test_is_bst_right_violation(self):
        """Test BST validation with right subtree violation."""
        tree = build_tree((10, (5,), (8,)))  # Right child < root
        assert is_BST_tree(tree) is False

