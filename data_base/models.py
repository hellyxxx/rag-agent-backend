from datetime import datetime
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Message(Base):
    __tablename__ = 'messages'

    id = Column(type_=Integer, primary_key=True)
    role = Column(type_=String, nullable=False)
    content = Column(type_=String, nullable=False)
    created_at = Column(type_=Integer, default=datetime.now)

    def to_dict(self):
        return {
            "role": self.role,
            "content": self.content
        }