from datetime import date, timedelta

from sqlalchemy import or_
from sqlalchemy.orm import Session

from models import Contact
from schemas import ContactCreate, ContactUpdate


def get_contacts(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    first_name: str | None = None,
    last_name: str | None = None,
    email: str | None = None,
):
    query = db.query(Contact)

    filters = []

    if first_name:
        filters.append(Contact.first_name.ilike(f"%{first_name}%"))

    if last_name:
        filters.append(Contact.last_name.ilike(f"%{last_name}%"))

    if email:
        filters.append(Contact.email.ilike(f"%{email}%"))

    if filters:
        query = query.filter(or_(*filters))

    return query.offset(skip).limit(limit).all()


def get_contact(db: Session, contact_id: int):
    return db.query(Contact).filter(Contact.id == contact_id).first()


def get_contact_by_email(db: Session, email: str):
    return db.query(Contact).filter(Contact.email == email).first()


def create_contact(db: Session, contact: ContactCreate):
    db_contact = Contact(**contact.model_dump())
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


def update_contact(db: Session, contact_id: int, contact: ContactUpdate):
    db_contact = get_contact(db, contact_id)

    if db_contact is None:
        return None

    for key, value in contact.model_dump().items():
        setattr(db_contact, key, value)

    db.commit()
    db.refresh(db_contact)
    return db_contact


def delete_contact(db: Session, contact_id: int):
    db_contact = get_contact(db, contact_id)

    if db_contact is None:
        return None

    db.delete(db_contact)
    db.commit()
    return db_contact


def get_upcoming_birthdays(db: Session):
    today = date.today()
    end_date = today + timedelta(days=7)

    contacts = db.query(Contact).all()
    result = []

    for contact in contacts:
        birthday_this_year = contact.birthday.replace(year=today.year)

        if birthday_this_year < today:
            birthday_this_year = birthday_this_year.replace(year=today.year + 1)

        if today <= birthday_this_year <= end_date:
            result.append(contact)

    return result