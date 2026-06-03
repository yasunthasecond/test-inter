from sqlalchemy import Column, Integer, String, Text, ForeignKey, DateTime, Boolean
from sqlalchemy.orm import relationship
import datetime
from database import Base


class BusinessOwner(Base):
    __tablename__ = "business_owners"
    
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=True)
    first_name = Column(String, nullable=True)
    last_name = Column(String, nullable=True)
    company_name = Column(String, index=True, nullable=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    plan_type = Column(String, default="starter") # e.g. starter, pro
    
    agents = relationship("AIEmployee", back_populates="owner")
    organization = relationship("Organization", back_populates="owner", uselist=False)

class Organization(Base):
    __tablename__ = "organizations"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("business_owners.id"), unique=True)
    
    org_name = Column(String)
    org_type = Column(String)
    employee_size = Column(String)
    country = Column(String)
    address = Column(String)
    phone_number = Column(String)
    referral_source = Column(String)
    
    owner = relationship("BusinessOwner", back_populates="organization")

class AIEmployee(Base):
    __tablename__ = "ai_employees"
    
    id = Column(Integer, primary_key=True, index=True)
    owner_id = Column(Integer, ForeignKey("business_owners.id"))
    
    name = Column(String, index=True) # e.g. "Sarah"
    role = Column(String) # e.g. "Customer Support"
    system_prompt = Column(Text) # Instructions for the LLM
    knowledge_base = Column(Text) # FAQs, business rules
    is_active = Column(Boolean, default=True)
    
    owner = relationship("BusinessOwner", back_populates="agents")

    logs = relationship("InteractionLog", back_populates="agent")

class InteractionLog(Base):
    __tablename__ = "interaction_logs"
    
    id = Column(Integer, primary_key=True, index=True)
    agent_id = Column(Integer, ForeignKey("ai_employees.id"))
    customer_id = Column(String) # E.g., session ID or phone number
    message_in = Column(Text)
    message_out = Column(Text)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
    
    agent = relationship("AIEmployee", back_populates="logs")
