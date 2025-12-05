from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return None
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def get_applications_id(db: Session, id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    applications_one = query.first()

    applications_one = (
        (
            applications_one.to_dict()
            if hasattr(applications_one, "to_dict")
            else vars(applications_one)
        )
        if applications_one
        else applications_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_one": applications_one},
    }
    return res


async def post_applications(db: Session, raw_data: schemas.PostApplications):
    borrower_id: int = raw_data.borrower_id
    underwriter_id: int = raw_data.underwriter_id
    requested_amount: float = raw_data.requested_amount
    risk_score: float = raw_data.risk_score
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "status": status,
        "created_at": created_at,
        "risk_score": risk_score,
        "borrower_id": borrower_id,
        "underwriter_id": underwriter_id,
        "requested_amount": requested_amount,
    }
    new_applications = models.Applications(**record_to_be_added)
    db.add(new_applications)
    db.commit()
    db.refresh(new_applications)
    applications_inserted_record = new_applications.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_inserted_record": applications_inserted_record},
    }
    return res


async def put_applications_id(db: Session, raw_data: schemas.PutApplicationsId):
    id: int = raw_data.id
    borrower_id: int = raw_data.borrower_id
    underwriter_id: int = raw_data.underwriter_id
    requested_amount: float = raw_data.requested_amount
    risk_score: float = raw_data.risk_score
    status: str = raw_data.status
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "id": id,
            "status": status,
            "created_at": created_at,
            "risk_score": risk_score,
            "borrower_id": borrower_id,
            "underwriter_id": underwriter_id,
            "requested_amount": requested_amount,
        }.items():
            setattr(applications_edited_record, key, value)

        db.commit()
        db.refresh(applications_edited_record)

        applications_edited_record = (
            applications_edited_record.to_dict()
            if hasattr(applications_edited_record, "to_dict")
            else vars(applications_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_edited_record": applications_edited_record},
    }
    return res


async def delete_applications_id(db: Session, id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        applications_deleted = record_to_delete.to_dict()
    else:
        applications_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_deleted": applications_deleted},
    }
    return res


async def get_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    payments_one = query.first()

    payments_one = (
        (
            payments_one.to_dict()
            if hasattr(payments_one, "to_dict")
            else vars(payments_one)
        )
        if payments_one
        else payments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_one": payments_one},
    }
    return res


async def post_payments(db: Session, raw_data: schemas.PostPayments):
    loan_id: int = raw_data.loan_id
    payment_amount: float = raw_data.payment_amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_method: str = raw_data.payment_method
    late_fee_applied: float = raw_data.late_fee_applied
    is_recurring: int = raw_data.is_recurring
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "loan_id": loan_id,
        "created_at": created_at,
        "is_recurring": is_recurring,
        "payment_date": payment_date,
        "payment_amount": payment_amount,
        "payment_method": payment_method,
        "late_fee_applied": late_fee_applied,
    }
    new_payments = models.Payments(**record_to_be_added)
    db.add(new_payments)
    db.commit()
    db.refresh(new_payments)
    payments_inserted_record = new_payments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_inserted_record": payments_inserted_record},
    }
    return res


