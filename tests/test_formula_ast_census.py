from scripts.formula_ast_census import collect_python_expressions


def test_python_ast_census_extracts_arithmetic_calls_and_context():
    source = """\
def reduced_force(mass, speed):
    acceleration = -mass * speed**2
    return acceleration / sqrt(mass) + sin(speed)
"""
    rows = collect_python_expressions(
        source,
        source_path="src/sabnam/dynamics.py",
        source_branch="Alpha",
        frozen_commit="a" * 40,
        source_blob_sha="b" * 40,
    )
    assert rows
    assert all(row["enclosing_function"] == "reduced_force" for row in rows)
    assert any(row["ast_kind"] == "AST_ARITHMETIC_EXPRESSION" for row in rows)
    assert any(row["ast_kind"] == "AST_MATHEMATICAL_CALL_CANDIDATE" for row in rows)
    assert all(row["review_status"] == "UNREVIEWED" for row in rows)
    assert all(row["start_line"] >= 2 for row in rows)


def test_python_ast_census_preserves_multiline_expression_source():
    source = """\
def f(x):
    return (
        x * x
        + sqrt(x)
    )
"""
    rows = collect_python_expressions(
        source,
        source_path="tests/example.py",
        source_branch="Alpha",
        frozen_commit="a" * 40,
        source_blob_sha="b" * 40,
    )
    assert any(row["end_line"] > row["start_line"] for row in rows)
