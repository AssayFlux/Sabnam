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
        "inertia_conditioning_and_scale_covariance",
        "compliant_contact_step_refinement",
        "compliant_stiffness_sweep",
        "frictionless_impact_checks",
    } <= set(cases)
    assert all(
        value is None or isinstance(value, (int, float))
        for row in cases["inertia_conditioning_and_scale_covariance"]["rows"]
        for value in row.values()
        if not isinstance(value, str)
    )
    impact = cases["frictionless_impact_checks"]
    assert impact["single_contact"]["kinetic_energy_after"] <= (
        impact["single_contact"]["kinetic_energy_before"] + 1e-10
    )
    assert impact["three_contact_restitution_0_2"]["kinetic_energy_after"] <= (
        impact["three_contact_restitution_0_2"]["kinetic_energy_before"] + 1e-10
    )
    assert len(impact["three_contact_restitution_0_2"]["normal_impulses"]) == 3
    conditioning = cases["inertia_conditioning_and_scale_covariance"]
    assert len(conditioning["rotated_spd_rows"]) == 4
    assert len(conditioning["scale_covariance_rows"]) == 3
    assert cases["compliant_contact_step_refinement"]["fine_to_reference_state_error"] >= 0
    stiffness = cases["compliant_stiffness_sweep"]["rows"]
    assert len(stiffness) == 3
    assert all(3.5 < order < 4.5 for row in stiffness for order in row["observed_orders"])
