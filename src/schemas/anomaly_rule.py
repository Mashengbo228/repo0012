from pydantic import BaseModel, ConfigDict
from datetime import datetime
from typing import Optional


class AnomalyRuleBase(BaseModel):
    rule_name: str
    rule_type: str
    severity: str = "medium"
    threshold_value: Optional[float] = None
    threshold_unit: Optional[str] = None
    description: Optional[str] = None
    is_active: bool = True
    check_expression: Optional[str] = None


class AnomalyRuleCreate(AnomalyRuleBase):
    pass


class AnomalyRuleUpdate(BaseModel):
    rule_name: Optional[str] = None
    rule_type: Optional[str] = None
    severity: Optional[str] = None
    threshold_value: Optional[float] = None
    threshold_unit: Optional[str] = None
    description: Optional[str] = None
    is_active: Optional[bool] = None
    check_expression: Optional[str] = None


class AnomalyRuleResponse(AnomalyRuleBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    created_at: datetime
    updated_at: datetime