async def put_payments_id(db: Session, raw_data: schemas.PutPaymentsId):
    id: int = raw_data.id
    loan_id: int = raw_data.loan_id
    payment_amount: float = raw_data.payment_amount
    payment_date: str = convert_to_datetime(raw_data.payment_date)
    payment_method: str = raw_data.payment_method
    late_fee_applied: float = raw_data.late_fee_applied
    is_recurring: int = raw_data.is_recurring
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))
    payments_edited_record = query.first()

    if payments_edited_record:
        for key, value in {
            "id": id,
            "loan_id": loan_id,
            "created_at": created_at,
            "is_recurring": is_recurring,
            "payment_date": payment_date,
            "payment_amount": payment_amount,
            "payment_method": payment_method,
            "late_fee_applied": late_fee_applied,
        }.items():
            setattr(payments_edited_record, key, value)

        db.commit()
        db.refresh(payments_edited_record)

        payments_edited_record = (
            payments_edited_record.to_dict()
            if hasattr(payments_edited_record, "to_dict")
            else vars(payments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_edited_record": payments_edited_record},
    }
    return res


async def delete_payments_id(db: Session, id: int):

    query = db.query(models.Payments)
    query = query.filter(and_(models.Payments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        payments_deleted = record_to_delete.to_dict()
    else:
        payments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_deleted": payments_deleted},
    }
    return res


async def post_amortization_schedule(
    db: Session, raw_data: schemas.PostAmortizationSchedule
):
    loan_id: int = raw_data.loan_id
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    scheduled_principal: float = raw_data.scheduled_principal
    scheduled_interest: float = raw_data.scheduled_interest
    is_paid: int = raw_data.is_paid
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "is_paid": is_paid,
        "loan_id": loan_id,
        "due_date": due_date,
        "created_at": created_at,
        "scheduled_interest": scheduled_interest,
        "scheduled_principal": scheduled_principal,
    }
    new_amortization_schedule = models.AmortizationSchedule(**record_to_be_added)
    db.add(new_amortization_schedule)
    db.commit()
    db.refresh(new_amortization_schedule)
    amortization_schedule_inserted_record = new_amortization_schedule.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "amortization_schedule_inserted_record": amortization_schedule_inserted_record
        },
    }
    return res


async def put_amortization_schedule_id(
    db: Session, raw_data: schemas.PutAmortizationScheduleId
):
    id: int = raw_data.id
    loan_id: int = raw_data.loan_id
    due_date: datetime.date = convert_to_datetime(raw_data.due_date)
    scheduled_principal: float = raw_data.scheduled_principal
    scheduled_interest: float = raw_data.scheduled_interest
    is_paid: int = raw_data.is_paid
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.AmortizationSchedule)
    query = query.filter(and_(models.AmortizationSchedule.id == id))
    amortization_schedule_edited_record = query.first()

    if amortization_schedule_edited_record:
        for key, value in {
            "id": id,
            "is_paid": is_paid,
            "loan_id": loan_id,
            "due_date": due_date,
            "created_at": created_at,
            "scheduled_interest": scheduled_interest,
            "scheduled_principal": scheduled_principal,
        }.items():
            setattr(amortization_schedule_edited_record, key, value)

        db.commit()
        db.refresh(amortization_schedule_edited_record)

        amortization_schedule_edited_record = (
            amortization_schedule_edited_record.to_dict()
            if hasattr(amortization_schedule_edited_record, "to_dict")
            else vars(amortization_schedule_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {
            "amortization_schedule_edited_record": amortization_schedule_edited_record
        },
    }
    return res


async def get_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    loans_one = query.first()

    loans_one = (
        (loans_one.to_dict() if hasattr(loans_one, "to_dict") else vars(loans_one))
        if loans_one
        else loans_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_one": loans_one},
    }
    return res


async def post_loans(db: Session, raw_data: schemas.PostLoans):
    borrower_id: int = raw_data.borrower_id
    application_id: int = raw_data.application_id
    principal_amount: float = raw_data.principal_amount
    interest_rate: float = raw_data.interest_rate
    term_months: int = raw_data.term_months
    current_status: str = raw_data.current_status
    current_balance: float = raw_data.current_balance

    record_to_be_added = {
        "borrower_id": borrower_id,
        "term_months": term_months,
        "interest_rate": interest_rate,
        "application_id": application_id,
        "current_status": current_status,
        "current_balance": current_balance,
        "principal_amount": principal_amount,
    }
    new_loans = models.Loans(**record_to_be_added)
    db.add(new_loans)
    db.commit()
    db.refresh(new_loans)
    loans_inserted_record = new_loans.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_inserted_record": loans_inserted_record},
    }
    return res


