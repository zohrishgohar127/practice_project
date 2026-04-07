
from sqlalchemy.orm import declarative_base,relationship
from sqlalchemy import Column,Integer,String,Date,JSON,Boolean,Table,ForeignKey,DATE,DateTime,Text
from sqlalchemy.sql import func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.dialects.postgresql import UUID
import uuid
Base=declarative_base()


movie_actor=Table("movie_actor",Base.metadata,Column("movie_id",Integer,ForeignKey("movies.movie_id"),primary_key=True),
                  Column("actor_id",Integer,ForeignKey("actors.actor_id"),primary_key=True))
class SignUP(Base):
    __tablename__="signUp"
    sigup_id=Column(Integer,primary_key=True)
    user_name=Column(String,nullable=False,unique=True)
    email=Column(String,nullable=False,unique=True)
    password=Column(String,nullable=False)
    Date=Column(DATE,nullable=False)
    user_session=Column(Boolean,default=False,nullable=False)
    role=Column(String,nullable=False,default="user")

class Nationality(Base):
    __tablename__="nationality"
    nationality_id=Column(Integer,primary_key=True)
    country_name=Column(String,nullable=False)
    continent=Column(String,nullable=False)
    hemisphere=Column(String,nullable=False)
    
    actor=relationship("Actor",back_populates="nationality")

class Actor(Base):
    __tablename__="actors"
    actor_id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    age=Column(Integer,nullable=False)
    gender=Column(String,nullable=False)
    # nationality=Column(String,nullable=False)
    nationality_id=Column(Integer,ForeignKey("nationality.nationality_id"))
    
    nationality=relationship("Nationality",back_populates="actor")
    # movies=relationship("Movie",back_populates="actors")
    movies=relationship("Movie",secondary=movie_actor,back_populates="actors")
    
class ProductionHouse(Base):
    __tablename__="production_house"
    production_id=Column(Integer,primary_key=True)
    name=Column(String,nullable=False)
    detail=Column(String,nullable=False)
    country=Column(String,nullable=False)
    founded_year=Column(Integer,nullable=False)
    
    movies=relationship("Movie", back_populates="production")
    

class Movie(Base):
    __tablename__="movies"
    
    movie_id=Column(Integer,primary_key=True)
    title=Column(String,nullable=False)
    total_seats=Column(Integer,nullable=False)
    movie_revenue=Column(Integer,nullable=True)
    oscar_nominated=Column(Boolean)
    release_year=Column(Date,nullable=False)
    production_id=Column(Integer,ForeignKey("production_house.production_id"),nullable=False)
    
    # actor_id=Column(Integer,ForeignKey("actors.actor_id")) 
    # actors=relationship("Actor",back_populates="movies")
    
    actors=relationship("Actor", secondary=movie_actor,back_populates="movies")
    production=relationship("ProductionHouse",back_populates="movies")
    
    
    
class ChatSession(Base):
    __tablename__ = "chat_sessions"
    session_id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4, unique=True, nullable=False)
    # session_id = Column(Integer, primary_key=True)
    signup_id = Column(Integer, nullable=False)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    

class ChatMessage(Base):
    __tablename__ = "chat_messages"

    id = Column(Integer, primary_key=True)
    session_id = Column(UUID(as_uuid=True), ForeignKey("chat_sessions.session_id", ondelete="CASCADE"), nullable=False)
    # session_id = Column(Integer,ForeignKey("chat_sessions.session_id", ondelete="CASCADE"),nullable=False)
    # role = Column(String, nullable=False)  
    # content = Column(Text, nullable=False)
    mssg = Column(JSONB, nullable=False) 
    created_at = Column(DateTime(timezone=True), server_default=func.now())
