from contextlib import asynccontextmanager
from datetime import datetime, timezone
import os
from pydantic import BaseModel
from typing_extensions import Annotated
from fastapi import APIRouter, Depends, FastAPI, HTTPException, Response
from typing import Generic, TypeVar

from sqlmodel import Field, SQLModel, Session, create_engine, select

class Campaign(SQLModel, table=True):
    campaign_id: int | None = Field(default=None, primary_key=True)
    name: str = Field(index=True)
    due_date: datetime | None = Field(default=None, index=True)
    created_at: datetime = Field(default_factory = lambda: datetime.now(timezone.utc), nullable = True, index= True)

class CampaignCreate(SQLModel):
    name: str
    due_date: datetime | None = None

class CampaignUpdate(SQLModel):
    name: str | None = None
    due_date: datetime | None = None

database_url = os.getenv("DATABASE_URL")
if not database_url:
    sqlite_file_name = os.getenv("SQLITE_FILE_NAME", "database.db")
    database_url = f"sqlite:///{sqlite_file_name}"

connect_args = {"check_same_thread": False} if database_url.startswith("sqlite") else {}
engine = create_engine(database_url, connect_args=connect_args)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)
    
def get_session():
    with Session(engine) as session:
        yield session

SessionDep = Annotated[Session, Depends(get_session)]

@asynccontextmanager
async def lifespan(app: FastAPI):
    create_db_and_tables()
    with Session(engine) as session:
        if not session.exec(select(Campaign)).first():
            session.add_all([
               Campaign(name="Summer Launch", due_date=datetime.now(timezone.utc)), 
               Campaign(name="Black Friday", due_date=datetime.now(timezone.utc))
            ])
            session.commit()
    yield

app = FastAPI(lifespan=lifespan)
router = APIRouter(prefix="/api/v1")

@router.get("/")
async def root():
    return {"message": "Hello World"}

T = TypeVar("T")

class ApiResponse(BaseModel, Generic[T]):
    data: T

@router.get("/campaigns", response_model=ApiResponse[list[Campaign]])
async def read_campaigns(session: SessionDep):
    data = session.exec(select(Campaign)).all()
    return {"data": data}


@router.get("/campaigns/{id}", response_model=ApiResponse[Campaign])
async def read_campaign(id: int, session: SessionDep):
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    return { "data": data }

@router.post("/campaigns", status_code=201, response_model=ApiResponse[Campaign])
async def create_campaign(campaign: CampaignCreate, session: SessionDep):
    db_campaign = Campaign.model_validate(campaign)
    session.add(db_campaign)
    session.commit()
    session.refresh(db_campaign)
    return {"data": db_campaign}

@router.patch("/campaigns/{id}", response_model=ApiResponse[Campaign])
async def update_campaign(id: int, campaign: CampaignUpdate, session: SessionDep):
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    for key, value in campaign.model_dump(exclude_unset=True).items():
        setattr(data, key, value)
    session.add(data)
    session.commit()
    session.refresh(data)
    return {"data": data}

@router.delete("/campaigns/{id}", status_code=204)
async def delete_campaign(id: int, session: SessionDep):
    data = session.get(Campaign, id)
    if not data:
        raise HTTPException(status_code=404, detail="Campaign not found")
    session.delete(data)
    session.commit()
    return Response(status_code=204)

app.include_router(router)
