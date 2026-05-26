from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy.orm import Session
from typing import List
from src.db.session import get_db
from src.schemas.anomaly_rule import AnomalyRuleCreate, AnomalyRuleUpdate, AnomalyRuleResponse
from src.services.anomaly_rule_service import AnomalyRuleService

router = APIRouter(prefix="/anomaly-rules", tags=["异常规则"])


@router.get("", response_model=List[AnomalyRuleResponse])
def list_rules(
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    service = AnomalyRuleService(db)
    return service.list_rules(skip=skip, limit=limit)


@router.post("", response_model=AnomalyRuleResponse, status_code=201)
def create_rule(data: AnomalyRuleCreate, db: Session = Depends(get_db)):
    service = AnomalyRuleService(db)
    return service.create_rule(data)


@router.get("/{rule_id}", response_model=AnomalyRuleResponse)
def get_rule(rule_id: int, db: Session = Depends(get_db)):
    service = AnomalyRuleService(db)
    rule = service.get_rule(rule_id)
    if not rule:
        raise HTTPException(status_code=404, detail="Anomaly rule not found")
    return rule


@router.put("/{rule_id}", response_model=AnomalyRuleResponse)
def update_rule(rule_id: int, data: AnomalyRuleUpdate, db: Session = Depends(get_db)):
    service = AnomalyRuleService(db)
    rule = service.update_rule(rule_id, data)
    if not rule:
        raise HTTPException(status_code=404, detail="Anomaly rule not found")
    return rule


@router.delete("/{rule_id}", status_code=204)
def delete_rule(rule_id: int, db: Session = Depends(get_db)):
    service = AnomalyRuleService(db)
    if not service.delete_rule(rule_id):
        raise HTTPException(status_code=404, detail="Anomaly rule not found")
    return None
