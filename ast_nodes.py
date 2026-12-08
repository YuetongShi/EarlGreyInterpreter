from dataclasses import dataclass
from typing import Any, List, Optional


# Base class for all AST nodes, the super class, subclass will distinguish different types of nodes
class ASTNode:
    pass        # To be completed in subclass, a AST node might be any of the following

# 1. Type Nodes (e.g., int, str, list::list::int)
@dataclass
class TypeNode(ASTNode):
    name: str                                  # e.g., "int", "str", "list"
    inner_type: Optional["TypeNode"] = None    # Used for nested lists like list::int


# 2. Expression Nodes (things that evaluate to a value, e.g. brew int num
@dataclass
class LiteralNode(ASTNode):
    value: Any                                 # 42, 98.5, "tea", 'A', None (EMPTY)
    literal_type: str                          # "int", "float", "str", "char", "EMPTY"


@dataclass
# The case to record a single variable, not for declare
class VariableNode(ASTNode):
    name: str                                  # Variable name, e.g. "num"


@dataclass
# Used for calculation and comparing, e.g. 1 + 2, nested
class BinaryOpNode(ASTNode):
    left: ASTNode                              # Left expression
    operator: str                              # "+", "-", "*", "/", "==", ">=", etc.
    right: ASTNode                             # Right expression

@dataclass
# Operations requires only one value, e.g. steep (num poured 0)
class UnaryOpNode(ASTNode):
    operator: str                              # "poured", "++" or  "-" as negative (if no digits before it)
    operand: ASTNode


@dataclass
# The node for list type, nested
class ListLiteralNode(ASTNode):
    elements: List[ASTNode]                    # e.g., [1, 2, 3]


# 3. Statement Nodes (actions/instructions)
@dataclass
# The node to declare
class BrewStatementNode(ASTNode):
    var_type: Optional[TypeNode]               # Explicit type (e.g., TypeNode("int")) or None if omitted
    name: str                                  # Variable name
    value: ASTNode                             # Initializer expression


@dataclass
# The node for return (steep)
class SteepStatementNode(ASTNode):
    value: ASTNode                             # Return value (or LiteralNode(None, "EMPTY"))