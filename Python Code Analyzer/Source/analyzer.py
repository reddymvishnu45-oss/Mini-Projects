
import ast
from complexity import calculate_complexity


def count_nodes(nodes, node_type):

    return sum(
        isinstance(node, node_type)
        for node in nodes
    )


def count_lines(source):

    lines = source.splitlines()

    blank = sum(
        1 for line in lines if not line.strip()
    )

    comments = sum(
        1 for line in lines
        if line.strip().startswith("#")
    )

    return {
        "Total Lines": len(lines),
        "Code Lines": len(lines) - blank - comments,
        "Blank Lines": blank,
        "Comment Lines": comments
    }


def analyze_function(filename, node):

    return {
        "File": filename,
        "Function": node.name,
        "Line": node.lineno,
        "Length": node.end_lineno - node.lineno + 1,
        "Complexity": calculate_complexity(node)
    }


def function_warnings(function):

    warnings = []

    name = function["Function"]
    line = function["Line"]

    if function["Length"] > 50:

        warnings.append(
            f"Line {line}: {name} exceeds 50 lines."
        )

    if function["Complexity"] >= 10:

        warnings.append(
            f"Line {line}: High complexity in {name}."
        )

    return warnings


def collect_warnings(nodes, functions):

    warnings = []

    for function in functions:

        warnings.extend(function_warnings(function))

    for node in nodes:

        if isinstance(node, ast.ExceptHandler) and node.type is None:

            warnings.append(
                f"Line {node.lineno}: Bare except detected."
            )

    return warnings


def analyze_code(filename, source):

    tree = ast.parse(source, filename=filename)

    nodes = list(ast.walk(tree))

    functions = [
        analyze_function(filename, node)
        for node in nodes
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))
    ]

    warnings = collect_warnings(nodes, functions)

    return {
        "File": filename,
        **count_lines(source),
        "Classes": count_nodes(nodes, ast.ClassDef),
        "Imports": count_nodes(nodes, (ast.Import, ast.ImportFrom)),
        "Loops": count_nodes(nodes, (ast.For, ast.AsyncFor, ast.While)),
        "Conditions": count_nodes(nodes, ast.If),
        "Functions": functions,
        "Warnings": warnings,
        "Score": max(0, 100 - len(warnings) * 5)
    }
