from sqlalchemy.orm import Session
from app.db.models.work_experience import WorkExperience
from app.schemas.work_experience import WorkExperienceCreate
from typing import List, Optional

def get(db: Session, exp_id: int) -> Optional[WorkExperience]:
    return db.query(WorkExperience).filter(WorkExperience.id == exp_id).first()

def get_multi(db: Session, skip: int = 0, limit: int = 100) -> List[WorkExperience]:
    return db.query(WorkExperience).offset(skip).limit(limit).all()

def create(db: Session, exp_in: WorkExperienceCreate) -> WorkExperience:
    db_obj = WorkExperience(**exp_in.dict())
    db.add(db_obj)
    db.commit()
    db.refresh(db_obj)
    return db_obj

def update(db: Session, exp_id: int, exp_in: dict) -> Optional[WorkExperience]:
    obj = get(db, exp_id)
    if not obj:
        return None
    for field, value in exp_in.items():
        setattr(obj, field, value)
    db.commit()
    db.refresh(obj)
    return obj

def delete(db: Session, exp_id: int) -> bool:
    obj = get(db, exp_id)
    if not obj:
        return False
    db.delete(obj)
    db.commit()
    return True 