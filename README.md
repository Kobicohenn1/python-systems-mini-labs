# Python Systems Mini Labs

A collection of mini-labs I worked on during my studies, exploring different Python programming concepts. Each exercise tackles a different challenge - from basic OOP to implementing a calculator REPL.

## What's Inside

Six exercises covering various programming topics:

- **Exercise 1**: Object-Oriented Programming with basic classes
- **Exercise 2**: Metaclass system using dictionaries and functions
- **Exercise 3**: Unit conversion system with multiple dispatch
- **Exercise 4**: Factory pattern and medical record validation
- **Exercise 5**: Binary trees and BST validation algorithms
- **Exercise 6**: Calculator REPL with parsing and evaluation

## Project Structure

```
python-systems-mini-labs/
├── src/
│   ├── __init__.py
│   ├── ex1_oop.py              # OOP classes (Time, Event, MedicalRecord)
│   ├── ex2_meta.py             # Metaclass system with make_class
│   ├── ex3_units.py            # Unit conversion (Feet, Inches, Centimeters)
│   ├── ex4_factory_medrec.py   # Factory pattern and medical records
│   ├── ex5_trees.py            # Binary trees and BST validation
│   └── ex6_calc_repl.py        # Calculator REPL
├── tests/
│   ├── __init__.py
│   ├── test_oop.py             # Tests for OOP classes
│   ├── test_units.py           # Tests for unit conversion
│   ├── test_calc.py            # Tests for calculator
│   └── test_trees.py           # Tests for tree algorithms
├── pyproject.toml              # Project configuration
└── README.md                   # This file
```

## Exercises

### Exercise 1: Object-Oriented Programming (`ex1_oop.py`)

Basic OOP implementation with three classes:

- **Time**: Represents time with hour and minute
- **Event**: Represents an event with time and description
- **MedicalRecord**: Manages patient data and events

**Key Features:**
- Proper `__init__`, `__repr__`, and `__str__` methods
- Instance-based data storage
- Event management system

**Usage:**
```python
from src.ex1_oop import Time, Event, MedicalRecord

# Create time and event
time = Time(14, 30)
event = Event(time, "doctor visit")

# Create medical record
mr = MedicalRecord("John Doe", 12345)
mr.add("14:30", "doctor visit")
mr.view()
```

### Exercise 2: Metaclass System (`ex2_meta.py`)

Custom class creation system using dictionaries and functions instead of traditional Python classes.

**Key Features:**
- `make_class()` function for creating class-like objects
- Dictionary-based attribute storage
- Method binding and inheritance simulation
- Factory functions for Time, Event, and MedicalRecord classes

**Usage:**
```python
from src.ex2_meta import TimeClass, EventClass, MedicalRecordClass

# Create instances using the metaclass system
time = TimeClass['new'](14, 30)
event = EventClass['new'](time, "doctor visit")
mr = MedicalRecordClass['new']("John Doe", 12345)
```

### Exercise 3: Unit Conversion System (`ex3_units.py`)

Comprehensive unit conversion system with multiple dispatch and coercion.

**Key Features:**
- Three unit classes: `Feets`, `Inches`, `Centimeters`
- Multiple dispatch system for operations
- Automatic type coercion
- Immutable operations (return new instances)

**Usage:**
```python
from src.ex3_units import Feets, Inches, Centimeters, apply, coerce_apply

# Create units
f = Feets(5.0)
i = Inches(12.0)
c = Centimeters(30.48)

# Operations with multiple dispatch
result1 = apply('add', f, i)  # Feet + Inches
result2 = coerce_apply('add', c, i)  # Automatic coercion
```

### Exercise 4: Factory Pattern and Medical Records (`ex4_factory_medrec.py`)

Advanced class creation with inheritance and medical record validation system.

**Key Features:**
- Enhanced `make_class2()` with info methods
- Inheritance simulation
- Account and SavingAccount classes
- Medical record validation with error handling

**Usage:**
```python
from src.ex4_factory_medrec import Account, SaveAccount, make_medical_record

# Create account
account = Account['new']("John Doe", 12345)

# Create medical record with validation
mr = make_medical_record("Jane Smith", 67890)
mr['addData']('14:30', 'registration')
```

### Exercise 5: Binary Trees and BST Validation (`ex5_trees.py`)

Tree data structure implementation with BST validation algorithms.

**Key Features:**
- `Tree` class for binary tree nodes
- `build_tree()` for creating trees from nested structures
- `max_tree()` and `min_tree()` for finding extremal values
- `is_BST_tree()` for BST validation

**Usage:**
```python
from src.ex5_trees import Tree, build_tree, is_BST_tree

# Build tree from nested structure
tree_data = (12, (6, (2,), (8,)), (15, (14,), (18,)))
tree = build_tree(tree_data)

# Validate BST
is_bst = is_BST_tree(tree)
print(f"Is BST: {is_bst}")
```

### Exercise 6: Calculator REPL (`ex6_calc_repl.py`)

Complete calculator implementation with REPL, parsing, and evaluation.

**Key Features:**
- Tokenization and parsing system
- Expression evaluation with custom operators
- REPL interface
- Support for nested expressions
- Custom operators: `sqrt`, `round`, `weight`

**Usage:**
```python
from src.ex6_calc_repl import run

# Start calculator REPL
run()

# Or use programmatically
from src.ex6_calc_repl import calc_parse, calc_eval
expr = calc_parse("add(2, mul(4, 6))")
result = calc_eval(expr)  # Returns 26
```

## Getting Started

1. **Clone and setup:**
   ```bash
   git clone <your-repo-url>
   cd python-systems-mini-labs
   pip install -r requirements-dev.txt  # for development tools
   ```

2. **Run tests:**
   ```bash
   pytest
   ```

## Running the Exercises

### Exercise 1 - OOP Classes
```bash
python -c "from src.ex1_oop import *; mr = MedicalRecord('Test', 1); mr.add('10:30', 'checkup'); mr.view()"
```

### Exercise 2 - Metaclass System
```bash
python -c "from src.ex2_meta import *; t = TimeClass['new'](10, 30); print(t['get']('__str__')())"
```

### Exercise 3 - Unit Conversion
```bash
python -c "from src.ex3_units import *; print(apply('add', Feets(5), Inches(12)))"
```

### Exercise 4 - Factory Pattern
```bash
python -c "from src.ex4_factory_medrec import *; acc = Account['new']('John', 123); print(acc['get']('interest'))"
```

### Exercise 5 - Trees
```bash
python -c "from src.ex5_trees import *; tree = build_tree((10, (5,), (15,))); print(is_BST_tree(tree))"
```

### Exercise 6 - Calculator REPL
```bash
python -m src.ex6_calc_repl
```

## Testing

The project includes comprehensive tests for each exercise:

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_oop.py

# Run with coverage
pytest --cov=src

# Run with verbose output
pytest -v
```

## Code Quality

The project uses several tools for code quality:

- **Ruff**: Fast Python linter
- **Black**: Code formatter
- **MyPy**: Static type checker
- **Pytest**: Testing framework

## What I Learned

Working through these exercises helped me understand:

- How Python's OOP system works under the hood
- Building custom class systems using dictionaries
- Type systems and multiple dispatch patterns
- Tree algorithms and data structure validation
- Parsing and evaluation of expressions
- Building interactive programming tools

## Notes

These were homework assignments from my studies, so they represent my learning journey through different Python concepts. Some parts might be over-engineered (like the metaclass system) but that was part of the learning process!
