from datetime import datetime
from typing import Optional

from pydantic import BaseModel, Field


class ResourceBase(BaseModel):
    name: str = Field(..., min_length=1, max_length=255, description="Resource name")
    description: Optional[str] = Field(None, max_length=1000, description="Resource description")
    status: str = Field(default="active", pattern="^(active|inactive|archived)$")


class ResourceCreate(ResourceBase):
    pass


class ResourceUpdate(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = Field(None, max_length=1000)
    status: Optional[str] = Field(None, pattern="^(active|inactive|archived)$")


class Resource(ResourceBase):
    id: int
    created_at: datetime
    updated_at: datetime

    model_config = {"from_attributes": True}