async def put_loans_id(db: Session, raw_data: schemas.PutLoansId):
    id: int = raw_data.id
    borrower_id: int = raw_data.borrower_id
    application_id: int = raw_data.application_id
    principal_amount: float = raw_data.principal_amount
    interest_rate: float = raw_data.interest_rate
    term_months: int = raw_data.term_months
    current_status: str = raw_data.current_status
    current_balance: float = raw_data.current_balance

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))
    loans_edited_record = query.first()

    if loans_edited_record:
        for key, value in {
            "id": id,
            "borrower_id": borrower_id,
            "term_months": term_months,
            "interest_rate": interest_rate,
            "application_id": application_id,
            "current_status": current_status,
            "current_balance": current_balance,
            "principal_amount": principal_amount,
        }.items():
            setattr(loans_edited_record, key, value)

        db.commit()
        db.refresh(loans_edited_record)

        loans_edited_record = (
            loans_edited_record.to_dict()
            if hasattr(loans_edited_record, "to_dict")
            else vars(loans_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_edited_record": loans_edited_record},
    }
    return res


async def delete_loans_id(db: Session, id: int):

    query = db.query(models.Loans)
    query = query.filter(and_(models.Loans.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        loans_deleted = record_to_delete.to_dict()
    else:
        loans_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_deleted": loans_deleted},
    }
    return res


async def get_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    audit_logs_one = query.first()

    audit_logs_one = (
        (
            audit_logs_one.to_dict()
            if hasattr(audit_logs_one, "to_dict")
            else vars(audit_logs_one)
        )
        if audit_logs_one
        else audit_logs_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_one": audit_logs_one},
    }
    return res


async def post_audit_logs(db: Session, raw_data: schemas.PostAuditLogs):
    loan_id: int = raw_data.loan_id
    actor_user_id: int = raw_data.actor_user_id
    action_type: str = raw_data.action_type
    details_json: str = raw_data.details_json
    timestamp: str = raw_data.timestamp
    checksum: str = raw_data.checksum

    record_to_be_added = {
        "loan_id": loan_id,
        "checksum": checksum,
        "timestamp": timestamp,
        "action_type": action_type,
        "details_json": details_json,
        "actor_user_id": actor_user_id,
    }
    new_audit_logs = models.AuditLogs(**record_to_be_added)
    db.add(new_audit_logs)
    db.commit()
    db.refresh(new_audit_logs)
    audit_logs_inserted_record = new_audit_logs.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_inserted_record": audit_logs_inserted_record},
    }
    return res


async def put_audit_logs_id(db: Session, raw_data: schemas.PutAuditLogsId):
    id: int = raw_data.id
    loan_id: int = raw_data.loan_id
    actor_user_id: int = raw_data.actor_user_id
    action_type: str = raw_data.action_type
    details_json: str = raw_data.details_json
    timestamp: str = raw_data.timestamp
    checksum: str = raw_data.checksum

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))
    audit_logs_edited_record = query.first()

    if audit_logs_edited_record:
        for key, value in {
            "id": id,
            "loan_id": loan_id,
            "checksum": checksum,
            "timestamp": timestamp,
            "action_type": action_type,
            "details_json": details_json,
            "actor_user_id": actor_user_id,
        }.items():
            setattr(audit_logs_edited_record, key, value)

        db.commit()
        db.refresh(audit_logs_edited_record)

        audit_logs_edited_record = (
            audit_logs_edited_record.to_dict()
            if hasattr(audit_logs_edited_record, "to_dict")
            else vars(audit_logs_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_edited_record": audit_logs_edited_record},
    }
    return res


async def delete_audit_logs_id(db: Session, id: int):

    query = db.query(models.AuditLogs)
    query = query.filter(and_(models.AuditLogs.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        audit_logs_deleted = record_to_delete.to_dict()
    else:
        audit_logs_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_deleted": audit_logs_deleted},
    }
    return res


async def get_allocations(db: Session):

    query = db.query(models.Allocations)

    allocations_all = query.all()
    allocations_all = (
        [new_data.to_dict() for new_data in allocations_all]
        if allocations_all
        else allocations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allocations_all": allocations_all},
    }
    return res


async def get_allocations_id(db: Session, id: int):

    query = db.query(models.Allocations)
    query = query.filter(and_(models.Allocations.id == id))

    allocations_one = query.first()

    allocations_one = (
        (
            allocations_one.to_dict()
            if hasattr(allocations_one, "to_dict")
            else vars(allocations_one)
        )
        if allocations_one
        else allocations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allocations_one": allocations_one},
    }
    return res


async def put_allocations_id(db: Session, raw_data: schemas.PutAllocationsId):
    id: int = raw_data.id
    payment_id: int = raw_data.payment_id
    allocation_type: str = raw_data.allocation_type
    amount_allocated: float = raw_data.amount_allocated
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Allocations)
    query = query.filter(and_(models.Allocations.id == id))
    allocations_edited_record = query.first()

    if allocations_edited_record:
        for key, value in {
            "id": id,
            "created_at": created_at,
            "payment_id": payment_id,
            "allocation_type": allocation_type,
            "amount_allocated": amount_allocated,
        }.items():
            setattr(allocations_edited_record, key, value)

        db.commit()
        db.refresh(allocations_edited_record)

        allocations_edited_record = (
            allocations_edited_record.to_dict()
            if hasattr(allocations_edited_record, "to_dict")
            else vars(allocations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allocations_edited_record": allocations_edited_record},
    }
    return res


async def get_borrowers_id(db: Session, id: int):

    query = db.query(models.Borrowers)
    query = query.filter(and_(models.Borrowers.id == id))

    borrowers_one = query.first()

    borrowers_one = (
        (
            borrowers_one.to_dict()
            if hasattr(borrowers_one, "to_dict")
            else vars(borrowers_one)
        )
        if borrowers_one
        else borrowers_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"borrowers_one": borrowers_one},
    }
    return res


async def post_borrowers(db: Session, raw_data: schemas.PostBorrowers):
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    pii_data_encrypted: str = raw_data.pii_data_encrypted
    income_details: str = raw_data.income_details
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "user_id": user_id,
        "full_name": full_name,
        "created_at": created_at,
        "income_details": income_details,
        "pii_data_encrypted": pii_data_encrypted,
    }
    new_borrowers = models.Borrowers(**record_to_be_added)
    db.add(new_borrowers)
    db.commit()
    db.refresh(new_borrowers)
    borrowers_inserted_record = new_borrowers.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"borrowers_inserted_record": borrowers_inserted_record},
    }
    return res


