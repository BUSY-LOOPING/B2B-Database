from sqlalchemy import Column, Integer, String, Date, ForeignKey, Numeric
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class Employee(Base):
    __tablename__ = 'employee'

    id = Column(Integer, primary_key=True)
    first_name = Column(String(50))
    last_name = Column(String(50))
    gender = Column(String(50))
    email = Column(String(50))
    date_started = Column(Date)

    position_id = Column(Integer, ForeignKey('position.id'))
    top_size_id = Column(Integer, ForeignKey('top_size.id'))
    department_id = Column(Integer, ForeignKey('department.id'))
    region = Column(String(50))

    position = relationship('Position')
    top_size = relationship('TopSize')
    department = relationship('Department')

class Position(Base):
    __tablename__ = 'position'

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True)

class Department(Base):
    __tablename__ = 'department'

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True)

class TopSize(Base):
    __tablename__ = 'top_size'

    id = Column(Integer, primary_key=True)
    label = Column(String(10), unique=True)
