"""
Exercise 6: Calculator REPL
A read-eval-print loop calculator with parsing, evaluation, and custom operators.
"""

from functools import reduce
from operator import mul
from typing import List, Union, Any


class Exp:
    """A call expression in Calculator."""
    
    def __init__(self, operator: str, operands: List[Union[int, float, 'Exp']]) -> None:
        """Initialize expression with operator and operands."""
        self.operator = operator
        self.operands = operands
    
    def __repr__(self) -> str:
        """String representation for debugging."""
        return 'Exp({0}, {1})'.format(repr(self.operator), repr(self.operands))
    
    def __str__(self) -> str:
        """String representation for display."""
        operand_strs = ', '.join(map(str, self.operands))
        return '{0}({1})'.format(self.operator, operand_strs)


def calc_eval(exp: Union[int, float, Exp]) -> Union[int, float]:
    """
    Evaluate a Calculator expression.
    
    Args:
        exp: Expression to evaluate
        
    Returns:
        Result of evaluation
    """
    if type(exp) in (int, float):
        return exp
    if type(exp) == Exp:
        arguments = list(map(calc_eval, exp.operands))
        return calc_apply(exp.operator, arguments)


def calc_apply(operator: str, args: List[Union[int, float]]) -> Union[int, float]:
    """
    Apply the named operator to a list of args.
    
    Args:
        operator: Operator name
        args: List of arguments
        
    Returns:
        Result of operation
    """
    if operator in ('weight', '&'):
        if len(args) != 1:
            raise TypeError(operator + ' requires exactly 1 arguments')
        if type(args[0]) != int:
            raise TypeError('TypeError:' + str(args[0]) + ' is not <class int>')
        return int("".join(map(str, (map(lambda n: 10-n, list(filter(None, list(map(int, (str(args[0])))))))))))
    
    if operator in ('round', '~'):
        if len(args) != 2:
            raise TypeError(operator + ' requires exactly 2 arguments')
        if type(args[1]) != int:
            raise TypeError(operator + ' A second parameter must be integer')
        if args[1] < 0:
            raise TypeError(operator + ' requires a number greater or equal to 0')
        return round(args[0], args[1])
    
    if operator in ('sqrt', 'V'):
        if len(args) != 1:
            raise TypeError(operator + ' requires exactly 1 arguments')
        if args[0] < 0:  # Fixed: allow 0 for sqrt
            raise TypeError(operator + ' requires a number greater than or equal to 0')
        return args[0]**0.5
    
    if operator in ('add', '+'):
        return sum(args)
    
    if operator in ('sub', '-'):
        if len(args) == 0:
            raise TypeError(operator + 'requires at least 1 argument')
        if len(args) == 1:
            return -args[0]
        return sum(args[:1] + [-arg for arg in args[1:]])
    
    if operator in ('mul', '*'):
        return reduce(mul, args, 1)
    
    if operator in ('div', '/'):
        if len(args) != 2:
            raise TypeError(operator + ' requires exactly 2 arguments')
        numer, denom = args
        return numer / denom


def calc_parse(line: str) -> Union[int, float, Exp]:
    """
    Parse a line of calculator input and return an expression tree.
    
    Args:
        line: Input line to parse
        
    Returns:
        Expression tree
    """
    tokens = tokenize(line)
    expression_tree = analyze(tokens)
    if len(tokens) > 0:
        raise SyntaxError('Extra token(s): ' + ' '.join(tokens))
    return expression_tree


def tokenize(line: str) -> List[str]:
    """
    Convert a string into a list of tokens.
    
    Args:
        line: Input string
        
    Returns:
        List of tokens
    """
    spaced = line.replace('(', ' ( ').replace(')', ' ) ').replace(',', ' , ')
    return spaced.strip().split()


known_operators = ['add', 'sub', 'mul', 'div', '+', '-', '*', '/', 'sqrt', 'V', 'round', '~', 'weight', '&']


def analyze(tokens: List[str]) -> Union[int, float, Exp]:
    """
    Create a tree of nested lists from a sequence of tokens.
    
    Args:
        tokens: List of tokens
        
    Returns:
        Expression tree
    """
    assert_non_empty(tokens)
    token = analyze_token(tokens.pop(0))
    
    if type(token) in (int, float):
        return token
    if token in known_operators:
        if len(tokens) == 0 or tokens.pop(0) != '(':
            raise SyntaxError('expected ( after ' + token)
        return Exp(token, analyze_operands(tokens))
    else:
        raise SyntaxError('unexpected ' + token)


def analyze_operands(tokens: List[str]) -> List[Union[int, float, Exp]]:
    """
    Analyze a sequence of comma-separated operands.
    
    Args:
        tokens: List of tokens
        
    Returns:
        List of operands
    """
    assert_non_empty(tokens)
    operands = []
    while tokens[0] != ')':
        if operands and tokens.pop(0) != ',':
            raise SyntaxError('expected ,')
        operands.append(analyze(tokens))
    assert_non_empty(tokens)
    tokens.pop(0)  # Remove )
    return operands


def assert_non_empty(tokens: List[str]) -> None:
    """Raise an exception if tokens is empty."""
    if len(tokens) == 0:
        raise SyntaxError('unexpected end of line')


def analyze_token(token: str) -> Union[int, float, str]:
    """
    Return the value of token if it can be analyzed as a number, or token.
    
    Args:
        token: Token to analyze
        
    Returns:
        Parsed value or original token
    """
    try:
        return int(token)
    except (TypeError, ValueError):
        try:
            return float(token)
        except (TypeError, ValueError):
            return token


def read_eval_print_loop() -> None:
    """Run a read-eval-print loop for calculator."""
    while True:
        try:
            expression_tree = calc_parse(input('calc> '))
            print(calc_eval(expression_tree))
        except (SyntaxError, TypeError, ZeroDivisionError) as err:
            print(type(err).__name__ + ':', err)
        except (KeyboardInterrupt, EOFError):  # <Control>-D, etc. <ctrl-C>
            print('Calculation completed.')
            return


def run() -> None:
    """Start the calculator REPL."""
    read_eval_print_loop()


if __name__ == "__main__":
    run()

