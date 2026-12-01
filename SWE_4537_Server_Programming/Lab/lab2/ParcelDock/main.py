from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from database import create_db_and_tables, get_session
from datetime import datetime, timezone
from models import User, Parcel, ParcelEvent
from schemas import UserCreate, ParcelCreate
from sqlalchemy.exc import IntegrityError

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/parcels", response_model=list[Parcel])
def list_parcels(session: Session = Depends(get_session)):
    return session.exec(select(Parcel)).all()

@app.post("/users", response_model=User, status_code=201)
def create_user(data: UserCreate, session: Session = Depends(get_session)):
    user = User(name=data.name, email=data.email)
    session.add(user)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(status_code=409, detail="Email already registered")
    session.refresh(user)
    return user


def validate_parcel_body(data: ParcelCreate, session: Session):
    if not (data.tracking_number.strip() and data.courier.strip()
            and data.description.strip()):
        raise HTTPException(400, "Required fields cannot be blank")
    if session.get(User, data.recipient_id) is None:
        raise HTTPException(404, "Recipient not found")


@app.post("/parcels", response_model=Parcel, status_code=201)
def create_parcel(data: ParcelCreate, session: Session = Depends(get_session)):
    validate_parcel_body(data, session)
    if session.exec(select(Parcel).where(
            Parcel.tracking_number == data.tracking_number)).first():
        raise HTTPException(409, "Tracking number already exists")
    parcel = Parcel(**data.model_dump(), status="registered")
    session.add(parcel)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "Tracking number already exists")
    session.refresh(parcel)
    return parcel


@app.get("/parcels/{parcel_id}", response_model=Parcel)
def get_parcel(parcel_id: int, session: Session = Depends(get_session)):
    parcel = session.get(Parcel, parcel_id)
    if parcel is None:
        raise HTTPException(404, "Parcel not found")
    return parcel


@app.put("/parcels/{parcel_id}", response_model=Parcel)
def update_parcel(parcel_id: int, data: ParcelCreate,
                  session: Session = Depends(get_session)):
    parcel = session.get(Parcel, parcel_id)
    if parcel is None:
        raise HTTPException(404, "Parcel not found")
    validate_parcel_body(data, session)
    other = session.exec(select(Parcel).where(
        Parcel.tracking_number == data.tracking_number,
        Parcel.id != parcel_id)).first()
    if other:
        raise HTTPException(409, "Tracking number already exists")
    parcel.tracking_number = data.tracking_number
    parcel.courier = data.courier
    parcel.description = data.description
    parcel.recipient_id = data.recipient_id
    parcel.updated_at = datetime.now(timezone.utc)
    session.add(parcel)
    try:
        session.commit()
    except IntegrityError:
        session.rollback()
        raise HTTPException(409, "Tracking number already exists")
    session.refresh(parcel)
    return parcel


@app.delete("/parcels/{parcel_id}")
def delete_parcel(parcel_id: int, session: Session = Depends(get_session)):
    parcel = session.get(Parcel, parcel_id)
    if parcel is None:
        raise HTTPException(404, "Parcel not found")
    if parcel.status == "collected":
        raise HTTPException(409, "Collected parcels cannot be deleted")
    if session.exec(select(ParcelEvent).where(
            ParcelEvent.parcel_id == parcel_id)).first():
        raise HTTPException(409, "Parcel has history and cannot be deleted")
    session.delete(parcel)
    session.commit()
    return {"message": "Parcel deleted"}
