from sqlalchemy.orm import Session
from src.repositories.anomaly_rule_repo import AnomalyRuleRepository
from src.models.anomaly_rule import AnomalyRule
from src.schemas.anomaly_rule import AnomalyRuleCreate, AnomalyRuleUpdate
from typing import List, Optional


class AnomalyRuleService:
    def __init__(self, db: Session):
        self.repo = AnomalyRuleRepository(db)

    def get_rule(self, rule_id: int) -> Optional[AnomalyRule]:
        return self.repo.get_by_id(rule_id)

    def list_rules(self, skip: int = 0, limit: int = 100) -> List[AnomalyRule]:
        return self.repo.list_all(skip=skip, limit=limit)

    def list_active_rules(self) -> List[AnomalyRule]:
        return self.repo.list_active()

    def create_rule(self, data: AnomalyRuleCreate) -> AnomalyRule:
        rule = AnomalyRule(**data.model_dump())
        return self.repo.create(rule)

    def update_rule(self, rule_id: int, data: AnomalyRuleUpdate) -> Optional[AnomalyRule]:
        rule = self.repo.get_by_id(rule_id)
        if not rule:
            return None
        for key, value in data.model_dump(exclude_unset=True).items():
            setattr(rule, key, value)
        return self.repo.update(rule)

    def delete_rule(self, rule_id: int) -> bool:
        rule = self.repo.get_by_id(rule_id)
        if not rule:
            return False
        self.repo.delete(rule)
        return True
