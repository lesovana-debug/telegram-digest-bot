from typing import List, Dict, Any, Optional
from sqlalchemy import select, desc
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta
from app.db.chat_models import ChatMessage, MediaFile, Transcription

class ChatMessageRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, message_data: Dict[str, Any]) -> ChatMessage:
        message = ChatMessage(**message_data)
        self.session.add(message)
        await self.session.commit()
        await self.session.refresh(message)
        return message

    async def get_messages_since(
        self, 
        chat_id: int, 
        since: datetime
    ) -> List[Dict[str, Any]]:
        result = await self.session.execute(
            select(ChatMessage)
            .where(ChatMessage.chat_id == chat_id)
            .where(ChatMessage.created_at >= since)
            .order_by(ChatMessage.created_at)
        )
        messages = result.scalars().all()
        return [msg.__dict__ for msg in messages]

class MediaFileRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, file_data: Dict[str, Any]) -> MediaFile:
        file = MediaFile(**file_data)
        self.session.add(file)
        await self.session.commit()
        await self.session.refresh(file)
        return file

class TranscriptionRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, transcription_data: Dict[str, Any]) -> Transcription:
        transcription = Transcription(**transcription_data)
        self.session.add(transcription)
        await self.session.commit()
        await self.session.refresh(transcription)
        return transcription