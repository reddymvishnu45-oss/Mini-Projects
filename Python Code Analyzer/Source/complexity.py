
import ast


class ComplexityAnalyzer(ast.NodeVisitor):

    def __init__(self):
        self.complexity = 1

    def generic_visit(self, node):

        if isinstance(node, (
            ast.If,
            ast.For,
            ast.AsyncFor,
            ast.While,
            ast.ExceptHandler,
            ast.IfExp
        )):

            self.complexity += 1

        elif isinstance(node, ast.BoolOp):

            self.complexity += len(node.values) - 1

        elif isinstance(node, ast.comprehension):

            self.complexity += 1 + len(node.ifs)

        super().generic_visit(node)

    def visit_FunctionDef(self, node):
        pass

    def visit_AsyncFunctionDef(self, node):
        pass

    def visit_ClassDef(self, node):
        pass

    def visit_Lambda(self, node):
        pass


def calculate_complexity(function):

    analyzer = ComplexityAnalyzer()

    for statement in function.body:
        analyzer.visit(statement)

    return analyzer.complexity
