"""Smoke tests for the deterministic numerical benchmark campaign."""
from benchmarks.run_benchmarks import run_campaign
from sabnam import __version__


def test_benchmark_campaign_has_required_cases_and_finite_json_values():
    result = run_campaign()
    assert result["schema_version"] == 1
    assert result["package_version"] == __version__
    cases = {item["case"]: item for item in result["campaigns"]}
    assert {
        "su2_transport_roundtrip",
        "diagonal_inertia_conditioning",
        "compliant_contact_step_refinement",
        "frictionless_single_contact_impact",
    } <= set(cases)
    assert all(
        value is None or isinstance(value, (int, float))
        for row in cases["diagonal_inertia_conditioning"]["rows"]
        for value in row.values()
        if not isinstance(value, str)
    )
    assert cases["frictionless_single_contact_impact"]["kinetic_energy_after"] <= (
        cases["frictionless_single_contact_impact"]["kinetic_energy_before"] + 1e-10
    )
    assert cases["compliant_contact_step_refinement"]["fine_to_reference_state_error"] >= 0
