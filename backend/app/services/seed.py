from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.entities import FinishType, Product, ServiceCategory, SurfaceCondition, Team, TeamCapability, WeatherRule


def seed_defaults(db: Session) -> None:
    if db.scalar(select(ServiceCategory.id).limit(1)):
        return

    categories = [
        ServiceCategory(name="Maintenance", code="maintenance"),
        ServiceCategory(name="Deck Restoration", code="deck_restoration"),
        ServiceCategory(name="Concrete Wash and Seal", code="concrete_wash_seal"),
        ServiceCategory(name="Stone Wash and Seal", code="stone_wash_seal"),
        ServiceCategory(name="Concrete Epoxy", code="concrete_epoxy"),
        ServiceCategory(name="Painting", code="painting"),
    ]
    finishes = [
        FinishType(name="Oil Stain", code="oil_stain"),
        FinishType(name="Water-Based Sealer", code="water_sealer"),
        FinishType(name="Epoxy", code="epoxy"),
        FinishType(name="Acrylic Paint", code="acrylic_paint"),
    ]
    conditions = [
        SurfaceCondition(name="Good", code="good"),
        SurfaceCondition(name="Weathered", code="weathered"),
        SurfaceCondition(name="Heavily Damaged", code="damaged"),
    ]
    teams = [
        Team(name="Wash Team 1", code="WASH1", team_type="washing"),
        Team(name="Finish Team 1", code="FIN1", team_type="finishing"),
        Team(name="Finish Team 2", code="FIN2", team_type="finishing"),
        Team(name="Painter Team", code="PAINT1", team_type="painting"),
        Team(name="Epoxy Specialist", code="EPOXY1", team_type="epoxy"),
    ]
    rules = [
        WeatherRule(name="Default Dry Rule", max_precip_mm=0.2, max_rain_probability=25, max_wind_kph=30),
        WeatherRule(name="Epoxy Strict", min_temp_c=12, max_humidity_pct=70, max_precip_mm=0, dry_window_after_hours=8),
    ]
    products = [
        Product(sku="SEAL-001", name="General Sealer 20L", supplier="Viccon Supply", category="Sealer", unit_type="litre", pack_size=20, unit_cost_ex_gst=180),
        Product(sku="EPOX-001", name="Concrete Epoxy Kit", supplier="Viccon Supply", category="Epoxy", unit_type="kit", pack_size=1, unit_cost_ex_gst=260),
    ]

    db.add_all(categories + finishes + conditions + teams + rules + products)
    db.flush()

    db.add_all(
        [
            TeamCapability(team_id=teams[0].id, service_category_id=categories[0].id, capability_level="lead", productivity_multiplier=1.0),
            TeamCapability(team_id=teams[1].id, service_category_id=categories[1].id, capability_level="lead", productivity_multiplier=1.1),
            TeamCapability(team_id=teams[2].id, service_category_id=categories[2].id, capability_level="lead", productivity_multiplier=1.0),
            TeamCapability(team_id=teams[3].id, service_category_id=categories[5].id, capability_level="lead", productivity_multiplier=1.0),
            TeamCapability(team_id=teams[4].id, service_category_id=categories[4].id, capability_level="expert", productivity_multiplier=0.9),
        ]
    )
    db.commit()
