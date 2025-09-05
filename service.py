from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def post_students(db: Session, raw_data: schemas.PostStudents):
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    personal_data: str = raw_data.personal_data

    record_to_be_added = {
        "name": name,
        "contact_info": contact_info,
        "personal_data": personal_data,
    }
    new_students = models.Students(**record_to_be_added)
    db.add(new_students)
    db.commit()
    db.refresh(new_students)
    students_inserted_record = new_students.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_inserted_record": students_inserted_record},
    }
    return res


async def delete_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        students_deleted = record_to_delete.to_dict()
    else:
        students_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_deleted": students_deleted},
    }
    return res


async def put_students_student_id(db: Session, raw_data: schemas.PutStudentsStudentId):
    student_id: int = raw_data.student_id
    name: str = raw_data.name
    contact_info: str = raw_data.contact_info
    personal_data: str = raw_data.personal_data

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))
    students_edited_record = query.first()

    if students_edited_record:
        for key, value in {
            "name": name,
            "student_id": student_id,
            "contact_info": contact_info,
            "personal_data": personal_data,
        }.items():
            setattr(students_edited_record, key, value)

        db.commit()
        db.refresh(students_edited_record)

        students_edited_record = (
            students_edited_record.to_dict()
            if hasattr(students_edited_record, "to_dict")
            else vars(students_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_edited_record": students_edited_record},
    }
    return res


async def get_students(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def get_students_student_id(db: Session, student_id: int):

    query = db.query(models.Students)
    query = query.filter(and_(models.Students.student_id == student_id))

    students_one = query.first()

    students_one = (
        (
            students_one.to_dict()
            if hasattr(students_one, "to_dict")
            else vars(students_one)
        )
        if students_one
        else students_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_one": students_one},
    }
    return res


async def get_applications_application_id(db: Session, application_id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))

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
    student_id: int = raw_data.student_id
    submission_date: str = raw_data.submission_date
    program: str = raw_data.program
    status: str = raw_data.status
    details: str = raw_data.details

    record_to_be_added = {
        "status": status,
        "details": details,
        "program": program,
        "student_id": student_id,
        "submission_date": submission_date,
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


async def delete_applications_application_id(db: Session, application_id: int):

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))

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


async def put_applications_application_id(
    db: Session, raw_data: schemas.PutApplicationsApplicationId
):
    application_id: int = raw_data.application_id
    student_id: int = raw_data.student_id
    submission_date: str = raw_data.submission_date
    program: str = raw_data.program
    status: str = raw_data.status
    details: str = raw_data.details

    query = db.query(models.Applications)
    query = query.filter(and_(models.Applications.application_id == application_id))
    applications_edited_record = query.first()

    if applications_edited_record:
        for key, value in {
            "status": status,
            "details": details,
            "program": program,
            "student_id": student_id,
            "application_id": application_id,
            "submission_date": submission_date,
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


async def get_students_copy(db: Session):

    query = db.query(models.Students)

    students_all = query.all()
    students_all = (
        [new_data.to_dict() for new_data in students_all]
        if students_all
        else students_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"students_all": students_all},
    }
    return res


async def post_user(db: Session, raw_data: schemas.PostUser):
    name: str = raw_data.name
    address: str = raw_data.address
    phone: str = raw_data.phone

    record_to_be_added = {"name": name, "phone": phone, "address": address}
    new_user = models.User(**record_to_be_added)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    add_a_record = new_user.to_dict()

    bmjk = aliased(models.User)
    query = db.query(models.User, bmjk)

    query = query.join(bmjk, and_(models.User.name == bmjk.name))

    ghjhkj = query.first()

    if ghjhkj:
        s1, s2 = ghjhkj
        ghjhkj = {
            "ghjhkj_1": s1.to_dict() if hasattr(s1, "to_dict") else vars(s1),
            "ghjhkj_2": s2.to_dict() if hasattr(s2, "to_dict") else vars(s2),
        }

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "data": {"add_a_record": add_a_record},
        "databcvb": {"vbvc": ghjhkj},
    }
    return res
