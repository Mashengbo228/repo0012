from sqlalchemy.orm import Session
from src.models.anomaly_rule import AnomalyRule
from typing import List, Optional


class AnomalyRuleRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, rule_id: int) -> Optional[AnomalyRule]:
        return self.db.query(AnomalyRule).filter(AnomalyRule.id == rule_id).first()

    def list_all(self, skip: int = 0, limit: int = 100) -> List[AnomalyRule]:
        return self.db.query(AnomalyRule).offset(skip).limit(limit).all()

    def list_active(self) -> List[AnomalyRule]:
        return self.db.query(AnomalyRule).filter(AnomalyRule.is_active == True).all()

    def create(self, rule: AnomalyRule) -> AnomalyRule:
        self.db.add(rule)
        self.db.commit()
        self.db.refresh(rule)
        return rule

    def update(self, rule: AnomalyRule) -> AnomalyRule:
        self.db.commit()
        self.db.refresh(rule)
        return rule

    def delete(self, rule: AnomalyRule) -> None:
        self.db.delete(rule)
        self.db.commit()
