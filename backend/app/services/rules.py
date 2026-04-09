from dataclasses import dataclass
import math


@dataclass
class DurationInput:
    area_m2: float
    fixed_base_hours: float
    rate_per_hour: float
    coats: float = 1.0
    productivity_multiplier: float = 1.0


@dataclass
class MaterialInput:
    area_m2: float
    coats: float
    coverage_m2_per_unit: float
    wastage_pct: float
    pack_size: float


def estimate_phase_hours(data: DurationInput) -> float:
    effective_rate = max(data.rate_per_hour * data.productivity_multiplier, 0.1)
    return round(data.fixed_base_hours + (data.coats * (data.area_m2 / effective_rate)), 2)


def estimate_phase_days(hours: float, daily_capacity_hours: float = 8.0) -> int:
    return max(math.ceil(hours / daily_capacity_hours), 1)


def estimate_material_units(data: MaterialInput) -> tuple[float, float]:
    raw_units = (data.area_m2 * data.coats) / max(data.coverage_m2_per_unit, 0.01)
    with_wastage = raw_units * (1 + data.wastage_pct / 100)
    rounded = math.ceil(with_wastage / max(data.pack_size, 0.01)) * data.pack_size
    return round(with_wastage, 2), round(rounded, 2)
