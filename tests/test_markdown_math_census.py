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
    assert all(row["family_hints"] == "F2" for row in rows)
    assert all(row["canonical_formula_id"] == "" for row in rows)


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


def test_family_router_is_explicitly_heuristic_and_keeps_distinct_families():
    from scripts.markdown_math_census import route_family_hints

    assert route_family_hints(
        "paper/draft.md", "10.4 Connection underdetermination", "A+alpha"
    ) == "CONN-004"
    assert route_family_hints(
        "research/rolling.md", "5. Exact one-cycle translation", "Delta p"
    ) == "F10"
    assert route_family_hints(
        "research/impact.md", "2. Rigid frictionless simultaneous impact", "W lambda"
    ) == "F6"
    assert route_family_hints(
        "paper/unknown.md", "General notation", "x"
    ) == "UNROUTED"


def test_family_router_distinguishes_internal_su2_and_pose_conventions():
    from scripts.markdown_math_census import route_family_hints

    assert route_family_hints(
        "research/algebra.md", "Pauli coordinates and SU(2) lift", "U(t)"
    ) == "F7"
    assert route_family_hints(
        "research/frames.md", "SE(3) frames and spatial twist", "T(t)"
    ).split(";") == ["F2", "F0"]


def test_markdown_census_tracks_parent_headings_for_family_routing():
    source = r"""# Step 3
## Internal algebra
### Derivation
\[
\dot X=[\Omega,X]
\]
"""
    rows, anomalies = _extract(source)
    assert len(rows) == 1
    assert rows[0]["heading_context"] == "Step 3 > Internal algebra > Derivation"
    assert rows[0]["family_hints"] == "F7"
    assert not anomalies
