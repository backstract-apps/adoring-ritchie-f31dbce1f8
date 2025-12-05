from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_mfa_enabled: Optional[int]=None
    created_at: Optional[Any]=None


class ReadUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_mfa_enabled: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Borrowers(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    pii_data_encrypted: Optional[str]=None
    income_details: Optional[str]=None
    created_at: Optional[Any]=None


class ReadBorrowers(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    pii_data_encrypted: Optional[str]=None
    income_details: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Applications(BaseModel):
    borrower_id: Optional[int]=None
    underwriter_id: Optional[int]=None
    requested_amount: Optional[float]=None
    risk_score: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None


class ReadApplications(BaseModel):
    borrower_id: Optional[int]=None
    underwriter_id: Optional[int]=None
    requested_amount: Optional[float]=None
    risk_score: Optional[float]=None
    status: Optional[str]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Loans(BaseModel):
    borrower_id: Optional[int]=None
    application_id: Optional[int]=None
    principal_amount: Optional[float]=None
    interest_rate: Optional[float]=None
    term_months: Optional[int]=None
    current_status: Optional[str]=None
    current_balance: Optional[float]=None


class ReadLoans(BaseModel):
    borrower_id: Optional[int]=None
    application_id: Optional[int]=None
    principal_amount: Optional[float]=None
    interest_rate: Optional[float]=None
    term_months: Optional[int]=None
    current_status: Optional[str]=None
    current_balance: Optional[float]=None
    class Config:
        from_attributes = True


class AuditLogs(BaseModel):
    loan_id: Optional[int]=None
    actor_user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[Any]=None
    checksum: Optional[str]=None


class ReadAuditLogs(BaseModel):
    loan_id: Optional[int]=None
    actor_user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[Any]=None
    checksum: Optional[str]=None
    class Config:
        from_attributes = True


class Payments(BaseModel):
    loan_id: Optional[int]=None
    payment_amount: Optional[float]=None
    payment_date: Optional[Any]=None
    payment_method: Optional[str]=None
    late_fee_applied: Optional[float]=None
    is_recurring: Optional[int]=None
    created_at: Optional[Any]=None


class ReadPayments(BaseModel):
    loan_id: Optional[int]=None
    payment_amount: Optional[float]=None
    payment_date: Optional[Any]=None
    payment_method: Optional[str]=None
    late_fee_applied: Optional[float]=None
    is_recurring: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class Allocations(BaseModel):
    payment_id: Optional[int]=None
    allocation_type: Optional[str]=None
    amount_allocated: Optional[float]=None
    created_at: Optional[Any]=None


class ReadAllocations(BaseModel):
    payment_id: Optional[int]=None
    allocation_type: Optional[str]=None
    amount_allocated: Optional[float]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True


class AmortizationSchedule(BaseModel):
    loan_id: Optional[int]=None
    due_date: Optional[datetime.date]=None
    scheduled_principal: Optional[float]=None
    scheduled_interest: Optional[float]=None
    is_paid: Optional[int]=None
    created_at: Optional[Any]=None


class ReadAmortizationSchedule(BaseModel):
    loan_id: Optional[int]=None
    due_date: Optional[datetime.date]=None
    scheduled_principal: Optional[float]=None
    scheduled_interest: Optional[float]=None
    is_paid: Optional[int]=None
    created_at: Optional[Any]=None
    class Config:
        from_attributes = True




class PostApplications(BaseModel):
    borrower_id: Optional[int]=None
    underwriter_id: Optional[int]=None
    requested_amount: Optional[Any]=None
    risk_score: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutApplicationsId(BaseModel):
    id: int = Field(...)
    borrower_id: Optional[int]=None
    underwriter_id: Optional[int]=None
    requested_amount: Optional[Any]=None
    risk_score: Optional[Any]=None
    status: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostPayments(BaseModel):
    loan_id: Optional[int]=None
    payment_amount: Optional[Any]=None
    payment_date: Optional[str]=None
    payment_method: Optional[str]=None
    late_fee_applied: Optional[Any]=None
    is_recurring: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutPaymentsId(BaseModel):
    id: int = Field(...)
    loan_id: Optional[int]=None
    payment_amount: Optional[Any]=None
    payment_date: Optional[str]=None
    payment_method: Optional[str]=None
    late_fee_applied: Optional[Any]=None
    is_recurring: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAmortizationSchedule(BaseModel):
    loan_id: Optional[int]=None
    due_date: Optional[Any]=None
    scheduled_principal: Optional[Any]=None
    scheduled_interest: Optional[Any]=None
    is_paid: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutAmortizationScheduleId(BaseModel):
    id: int = Field(...)
    loan_id: Optional[int]=None
    due_date: Optional[Any]=None
    scheduled_principal: Optional[Any]=None
    scheduled_interest: Optional[Any]=None
    is_paid: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostLoans(BaseModel):
    borrower_id: Optional[int]=None
    application_id: Optional[int]=None
    principal_amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    term_months: Optional[int]=None
    current_status: Optional[str]=None
    current_balance: Optional[Any]=None

    class Config:
        from_attributes = True



class PutLoansId(BaseModel):
    id: int = Field(...)
    borrower_id: Optional[int]=None
    application_id: Optional[int]=None
    principal_amount: Optional[Any]=None
    interest_rate: Optional[Any]=None
    term_months: Optional[int]=None
    current_status: Optional[str]=None
    current_balance: Optional[Any]=None

    class Config:
        from_attributes = True



class PostAuditLogs(BaseModel):
    loan_id: Optional[int]=None
    actor_user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[str]=None
    checksum: Optional[str]=None

    class Config:
        from_attributes = True



class PutAuditLogsId(BaseModel):
    id: int = Field(...)
    loan_id: Optional[int]=None
    actor_user_id: Optional[int]=None
    action_type: Optional[str]=None
    details_json: Optional[str]=None
    timestamp: Optional[str]=None
    checksum: Optional[str]=None

    class Config:
        from_attributes = True



class PutAllocationsId(BaseModel):
    id: int = Field(...)
    payment_id: Optional[int]=None
    allocation_type: Optional[str]=None
    amount_allocated: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostBorrowers(BaseModel):
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    pii_data_encrypted: Optional[str]=None
    income_details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutBorrowersId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    full_name: Optional[str]=None
    pii_data_encrypted: Optional[str]=None
    income_details: Optional[str]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_mfa_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    username: Optional[str]=None
    email: Optional[str]=None
    password_hash: Optional[str]=None
    role: Optional[str]=None
    is_mfa_enabled: Optional[int]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



class PostAllocations(BaseModel):
    payment_id: Optional[int]=None
    allocation_type: Optional[str]=None
    amount_allocated: Optional[Any]=None
    created_at: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for get_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteApplicationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_applications_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetPaymentsIdQueryParams(BaseModel):
    """Query parameter validation for get_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePaymentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_payments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLoansIdQueryParams(BaseModel):
    """Query parameter validation for get_loans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLoansIdQueryParams(BaseModel):
    """Query parameter validation for delete_loans_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for get_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAuditLogsIdQueryParams(BaseModel):
    """Query parameter validation for delete_audit_logs_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAllocationsIdQueryParams(BaseModel):
    """Query parameter validation for get_allocations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetBorrowersIdQueryParams(BaseModel):
    """Query parameter validation for get_borrowers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteBorrowersIdQueryParams(BaseModel):
    """Query parameter validation for delete_borrowers_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetAmortizationScheduleIdQueryParams(BaseModel):
    """Query parameter validation for get_amortization_schedule_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAllocationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_allocations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteAmortizationScheduleIdQueryParams(BaseModel):
    """Query parameter validation for delete_amortization_schedule_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