async def put_borrowers_id(db: Session, raw_data: schemas.PutBorrowersId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    full_name: str = raw_data.full_name
    pii_data_encrypted: str = raw_data.pii_data_encrypted
    income_details: str = raw_data.income_details
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Borrowers)
    query = query.filter(and_(models.Borrowers.id == id))
    borrowers_edited_record = query.first()

    if borrowers_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "full_name": full_name,
            "created_at": created_at,
            "income_details": income_details,
            "pii_data_encrypted": pii_data_encrypted,
        }.items():
            setattr(borrowers_edited_record, key, value)

        db.commit()
        db.refresh(borrowers_edited_record)

        borrowers_edited_record = (
            borrowers_edited_record.to_dict()
            if hasattr(borrowers_edited_record, "to_dict")
            else vars(borrowers_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"borrowers_edited_record": borrowers_edited_record},
    }
    return res


async def delete_borrowers_id(db: Session, id: int):

    query = db.query(models.Borrowers)
    query = query.filter(and_(models.Borrowers.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        borrowers_deleted = record_to_delete.to_dict()
    else:
        borrowers_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"borrowers_deleted": borrowers_deleted},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_mfa_enabled: int = raw_data.is_mfa_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "role": role,
        "email": email,
        "username": username,
        "created_at": created_at,
        "password_hash": password_hash,
        "is_mfa_enabled": is_mfa_enabled,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    username: str = raw_data.username
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    role: str = raw_data.role
    is_mfa_enabled: int = raw_data.is_mfa_enabled
    created_at: str = convert_to_datetime(raw_data.created_at)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "role": role,
            "email": email,
            "username": username,
            "created_at": created_at,
            "password_hash": password_hash,
            "is_mfa_enabled": is_mfa_enabled,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def get_amortization_schedule_id(db: Session, id: int):

    query = db.query(models.AmortizationSchedule)
    query = query.filter(and_(models.AmortizationSchedule.id == id))

    amortization_schedule_one = query.first()

    amortization_schedule_one = (
        (
            amortization_schedule_one.to_dict()
            if hasattr(amortization_schedule_one, "to_dict")
            else vars(amortization_schedule_one)
        )
        if amortization_schedule_one
        else amortization_schedule_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amortization_schedule_one": amortization_schedule_one},
    }
    return res


async def delete_allocations_id(db: Session, id: int):

    query = db.query(models.Allocations)
    query = query.filter(and_(models.Allocations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        allocations_deleted = record_to_delete.to_dict()
    else:
        allocations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allocations_deleted": allocations_deleted},
    }
    return res


async def get_payments(db: Session):

    query = db.query(models.Payments)

    payments_all = query.all()
    payments_all = (
        [new_data.to_dict() for new_data in payments_all]
        if payments_all
        else payments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"payments_all": payments_all},
    }
    return res


async def get_borrowers(db: Session):

    query = db.query(models.Borrowers)

    borrowers_all = query.all()
    borrowers_all = (
        [new_data.to_dict() for new_data in borrowers_all]
        if borrowers_all
        else borrowers_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"borrowers_all": borrowers_all},
    }
    return res


