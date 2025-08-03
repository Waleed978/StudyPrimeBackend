from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from app.db.base import Base

class PaymentPlan(Base):
    __tablename__ = "payment_plans"
    id = Column(Integer, primary_key=True, index=True)
    campus_id = Column(Integer, ForeignKey("campuses.id", ondelete="CASCADE"))
    plan_type = Column(String)
    deadline = Column(String)
    installment = Column(String)
    due_at = Column(String)
    frequency = Column(String)
    type = Column(String)
    detail = Column(String)

    campus = relationship("Campus", back_populates="payment_plans") 