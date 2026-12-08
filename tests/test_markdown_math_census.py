from scripts.markdown_math_census import extract_markdown_math


def _extract(source):
    return extract_markdown_math(
        source,
        source_path="paper/example.md",
        source_branch="Alpha",
        frozen_commit="a" * 40,
        source_blob_sha="b" * 40,
    )


def test_markdown_census_extracts_inline_display_and_environment_math():
    source = r"""# Kinematics
Inline \(x^2+y^2=1\) and $z=e^{it}$.
\[
a=b+c
\]
$$
\int_0^1 t\,dt=\frac12
$$
\begin{align}
u&=v+w
\end{align}
\begin{equation}
E=mc^2
\end{equation}
"""
    rows, anomalies = _extract(source)
    assert len(rows) == 6
    assert not anomalies
    assert {row["delimiter"] for row in rows} == {r"\(\)", "$", r"\[", "$$", "align", "equation"}
    assert all(row["heading_context"] == "Kinematics" for row in rows)


def test_markdown_census_ignores_fenced_code_and_escaped_dollars():
    source = r"""Text with escaped \$not_math$.
~~~python
x = "$not math$"
\[
not math
\]
~~~
Actual \(x=1\).
"""
    rows, anomalies = _extract(source)
    assert len(rows) == 1
    assert rows[0]["expression"] == "x=1"
    assert not anomalies


def test_markdown_census_reports_unterminated_display_and_control_characters():
    source = "# Broken\n\\[\nx=1\n"
    rows, anomalies = _extract(source)
    assert not rows
    assert len(anomalies) == 1
    assert anomalies[0]["anomaly"] == "UNTERMINATED_DISPLAY_MATH"


def test_markdown_census_flags_control_characters_inside_math():
    source = "# Corrupt formula\n\\[\nx = " + chr(8) + "y\n\\]\n"
    rows, anomalies = _extract(source)
    assert len(rows) == 1
    assert rows[0]["contains_control_characters"] is True
    assert not anomalies