async def get_audit_logs(db: Session):

    query = db.query(models.AuditLogs)

    audit_logs_all = query.all()
    audit_logs_all = (
        [new_data.to_dict() for new_data in audit_logs_all]
        if audit_logs_all
        else audit_logs_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"audit_logs_all": audit_logs_all},
    }
    return res


async def get_applications(db: Session):

    query = db.query(models.Applications)

    applications_all = query.all()
    applications_all = (
        [new_data.to_dict() for new_data in applications_all]
        if applications_all
        else applications_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"applications_all": applications_all},
    }
    return res


async def post_allocations(db: Session, raw_data: schemas.PostAllocations):
    payment_id: int = raw_data.payment_id
    allocation_type: str = raw_data.allocation_type
    amount_allocated: float = raw_data.amount_allocated
    created_at: str = convert_to_datetime(raw_data.created_at)

    record_to_be_added = {
        "created_at": created_at,
        "payment_id": payment_id,
        "allocation_type": allocation_type,
        "amount_allocated": amount_allocated,
    }
    new_allocations = models.Allocations(**record_to_be_added)
    db.add(new_allocations)
    db.commit()
    db.refresh(new_allocations)
    allocations_inserted_record = new_allocations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"allocations_inserted_record": allocations_inserted_record},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_loans(db: Session):

    query = db.query(models.Loans)

    loans_all = query.all()
    loans_all = (
        [new_data.to_dict() for new_data in loans_all] if loans_all else loans_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"loans_all": loans_all},
    }
    return res


async def get_amortization_schedule(db: Session):

    query = db.query(models.AmortizationSchedule)

    amortization_schedule_all = query.all()
    amortization_schedule_all = (
        [new_data.to_dict() for new_data in amortization_schedule_all]
        if amortization_schedule_all
        else amortization_schedule_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amortization_schedule_all": amortization_schedule_all},
    }
    return res


async def delete_amortization_schedule_id(db: Session, id: int):

    query = db.query(models.AmortizationSchedule)
    query = query.filter(and_(models.AmortizationSchedule.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        amortization_schedule_deleted = record_to_delete.to_dict()
    else:
        amortization_schedule_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"amortization_schedule_deleted": amortization_schedule_deleted},
    }
    return res
