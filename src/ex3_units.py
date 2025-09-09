"""
Exercise 3: Unit Conversion System
Classes for different units (Feet, Inches, Centimeters) with conversion and operations.
"""

from typing import Dict, Tuple, Any, Union
from functools import reduce
from operator import mul


class Feets:
    """Feet unit class."""
    
    def __init__(self, feet: float) -> None:
        """Initialize with feet value."""
        self.feet = feet
    
    def __add__(self, other: 'Feets') -> 'Feets':
        """Add two Feet objects - return new instance."""
        return Feets(self.feet + other.feet)
    
    def __sub__(self, other: 'Feets') -> 'Feets':
        """Subtract two Feet objects - return new instance."""
        return Feets(self.feet - other.feet)
    
    def __repr__(self) -> str:
        """String representation."""
        return f"Feets({self.feet})"


class Inches:
    """Inches unit class."""
    
    def __init__(self, inch: float) -> None:
        """Initialize with inch value."""
        self.inch = inch
    
    def __add__(self, other: 'Inches') -> 'Inches':
        """Add two Inches objects - return new instance."""
        return Inches(self.inch + other.inch)
    
    def __sub__(self, other: 'Inches') -> 'Inches':
        """Subtract two Inches objects - return new instance."""
        return Inches(self.inch - other.inch)
    
    def __repr__(self) -> str:
        """String representation."""
        return f"Inches({self.inch})"


class Centimeters:
    """Centimeters unit class."""
    
    def __init__(self, cm: float) -> None:
        """Initialize with cm value."""
        self.cm = cm
    
    def __add__(self, other: 'Centimeters') -> 'Centimeters':
        """Add two Centimeters objects - return new instance."""
        return Centimeters(self.cm + other.cm)
    
    def __sub__(self, other: 'Centimeters') -> 'Centimeters':
        """Subtract two Centimeters objects - return new instance."""
        return Centimeters(self.cm - other.cm)
    
    def __repr__(self) -> str:
        """String representation."""
        return f"Centimeters({self.cm})"


def type_tag(val: Union[Feets, Inches, Centimeters]) -> str:
    """Return type tag for the object."""
    return type_tag.tags[type(val)]


type_tag.tags = {Feets: 'feet', Centimeters: 'cm', Inches: 'inch'}


def apply(operator: str, val1: Union[Feets, Inches, Centimeters], 
          val2: Union[Feets, Inches, Centimeters]) -> Union[Feets, Inches, Centimeters]:
    """
    Apply operator to two values using multiple dispatch.
    
    Args:
        operator: The operation to perform ('add' or 'sub')
        val1: First value
        val2: Second value
        
    Returns:
        Result of the operation
    """
    key = (operator, (type_tag(val1), type_tag(val2)))
    return apply.implementations[key](val1, val2)


# Addition functions
def add_cm_cm(cm1: Centimeters, cm2: Centimeters) -> Centimeters:
    """Add two Centimeters."""
    return Centimeters(cm1.cm + cm2.cm)


def add_inch_inch(inch1: Inches, inch2: Inches) -> Inches:
    """Add two Inches."""
    return Inches(inch1.inch + inch2.inch)


def add_inch_cm(inch: Inches, cm: Centimeters) -> Inches:
    """Add Inches and Centimeters."""
    return Inches(cm.cm/2.54 + inch.inch)


def add_cm_inch(cm: Centimeters, inch: Inches) -> Centimeters:
    """Add Centimeters and Inches."""
    return Centimeters(cm.cm + inch.inch*2.54)


def add_feet_inch(feet: Feets, inch: Inches) -> Feets:
    """Add Feet and Inches."""
    return Feets(feet.feet + inch.inch/12)


def add_inch_feet(inch: Inches, feet: Feets) -> Inches:
    """Add Inches and Feet."""
    return Inches(inch.inch + feet.feet*12)


def add_feet_cm(feet: Feets, cm: Centimeters) -> Feets:
    """Add Feet and Centimeters."""
    return Feets(feet.feet + cm.cm/30.48)


def add_cm_feet(cm: Centimeters, feet: Feets) -> Centimeters:
    """Add Centimeters and Feet."""
    return Centimeters(cm.cm + feet.feet*30.48)


# Subtraction functions
def sub_cm_cm(cm1: Centimeters, cm2: Centimeters) -> Centimeters:
    """Subtract two Centimeters."""
    return Centimeters(cm1.cm - cm2.cm)


def sub_inch_inch(inch1: Inches, inch2: Inches) -> Inches:
    """Subtract two Inches."""
    return Inches(inch1.inch - inch2.inch)


def sub_inch_cm(inch: Inches, cm: Centimeters) -> Inches:
    """Subtract Centimeters from Inches."""
    return Inches(inch.inch - cm.cm/2.54)


def sub_cm_inch(cm: Centimeters, inch: Inches) -> Centimeters:
    """Subtract Inches from Centimeters."""
    return Centimeters(cm.cm - inch.inch*2.54)


def sub_feet_inch(feet: Feets, inch: Inches) -> Feets:
    """Subtract Inches from Feet."""
    return Feets(feet.feet - inch.inch/12)


