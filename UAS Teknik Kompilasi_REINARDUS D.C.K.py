import re
class Node:
    pass


class NumberNode(Node):
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f"{self.value}"


class BinOpNode(Node):
    def __init__(self, left, op, right):
        self.left = left
        self.op = op
        self.right = right

    def __repr__(self):
        return f"({self.left} {self.op} {self.right})"


def evaluate(node):
    if isinstance(node, NumberNode):
        return node.value

    if isinstance(node, BinOpNode):
        left_val = evaluate(node.left)
        right_val = evaluate(node.right)

        if node.op == '+':
            return left_val + right_val
        elif node.op == '-':
            return left_val - right_val
        elif node.op == '*':
            return left_val * right_val
        elif node.op == '/':
            return left_val / right_val


def print_tree(node, level=0, prefix="Root: "):
    if isinstance(node, NumberNode):
        print(" " * level + prefix + f"Num({node.value})")
    elif isinstance(node, BinOpNode):
        print(" " * level + prefix + f"Op({node.op})")
        print_tree(node.left, level + 1, "L-- ")
        print_tree(node.right, level + 1, "R-- ")


if __name__ == "__main__":
    node_5 = NumberNode(5)
    node_4 = NumberNode(4)
    mul_node = BinOpNode(node_5, '*', node_4)

    node_3 = NumberNode(3)
    ast_root = BinOpNode(node_3, '+', mul_node)

    print("=== Struktur Abstract Syntax Tree (AST) ===")
    print_tree(ast_root)
    print("-" * 40)

    hasil = evaluate(ast_root)
    print(f"Hasil Evaluasi AST: {hasil}")
