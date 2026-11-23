
from typing import Optional
from pydantic import BaseModel, Field, ConfigDict


class Experience(BaseModel):
    model_config = ConfigDict(extra="forbid")

    role: Optional[str] = None
    company: Optional[str] = None
    duration: Optional[str] = None
    description: Optional[str] = None


class ResumeData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None

    education: list[str] = Field(default_factory=list)
    skills: list[str] = Field(default_factory=list)

    experience: list[Experience] = Field(
        default_factory=list
    )

    certifications: list[str] = Field(
        default_factory=list
    )

class InvoiceItem(BaseModel):
    model_config = ConfigDict(extra="forbid")

    description: str
    quantity: Optional[float] = None
    unit_price: Optional[float] = None
    total: Optional[float] = None


class InvoiceData(BaseModel):
    model_config = ConfigDict(extra="forbid")

    invoice_number: Optional[str] = None
    invoice_date: Optional[str] = None
    vendor_name: Optional[str] = None
    customer_name: Optional[str] = None
    currency: Optional[str] = None
    items: list[InvoiceItem] = Field(
        default_factory=list
    )
    subtotal: Optional[float] = None
    tax: Optional[float] = None
    total_amount: Optional[float] = None
