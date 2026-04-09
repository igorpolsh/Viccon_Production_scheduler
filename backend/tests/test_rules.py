from app.services.rules import DurationInput, MaterialInput, estimate_material_units, estimate_phase_days, estimate_phase_hours


def test_duration_rules():
    hours = estimate_phase_hours(DurationInput(area_m2=120, fixed_base_hours=1.5, rate_per_hour=30, coats=2, productivity_multiplier=1.0))
    assert hours == 9.5
    assert estimate_phase_days(hours, daily_capacity_hours=8) == 2


def test_material_rules():
    raw, rounded = estimate_material_units(MaterialInput(area_m2=120, coats=2, coverage_m2_per_unit=10, wastage_pct=10, pack_size=20))
    assert raw == 26.4
    assert rounded == 40
