from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship, backref, Session
from sqlalchemy.types import Integer
from sqlalchemy import ForeignKey
from sqlalchemy.engine import create_engine
from typing import List
from os import path


class Base(DeclarativeBase):
    id: Mapped[int] = mapped_column(primary_key=True)


class User(Base):
    __tablename__ = "users"
    user_id: Mapped[int] = mapped_column(unique=True)
    phone_number: Mapped[str] = mapped_column(unique=True, nullable=True, default=None)
    balance: Mapped[int] = mapped_column(default=0)
    referral_active: Mapped[bool] = mapped_column(nullable=True, default=None)
    invited_by: Mapped[int] = mapped_column(Integer, ForeignKey("users.user_id"), nullable=True, default=None)
    referrals: Mapped[List["User"]] = relationship('User', remote_side='User.user_id', backref=backref('user_referrals'))
    

engine = create_engine(
    "sqlite:///database.db",
    echo=False,
    connect_args={'check_same_thread': False, 'timeout': 30}
)

if not path.exists(r'database.db'):
    Base.metadata.create_all(bind=engine)