def sub_inch_feet(inch: Inches, feet: Feets) -> Inches:
    """Subtract Feet from Inches."""
    return Inches(inch.inch - feet.feet*12)


def sub_feet_cm(feet: Feets, cm: Centimeters) -> Feets:
    """Subtract Centimeters from Feet."""
    return Feets(feet.feet - cm.cm/30.48)


def sub_cm_feet(cm: Centimeters, feet: Feets) -> Centimeters:
    """Subtract Feet from Centimeters."""
    return Centimeters(cm.cm - feet.feet*30.48)


# Register implementations
apply.implementations: Dict[Tuple[str, Tuple[str, str]], Callable] = {}

# Addition implementations
apply.implementations[('add', ('cm', 'cm'))] = add_cm_cm
apply.implementations[('add', ('inch', 'inch'))] = add_inch_inch
apply.implementations[('add', ('feet', 'inch'))] = add_feet_inch
apply.implementations[('add', ('inch', 'feet'))] = add_inch_feet
apply.implementations[('add', ('feet', 'cm'))] = add_feet_cm
apply.implementations[('add', ('cm', 'feet'))] = add_cm_feet
apply.implementations[('add', ('inch', 'cm'))] = add_inch_cm
apply.implementations[('add', ('cm', 'inch'))] = add_cm_inch

# Subtraction implementations
apply.implementations[('sub', ('cm', 'cm'))] = sub_cm_cm
apply.implementations[('sub', ('inch', 'inch'))] = sub_inch_inch
apply.implementations[('sub', ('feet', 'inch'))] = sub_feet_inch
apply.implementations[('sub', ('inch', 'feet'))] = sub_inch_feet
apply.implementations[('sub', ('feet', 'cm'))] = sub_feet_cm
apply.implementations[('sub', ('cm', 'feet'))] = sub_cm_feet
apply.implementations[('sub', ('inch', 'cm'))] = sub_inch_cm
apply.implementations[('sub', ('cm', 'inch'))] = sub_cm_inch


# Coercion system
def feet_to_cm(val: Feets) -> Centimeters:
    """Convert Feet to Centimeters."""
    return Centimeters(val.feet * 30.48)


def feet_to_inch(val: Feets) -> Inches:
    """Convert Feet to Inches."""
    return Inches(val.feet * 12)


def inch_to_cm(val: Inches) -> Centimeters:
    """Convert Inches to Centimeters."""
    return Centimeters(val.inch * 2.54)


coercions: Dict[Tuple[str, str], Callable] = {}
coercions[('feet', 'cm')] = feet_to_cm
coercions[('feet', 'inch')] = feet_to_inch
coercions[('inch', 'cm')] = inch_to_cm


def coerce_apply(oper: str, val1: Union[Feets, Inches, Centimeters], 
                 val2: Union[Feets, Inches, Centimeters]) -> Union[Feets, Inches, Centimeters]:
    """
    Apply operator with coercion if needed.
    
    Args:
        oper: The operation to perform
        val1: First value
        val2: Second value
        
    Returns:
        Result of the operation
    """
    t_val1, t_val2 = type_tag(val1), type_tag(val2)
    
    if t_val1 != t_val2:
        if (t_val1, t_val2) in coercions:
            t_val1, val1 = t_val2, coercions[(t_val1, t_val2)](val1)
        elif (t_val2, t_val1) in coercions:
            t_val2, val2 = t_val1, coercions[(t_val2, t_val1)](val2)
        else:
            raise ValueError('No coercion possible was found!')
    
    assert t_val1 == t_val2
    key = (oper, t_val1)
    return coerce_apply.implementations[key](val1, val2)


def add_cm(val1: Centimeters, val2: Centimeters) -> Centimeters:
    """Add two Centimeters."""
    return Centimeters(val1.cm + val2.cm)


def add_inch(val1: Inches, val2: Inches) -> Inches:
    """Add two Inches."""
    return Inches(val1.inch + val2.inch)


def add_feet(val1: Feets, val2: Feets) -> Feets:
    """Add two Feet."""
    return Feets(val1.feet + val2.feet)


def sub_cm(val1: Centimeters, val2: Centimeters) -> Centimeters:
    """Subtract two Centimeters."""
    return Centimeters(val1.cm - val2.cm)


def sub_inch(val1: Inches, val2: Inches) -> Inches:
    """Subtract two Inches."""
    return Inches(val1.inch - val2.inch)


def sub_feet(val1: Feets, val2: Feets) -> Feets:
    """Subtract two Feet."""
    return Feets(val1.feet - val2.feet)


coerce_apply.implementations: Dict[Tuple[str, str], Callable] = {}
coerce_apply.implementations[('add', 'feet')] = add_feet
coerce_apply.implementations[('add', 'cm')] = add_cm
coerce_apply.implementations[('add', 'inch')] = add_inch
coerce_apply.implementations[('sub', 'feet')] = sub_feet
coerce_apply.implementations[('sub', 'cm')] = sub_cm
coerce_apply.implementations[('sub', 'inch')] = sub_inch

