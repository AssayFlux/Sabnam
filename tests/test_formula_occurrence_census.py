from scripts.formula_occurrence_census import detect_candidates


def test_tex_commands_followed_immediately_by_digits_are_detected():
    source = r"""| Energy drift | (3.955724636739433\times10^{-13}) |
| Angle | \sin0.5 |
| Generator | \omega_s |
"""
    rows = detect_candidates("research/report.md", source)
    assert [row["start_line"] for row in rows] == [1, 2, 3]
    assert all("inline_or_tex_math" in row["candidate_kind"] for row in rows)


def test_math_greek_and_operator_commands_are_detected_in_prose():
    source = r"Here \theta\in[-1,1] and \dot x=\omega\times x."
    rows = detect_candidates("research/report.md", source)
    assert len(rows) == 1
    assert "inline_or_tex_math" in rows[0]["candidate_kind"]
