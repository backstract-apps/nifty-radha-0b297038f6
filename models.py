from sqlalchemy.ext.declarative import as_declarative, declared_attr
from sqlalchemy.orm import class_mapper
import uuid
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Column, Integer, String, Boolean, DateTime, Time, Float, Text, ForeignKey, JSON, Numeric, Date, \
    TIMESTAMP, UUID, LargeBinary, text, Interval
from sqlalchemy.types import Enum
from sqlalchemy.ext.declarative import declarative_base


@as_declarative()
class Base:
    id: int
    __name__: str

    # Auto-generate table name if not provided
    @declared_attr
    def __tablename__(cls):
        return cls.__name__.lower()

    # Generic to_dict() method
    def to_dict(self):
        """
        Converts the SQLAlchemy model instance to a dictionary, ensuring UUID fields are converted to strings.
        """
        result = {}
        for column in class_mapper(self.__class__).columns:
            value = getattr(self, column.key)
                # Handle UUID fields
            if isinstance(value, uuid.UUID):
                value = str(value)
            # Handle datetime fields
            elif isinstance(value, datetime):
                value = value.isoformat()  # Convert to ISO 8601 string
            # Handle Decimal fields
            elif isinstance(value, Decimal):
                value = float(value)

            result[column.key] = value
        return result




class Applications(Base):
    __tablename__ = "applications"

    application_id = Column(Integer, primary_key=True, autoincrement=True)
    job_id = Column(Integer, nullable=True)
    user_id = Column(Integer, nullable=True)
    resume = Column(String, nullable=True, autoincrement=True)
    status = Column(String, nullable=True, autoincrement=True)
    applied_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class Jobs(Base):
    __tablename__ = "jobs"

    job_id = Column(Integer, primary_key=True, autoincrement=True)
    company_id = Column(Integer, nullable=True)
    category_id = Column(Integer, nullable=True)
    title = Column(String, nullable=True, autoincrement=True)
    description = Column(Text, nullable=True, autoincrement=True)
    location = Column(String, nullable=True, autoincrement=True)
    salary = Column(String, nullable=True, autoincrement=True)
    job_type = Column(String, nullable=True, autoincrement=True)
    status = Column(String, nullable=True, autoincrement=True)
    posted_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class Companies(Base):
    __tablename__ = "companies"

    company_id = Column(Integer, primary_key=True, autoincrement=True)
    user_id = Column(Integer, nullable=True)
    company_name = Column(String, nullable=True, autoincrement=True)
    description = Column(Text, nullable=True, autoincrement=True)
    location = Column(String, nullable=True, autoincrement=True)
    website = Column(String, nullable=True, autoincrement=True)


class Users(Base):
    __tablename__ = "users"

    user_id = Column(Integer, primary_key=True, autoincrement=True)
    name = Column(String, nullable=True, autoincrement=True)
    email = Column(String, nullable=True, autoincrement=True)
    password = Column(String, nullable=True, autoincrement=True)
    role = Column(String, nullable=True, autoincrement=True)
    status = Column(String, nullable=True, autoincrement=True)
    created_at = Column(DateTime, nullable=True, autoincrement=True, server_default=text("now()"))


class Categories(Base):
    __tablename__ = "categories"

    category_id = Column(Integer, primary_key=True, autoincrement=True)
    category_name = Column(String, nullable=True, autoincrement=True)


class MaysonRequestLogger(Base):
    __tablename__ = "mayson_request_logger"

    id = Column(Integer, primary_key=True, autoincrement=True)
    ts_utc = Column(DateTime, autoincrement=True, server_default=text("now()"))
    method = Column(Text, nullable=True, autoincrement=True)
    path = Column(Text, nullable=True, autoincrement=True)
    status_code = Column(Integer, nullable=True)
    duration_ms = Column(Float, nullable=True, autoincrement=True)
    client_ip = Column(Text, nullable=True, autoincrement=True)
    user_agent = Column(Text, nullable=True, autoincrement=True)
    content_length = Column(Integer, nullable=True)
    query_params = Column(Text, nullable=True, autoincrement=True)
    style = Column(Text, nullable=True, autoincrement=True)
    message = Column(Text, nullable=True, autoincrement=True)


