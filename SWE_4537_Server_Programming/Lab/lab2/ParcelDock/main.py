from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException, Path
from sqlmodel import Session, select
from database import create_db_and_tables, get_session
from datetime import datetime, timezone
from models import User, Parcel, ParcelEvent
from schemas import UserCreate, ParcelCreate, StatusUpdate, MAX_ID
from sqlalchemy.exc import IntegrityError
from typing import Annotated

ParcelId = Annotated[int, Path(ge=1, le=MAX_ID)]

# The only allowed move from each status
NEXT_STATUS = {
    "registered": "in_transit",
    "in_transit": "ready",
    "ready": "collected",
}

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

@app.get("/parcels", response_model=list[Parcel])
def list_parcels(status: str | None = None,
                 session: Session = Depends(get_session)):
    query = select(Parcel)
    if status is not None:
        query = query.where(Parcel.status == status)
    return session.exec(query.order_by(Parcel.id)).all()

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
def get_parcel(parcel_id: ParcelId, session: Session = Depends(get_session)):
    parcel = session.get(Parcel, parcel_id)
    if parcel is None:
        raise HTTPException(404, "Parcel not found")
    return parcel


@app.put("/parcels/{parcel_id}", response_model=Parcel)
def update_parcel(parcel_id: ParcelId, data: ParcelCreate,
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
def delete_parcel(parcel_id: ParcelId, session: Session = Depends(get_session)):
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


@app.post("/parcels/{parcel_id}/status", response_model=Parcel)
def update_status(parcel_id: ParcelId, data: StatusUpdate,
                  session: Session = Depends(get_session)):
    # Lock the row so two requests cannot apply the same transition
    parcel = session.get(Parcel, parcel_id, with_for_update=True)
    if parcel is None:
        raise HTTPException(404, "Parcel not found")
    if session.get(User, data.actor_id) is None:
        raise HTTPException(404, "Actor not found")
    if NEXT_STATUS.get(parcel.status) != data.status:
        raise HTTPException(
            409, f"Cannot change status from {parcel.status} to {data.status}")

    note = data.note.strip() or f"Status changed from {parcel.status} to {data.status}"
    parcel.status = data.status
    parcel.updated_at = datetime.now(timezone.utc)
    event = ParcelEvent(parcel_id=parcel.id, actor_id=data.actor_id,
                        event_type=data.status, note=note)
    session.add(parcel)
    session.add(event)
    session.commit()  # one transaction: both are saved or neither is
    session.refresh(parcel)
    return parcel


@app.get("/parcels/{parcel_id}/events", response_model=list[ParcelEvent])
def list_events(parcel_id: ParcelId, session: Session = Depends(get_session)):
    if session.get(Parcel, parcel_id) is None:
        raise HTTPException(404, "Parcel not found")
    return session.exec(
        select(ParcelEvent)
        .where(ParcelEvent.parcel_id == parcel_id)
        .order_by(ParcelEvent.created_at, ParcelEvent.id)
    ).all()
