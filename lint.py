#!/usr/bin/env python3
"""Linting tool for Sudoku game source code.

Verifies:
- Every source file lives inside a layer directory
- Imports respect the forward dependency direction
- No file exceeds 300 lines
- Uses Python's ast module for Python files
"""

import ast
import os
import sys
from pathlib import Path

SRC_DIR = Path(__file__).parent / "src"
LAYERS = ["types", "config", "repo", "service", "runtime", "ui", "providers", "utils"]

LAYER_IMPORTS = {
    "types": {"types"},
    "config": {"types", "config"},
    "repo": {"types", "config", "repo"},
    "service": {"types", "config", "repo", "providers", "service"},
    "runtime": {"types", "config", "repo", "service", "providers", "runtime"},
    "ui": {"types", "config", "service", "runtime", "providers", "ui"},
    "providers": {"types", "config", "utils", "providers"},
    "utils": {"utils"},
}


class ImportVisitor(ast.NodeVisitor):
    """Extract import statements from AST."""

    def __init__(self):
        self.imports = []

    def visit_Import(self, node):
        for alias in node.names:
            self.imports.append(alias.name.split(".")[0])
        self.generic_visit(node)

    def visit_ImportFrom(self, node):
        if node.module:
            self.imports.append(node.module.split(".")[0])
        self.generic_visit(node)


def get_layer(filepath: Path) -> str | None:
    """Determine which layer a file belongs to."""
    try:
        rel_path = filepath.relative_to(SRC_DIR)
        parts = rel_path.parts
        if parts and parts[0] in LAYERS:
            return parts[0]
    except ValueError:
        pass
    return None


def get_import_layers(imports: list[str]) -> set[str]:
    """Map import module names to layers."""
    layers = set()
    for imp in imports:
        if imp in LAYERS:
            layers.add(imp)
    return layers


def check_file(filepath: Path) -> list[tuple[str, int, str]]:
    """Check a single Python file for violations."""
    violations = []

    if not filepath.suffix == ".py":
        return violations

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except (IOError, UnicodeDecodeError) as e:
        violations.append((str(filepath), 1, f"Cannot read file: {e}"))
        return violations

    if len(lines) > 300:
        violations.append((str(filepath), 1, f"File exceeds 300 lines ({len(lines)} lines)"))

    try:
        tree = ast.parse("".join(lines), filename=str(filepath))
    except SyntaxError as e:
        violations.append((str(filepath), e.lineno or 1, f"Syntax error: {e.msg}"))
        return violations

    layer = get_layer(filepath)
    if layer is None:
        violations.append((str(filepath), 1, "File does not live inside a layer directory"))
        return violations

    visitor = ImportVisitor()
    visitor.visit(tree)

    import_layers = get_import_layers(visitor.imports)
    allowed_layers = LAYER_IMPORTS[layer]

    for import_layer in import_layers:
        if import_layer not in allowed_layers:
            violations.append(
                (
                    str(filepath),
                    1,
                    f"Import from layer '{import_layer}' violates layer dependencies. "
                    f"Layer '{layer}' may only import from: {', '.join(sorted(allowed_layers))}",
                )
            )

    return violations


def collect_python_files(directory: Path) -> list[Path]:
    """Recursively collect all Python files in directory."""
    files = []
    for root, _, filenames in os.walk(directory):
        for filename in filenames:
            if filename.endswith(".py"):
                files.append(Path(root) / filename)
    return files


def main() -> int:
    """Run linter and return exit code."""
    all_violations = []

    if not SRC_DIR.exists():
        print(f"Error: Source directory '{SRC_DIR}' not found", file=sys.stderr)
        return 1

    python_files = collect_python_files(SRC_DIR)

    for filepath in python_files:
        violations = check_file(filepath)
        all_violations.extend(violations)

    if all_violations:
        print("Linting failed. Violations found:")
        for filepath, lineno, message in all_violations:
            print(f"{filepath}:{lineno}: {message}")
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
