from datetime import date

from pydantic import BaseModel


class JobRead(BaseModel):
    id: int
    customer_name: str
    status: str
    due_date: date | None
    area_m2: float | None

    model_config = {"from_attributes": True}


class JobDetail(JobRead):
    address_text: str | None
    service_category_id: int | None
    finish_type_id: int | None
    quoted_revenue_ex_gst: float | None
