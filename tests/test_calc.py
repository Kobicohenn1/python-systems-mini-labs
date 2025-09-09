"""
Tests for Exercise 6: Calculator REPL
"""

import pytest
from src.ex6_calc_repl import Exp, calc_eval, calc_apply, calc_parse, tokenize


class TestExp:
    """Test Exp class functionality."""
    
    def test_exp_creation(self):
        """Test Exp object creation."""
        exp = Exp('add', [1, 2])
        assert exp.operator == 'add'
        assert exp.operands == [1, 2]
    
    def test_exp_str(self):
        """Test Exp string representation."""
        exp = Exp('add', [1, 2])
        assert str(exp) == "add(1, 2)"


class TestCalcEval:
    """Test calculator evaluation."""
    
    def test_eval_number(self):
        """Test evaluation of numbers."""
        assert calc_eval(42) == 42
        assert calc_eval(3.14) == 3.14
    
    def test_eval_simple_expression(self):
        """Test evaluation of simple expressions."""
        exp = Exp('add', [2, 3])
        assert calc_eval(exp) == 5
    
    def test_eval_nested_expression(self):
        """Test evaluation of nested expressions."""
        inner = Exp('mul', [4, 6])
        outer = Exp('add', [2, inner])
        assert calc_eval(outer) == 26


class TestCalcApply:
    """Test calculator operations."""
    
    def test_add_operation(self):
        """Test addition operation."""
        assert calc_apply('add', [1, 2, 3]) == 6
        assert calc_apply('+', [10, 20]) == 30
    
    def test_sub_operation(self):
        """Test subtraction operation."""
        assert calc_apply('sub', [10, 1, 2, 3]) == 4
        assert calc_apply('-', [10, 3]) == 7
        assert calc_apply('-', [5]) == -5
    
    def test_mul_operation(self):
        """Test multiplication operation."""
        assert calc_apply('mul', [2, 3, 4]) == 24
        assert calc_apply('*', [5, 6]) == 30
        assert calc_apply('mul', []) == 1
    
    def test_div_operation(self):
        """Test division operation."""
        assert calc_apply('div', [40, 5]) == 8.0
        assert calc_apply('/', [15, 3]) == 5.0
    
    def test_sqrt_operation(self):
        """Test square root operation."""
        assert calc_apply('sqrt', [16]) == 4.0
        assert calc_apply('V', [9]) == 3.0
        assert calc_apply('sqrt', [0]) == 0.0  # Fixed: allow 0
    
    def test_round_operation(self):
        """Test round operation."""
        assert calc_apply('round', [3.14159, 2]) == 3.14
        assert calc_apply('~', [2.71828, 3]) == 2.718
    
    def test_weight_operation(self):
        """Test weight operation."""
        assert calc_apply('weight', [123]) == 876
        assert calc_apply('&', [456]) == 543


class TestTokenize:
    """Test tokenization."""
    
    def test_simple_tokenize(self):
        """Test simple tokenization."""
        tokens = tokenize('add(2, 3)')
        expected = ['add', '(', '2', ',', '3', ')']
        assert tokens == expected
    
    def test_nested_tokenize(self):
        """Test nested expression tokenization."""
        tokens = tokenize('add(2, mul(4, 6))')
        expected = ['add', '(', '2', ',', 'mul', '(', '4', ',', '6', ')', ')']
        assert tokens == expected


class TestCalcParse:
    """Test parsing."""
    
    def test_parse_number(self):
        """Test parsing numbers."""
        assert calc_parse('42') == 42
        assert calc_parse('3.14') == 3.14
    
    def test_parse_simple_expression(self):
        """Test parsing simple expressions."""
        result = calc_parse('add(2, 3)')
        assert isinstance(result, Exp)
        assert result.operator == 'add'
        assert result.operands == [2, 3]
    
    def test_parse_nested_expression(self):
        """Test parsing nested expressions."""
        result = calc_parse('add(2, mul(4, 6))')
        assert isinstance(result, Exp)
        assert result.operator == 'add'
        assert len(result.operands) == 2
        assert result.operands[0] == 2
        assert isinstance(result.operands[1], Exp)
        assert result.operands[1].operator == 'mul'

