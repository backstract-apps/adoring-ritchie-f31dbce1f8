from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Users(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True, autoincrement=True )
    username = Column(String, primary_key=False )
    email = Column(String, primary_key=False )
    password_hash = Column(String, primary_key=False )
    role = Column(String, primary_key=False )
    is_mfa_enabled = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Borrowers(Base):
    __tablename__ = 'borrowers'
    id = Column(Integer, primary_key=True, autoincrement=True )
    user_id = Column(Integer, primary_key=False )
    full_name = Column(String, primary_key=False )
    pii_data_encrypted = Column(String, primary_key=False )
    income_details = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Applications(Base):
    __tablename__ = 'applications'
    id = Column(Integer, primary_key=True, autoincrement=True )
    borrower_id = Column(Integer, primary_key=False )
    underwriter_id = Column(Integer, primary_key=False )
    requested_amount = Column(Float, primary_key=False )
    risk_score = Column(Float, primary_key=False )
    status = Column(String, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Loans(Base):
    __tablename__ = 'loans'
    id = Column(Integer, primary_key=True, autoincrement=True )
    borrower_id = Column(Integer, primary_key=False )
    application_id = Column(Integer, primary_key=False )
    principal_amount = Column(Float, primary_key=False )
    interest_rate = Column(Float, primary_key=False )
    term_months = Column(Integer, primary_key=False )
    current_status = Column(String, primary_key=False )
    current_balance = Column(Float, primary_key=False )


class AuditLogs(Base):
    __tablename__ = 'audit_logs'
    id = Column(Integer, primary_key=True, autoincrement=True )
    loan_id = Column(Integer, primary_key=False )
    actor_user_id = Column(Integer, primary_key=False )
    action_type = Column(String, primary_key=False )
    details_json = Column(String, primary_key=False )
    timestamp = Column(DateTime, primary_key=False )
    checksum = Column(String, primary_key=False )


class Payments(Base):
    __tablename__ = 'payments'
    id = Column(Integer, primary_key=True, autoincrement=True )
    loan_id = Column(Integer, primary_key=False )
    payment_amount = Column(Float, primary_key=False )
    payment_date = Column(DateTime, primary_key=False )
    payment_method = Column(String, primary_key=False )
    late_fee_applied = Column(Float, primary_key=False )
    is_recurring = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class Allocations(Base):
    __tablename__ = 'allocations'
    id = Column(Integer, primary_key=True, autoincrement=True )
    payment_id = Column(Integer, primary_key=False )
    allocation_type = Column(String, primary_key=False )
    amount_allocated = Column(Float, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


class AmortizationSchedule(Base):
    __tablename__ = 'amortization_schedule'
    id = Column(Integer, primary_key=True, autoincrement=True )
    loan_id = Column(Integer, primary_key=False )
    due_date = Column(Date, primary_key=False )
    scheduled_principal = Column(Float, primary_key=False )
    scheduled_interest = Column(Float, primary_key=False )
    is_paid = Column(Integer, primary_key=False )
    created_at = Column(DateTime, primary_key=False )


