from sqlalchemy import Column, Integer, String, Text, DateTime, ForeignKey, Enum
from sqlalchemy.orm import relationship
from datetime import datetime
import enum
from app.db.base import Base

class MessageType(enum.Enum):
    TEXT = "text"
    VOICE = "voice"
    VIDEO_NOTE = "video_note"
    AUDIO = "audio"
    VIDEO = "video"

class ChatMessage(Base):
    __tablename__ = "chat_messages"
    
    id = Column(Integer, primary_key=True, index=True)
    message_id = Column(Integer, nullable=False)
    chat_id = Column(Integer, nullable=False)
    from_user_id = Column(Integer, nullable=False)
    text = Column(Text)
    message_type = Column(Enum(MessageType), default=MessageType.TEXT)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    media_files = relationship("MediaFile", back_populates="message")

class MediaFile(Base):
    __tablename__ = "media_files"
    
    id = Column(Integer, primary_key=True, index=True)
    message_id = Column(Integer, ForeignKey("chat_messages.id"))
    file_id = Column(String(255), nullable=False)
    file_type = Column(String(50), nullable=False)
    file_path = Column(String(512))
    duration = Column(Integer)
    file_size = Column(Integer)
    
    message = relationship("ChatMessage", back_populates="media_files")
    transcriptions = relationship("Transcription", back_populates="media_file")

class Transcription(Base):
    __tablename__ = "transcriptions"
    
    id = Column(Integer, primary_key=True, index=True)
    media_file_id = Column(Integer, ForeignKey("media_files.id"))
    text = Column(Text, nullable=False)
    language = Column(String(10))
    duration = Column(Float)
    created_at = Column(DateTime, default=datetime.utcnow)
    
    media_file = relationship("MediaFile", back_populates="transcriptions")