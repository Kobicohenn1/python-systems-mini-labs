"""
Tests for Exercise 3: Unit Conversion System
"""

import pytest
from src.ex3_units import Feets, Inches, Centimeters, apply, coerce_apply, type_tag


class TestUnitClasses:
    """Test unit class functionality."""
    
    def test_feet_creation(self):
        """Test Feet object creation."""
        f = Feets(5.5)
        assert f.feet == 5.5
    
    def test_inches_creation(self):
        """Test Inches object creation."""
        i = Inches(12.0)
        assert i.inch == 12.0
    
    def test_centimeters_creation(self):
        """Test Centimeters object creation."""
        c = Centimeters(100.0)
        assert c.cm == 100.0
    
    def test_feet_addition(self):
        """Test Feet addition returns new instance."""
        f1 = Feets(3.0)
        f2 = Feets(2.0)
        result = f1 + f2
        assert isinstance(result, Feets)
        assert result.feet == 5.0
        assert f1.feet == 3.0  # Original unchanged
    
    def test_inches_subtraction(self):
        """Test Inches subtraction returns new instance."""
        i1 = Inches(10.0)
        i2 = Inches(3.0)
        result = i1 - i2
        assert isinstance(result, Inches)
        assert result.inch == 7.0
        assert i1.inch == 10.0  # Original unchanged


class TestTypeTag:
    """Test type tagging system."""
    
    def test_type_tag_feet(self):
        """Test type tag for Feet."""
        f = Feets(1.0)
        assert type_tag(f) == 'feet'
    
    def test_type_tag_inches(self):
        """Test type tag for Inches."""
        i = Inches(1.0)
        assert type_tag(i) == 'inch'
    
    def test_type_tag_centimeters(self):
        """Test type tag for Centimeters."""
        c = Centimeters(1.0)
        assert type_tag(c) == 'cm'


class TestApply:
    """Test multiple dispatch system."""
    
    def test_apply_cm_cm_addition(self):
        """Test addition of two Centimeters."""
        c1 = Centimeters(10.0)
        c2 = Centimeters(5.0)
        result = apply('add', c1, c2)
        assert isinstance(result, Centimeters)
        assert result.cm == 15.0
    
    def test_apply_inch_inch_addition(self):
        """Test addition of two Inches."""
        i1 = Inches(6.0)
        i2 = Inches(4.0)
        result = apply('add', i1, i2)
        assert isinstance(result, Inches)
        assert result.inch == 10.0
    
    def test_apply_cm_inch_addition(self):
        """Test addition of Centimeters and Inches."""
        c = Centimeters(2.54)  # 1 inch
        i = Inches(1.0)
        result = apply('add', c, i)
        assert isinstance(result, Centimeters)
        assert abs(result.cm - 5.08) < 0.01  # 2 inches in cm


class TestCoerceApply:
    """Test coercion system."""
    
    def test_coerce_apply_same_types(self):
        """Test coercion with same types."""
        c1 = Centimeters(10.0)
        c2 = Centimeters(5.0)
        result = coerce_apply('add', c1, c2)
        assert isinstance(result, Centimeters)
        assert result.cm == 15.0
    
    def test_coerce_apply_different_types(self):
        """Test coercion with different types."""
        f = Feets(1.0)  # 12 inches
        i = Inches(6.0)
        result = coerce_apply('add', f, i)
        assert isinstance(result, Inches)
        assert result.inch == 18.0  # 12 + 6 inches

