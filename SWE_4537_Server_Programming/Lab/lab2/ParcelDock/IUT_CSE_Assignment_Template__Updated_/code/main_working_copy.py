from contextlib import asynccontextmanager
from fastapi import FastAPI, Depends, HTTPException
from sqlmodel import Session, select
from database import create_db_and_tables, get_session
from models import User, Parcel#, ParcelEvent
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

@app.post("/parcels", response_model = ParcelCreate)
def create_parcel(data: ParcelCreate, session: Session = Depends(get_session)):
    parcel = Parcel(recipient_id = User)