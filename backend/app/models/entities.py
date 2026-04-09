from datetime import date, datetime, time
from decimal import Decimal

from sqlalchemy import Boolean, Date, DateTime, ForeignKey, Integer, Numeric, String, Text, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base


class TimestampMixin:
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    updated_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)


class ServiceCategory(Base):
    __tablename__ = "service_categories"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    code: Mapped[str] = mapped_column(String(40), unique=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    description: Mapped[str | None] = mapped_column(Text)


class FinishType(Base):
    __tablename__ = "finish_types"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    code: Mapped[str] = mapped_column(String(40), unique=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    description: Mapped[str | None] = mapped_column(Text)


class SurfaceCondition(Base):
    __tablename__ = "surface_conditions"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    code: Mapped[str] = mapped_column(String(40), unique=True)
    active: Mapped[bool] = mapped_column(Boolean, default=True)


class Job(Base, TimestampMixin):
    __tablename__ = "jobs"
    id: Mapped[int] = mapped_column(primary_key=True)
    external_job_id: Mapped[str | None] = mapped_column(String(120), unique=True)
    source_system: Mapped[str] = mapped_column(String(50), default="jobprogress")
    customer_name: Mapped[str] = mapped_column(String(200))
    address_text: Mapped[str | None] = mapped_column(String(255))
    suburb: Mapped[str | None] = mapped_column(String(120))
    postcode: Mapped[str | None] = mapped_column(String(20))
    latitude: Mapped[float | None]
    longitude: Mapped[float | None]
    service_category_id: Mapped[int | None] = mapped_column(ForeignKey("service_categories.id"))
    finish_type_id: Mapped[int | None] = mapped_column(ForeignKey("finish_types.id"))
    surface_condition_id: Mapped[int | None] = mapped_column(ForeignKey("surface_conditions.id"))
    area_m2: Mapped[float | None]
    quoted_revenue_ex_gst: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    quoted_revenue_inc_gst: Mapped[Decimal | None] = mapped_column(Numeric(12, 2))
    manager_name: Mapped[str | None] = mapped_column(String(120))
    notes: Mapped[str | None] = mapped_column(Text)
    material_notes: Mapped[str | None] = mapped_column(Text)
    site_constraints: Mapped[str | None] = mapped_column(Text)
    customer_time_constraints: Mapped[str | None] = mapped_column(Text)
    status: Mapped[str] = mapped_column(String(50), default="new")
    due_date: Mapped[date | None] = mapped_column(Date)
    scheduled_flag: Mapped[bool] = mapped_column(Boolean, default=False)
    completed_flag: Mapped[bool] = mapped_column(Boolean, default=False)
    payment_status: Mapped[str | None] = mapped_column(String(50))
    synced_at: Mapped[datetime | None] = mapped_column(DateTime)

    phases: Mapped[list["JobPhase"]] = relationship(back_populates="job", cascade="all, delete-orphan")


class WeatherRule(Base):
    __tablename__ = "weather_rules"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    min_temp_c: Mapped[float | None]
    max_temp_c: Mapped[float | None]
    max_wind_kph: Mapped[float | None]
    max_precip_mm: Mapped[float | None]
    max_rain_probability: Mapped[float | None]
    max_humidity_pct: Mapped[float | None]
    dry_window_before_hours: Mapped[float | None]
    dry_window_after_hours: Mapped[float | None]
    notes: Mapped[str | None] = mapped_column(Text)


class JobPhase(Base, TimestampMixin):
    __tablename__ = "job_phases"
    id: Mapped[int] = mapped_column(primary_key=True)
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id"))
    phase_type: Mapped[str] = mapped_column(String(50))
    sequence_no: Mapped[int] = mapped_column(Integer)
    name: Mapped[str] = mapped_column(String(120))
    required_service_category_id: Mapped[int | None] = mapped_column(ForeignKey("service_categories.id"))
    required_finish_type_id: Mapped[int | None] = mapped_column(ForeignKey("finish_types.id"))
    estimated_hours: Mapped[float | None]
    estimated_days: Mapped[float | None]
    min_gap_hours_from_previous: Mapped[float | None]
    must_be_same_day_group: Mapped[str | None] = mapped_column(String(50))
    must_be_consecutive_days: Mapped[bool] = mapped_column(Boolean, default=False)
    split_allowed: Mapped[bool] = mapped_column(Boolean, default=False)
    required_weather_rule_id: Mapped[int | None] = mapped_column(ForeignKey("weather_rules.id"))
    status: Mapped[str] = mapped_column(String(30), default="unscheduled")
    earliest_start_dt: Mapped[datetime | None] = mapped_column(DateTime)
    latest_finish_dt: Mapped[datetime | None] = mapped_column(DateTime)
    predecessor_phase_id: Mapped[int | None] = mapped_column(ForeignKey("job_phases.id"))

    job: Mapped[Job] = relationship(back_populates="phases")


class Team(Base):
    __tablename__ = "teams"
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(120), unique=True)
    code: Mapped[str] = mapped_column(String(30), unique=True)
    team_type: Mapped[str] = mapped_column(String(50))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[str | None] = mapped_column(Text)


class TeamMember(Base):
    __tablename__ = "team_members"
    id: Mapped[int] = mapped_column(primary_key=True)
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    name: Mapped[str] = mapped_column(String(120))
    role: Mapped[str] = mapped_column(String(80))
    hourly_cost_ex_gst: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[str | None] = mapped_column(Text)


class TeamCapability(Base):
    __tablename__ = "team_capabilities"
    id: Mapped[int] = mapped_column(primary_key=True)
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    service_category_id: Mapped[int | None] = mapped_column(ForeignKey("service_categories.id"))
    finish_type_id: Mapped[int | None] = mapped_column(ForeignKey("finish_types.id"))
    capability_level: Mapped[str] = mapped_column(String(40), default="standard")
    productivity_multiplier: Mapped[float] = mapped_column(default=1.0)
    can_lead: Mapped[bool] = mapped_column(Boolean, default=True)
    can_assist: Mapped[bool] = mapped_column(Boolean, default=True)
    split_allowed_override: Mapped[bool | None]
    notes: Mapped[str | None] = mapped_column(Text)


class AvailabilityBlock(Base):
    __tablename__ = "availability_blocks"
    id: Mapped[int] = mapped_column(primary_key=True)
    team_id: Mapped[int | None] = mapped_column(ForeignKey("teams.id"))
    team_member_id: Mapped[int | None] = mapped_column(ForeignKey("team_members.id"))
    start_dt: Mapped[datetime] = mapped_column(DateTime)
    end_dt: Mapped[datetime] = mapped_column(DateTime)
    block_type: Mapped[str] = mapped_column(String(40))
    reason: Mapped[str | None] = mapped_column(Text)


class WorkdayTemplate(Base):
    __tablename__ = "workday_templates"
    id: Mapped[int] = mapped_column(primary_key=True)
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    day_of_week: Mapped[int] = mapped_column(Integer)
    start_time: Mapped[time] = mapped_column(Time)
    end_time: Mapped[time] = mapped_column(Time)
    break_minutes: Mapped[int] = mapped_column(Integer, default=30)
    active: Mapped[bool] = mapped_column(Boolean, default=True)


class Product(Base):
    __tablename__ = "products"
    id: Mapped[int] = mapped_column(primary_key=True)
    sku: Mapped[str] = mapped_column(String(40), unique=True)
    name: Mapped[str] = mapped_column(String(120))
    supplier: Mapped[str | None] = mapped_column(String(120))
    category: Mapped[str | None] = mapped_column(String(80))
    unit_type: Mapped[str] = mapped_column(String(40))
    pack_size: Mapped[float] = mapped_column(default=1)
    unit_cost_ex_gst: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[str | None] = mapped_column(Text)


class MaterialRecipe(Base):
    __tablename__ = "material_recipes"
    id: Mapped[int] = mapped_column(primary_key=True)
    service_category_id: Mapped[int] = mapped_column(ForeignKey("service_categories.id"))
    finish_type_id: Mapped[int | None] = mapped_column(ForeignKey("finish_types.id"))
    surface_condition_id: Mapped[int | None] = mapped_column(ForeignKey("surface_conditions.id"))
    phase_type: Mapped[str | None] = mapped_column(String(50))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    coats: Mapped[float] = mapped_column(default=1)
    coverage_m2_per_unit: Mapped[float] = mapped_column(default=10)
    wastage_pct: Mapped[float] = mapped_column(default=0)
    rounding_mode: Mapped[str] = mapped_column(String(40), default="ceil_pack")
    quantity_formula_type: Mapped[str] = mapped_column(String(40), default="coverage")
    active: Mapped[bool] = mapped_column(Boolean, default=True)
    notes: Mapped[str | None] = mapped_column(Text)


class ScheduleAssignment(Base, TimestampMixin):
    __tablename__ = "schedule_assignments"
    id: Mapped[int] = mapped_column(primary_key=True)
    job_phase_id: Mapped[int] = mapped_column(ForeignKey("job_phases.id"))
    team_id: Mapped[int] = mapped_column(ForeignKey("teams.id"))
    scheduled_start_dt: Mapped[datetime] = mapped_column(DateTime)
    scheduled_end_dt: Mapped[datetime] = mapped_column(DateTime)
    travel_minutes_in: Mapped[int] = mapped_column(default=0)
    travel_minutes_out: Mapped[int | None]
    weather_status: Mapped[str | None] = mapped_column(String(20))
    confidence_score: Mapped[float | None]
    locked: Mapped[bool] = mapped_column(Boolean, default=False)
    source: Mapped[str] = mapped_column(String(20), default="manual")
    note: Mapped[str | None] = mapped_column(Text)


class MaterialRequirement(Base):
    __tablename__ = "material_requirements"
    id: Mapped[int] = mapped_column(primary_key=True)
    job_id: Mapped[int] = mapped_column(ForeignKey("jobs.id"))
    job_phase_id: Mapped[int | None] = mapped_column(ForeignKey("job_phases.id"))
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id"))
    projected_quantity: Mapped[float]
    rounded_quantity: Mapped[float]
    projected_cost_ex_gst: Mapped[Decimal] = mapped_column(Numeric(10, 2))
    actual_quantity: Mapped[float | None]
    actual_cost_ex_gst: Mapped[Decimal | None] = mapped_column(Numeric(10, 2))


class SyncRun(Base):
    __tablename__ = "sync_runs"
    id: Mapped[int] = mapped_column(primary_key=True)
    source_name: Mapped[str] = mapped_column(String(50))
    started_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    finished_at: Mapped[datetime | None] = mapped_column(DateTime)
    status: Mapped[str] = mapped_column(String(20), default="running")
    summary_json: Mapped[str | None] = mapped_column(Text)


class AuditLog(Base):
    __tablename__ = "audit_log"
    id: Mapped[int] = mapped_column(primary_key=True)
    actor: Mapped[str] = mapped_column(String(120))
    action: Mapped[str] = mapped_column(String(120))
    entity_type: Mapped[str] = mapped_column(String(50))
    entity_id: Mapped[str] = mapped_column(String(120))
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    payload_json: Mapped[str | None] = mapped_column(Text)
