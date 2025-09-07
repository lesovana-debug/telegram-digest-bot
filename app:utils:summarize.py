from typing import List, Dict, Any
from datetime import datetime
import random

def generate_daily_digest(
    messages: List[Dict[str, Any]],
    media_files: List[Dict[str, Any]],
    target_username: str = "vlad311"
) -> str:
    if not messages and not media_files:
        return f"@{target_username}\n\nЗа сегодня тихо."
    
    # Собираем все сообщения
    message_texts = [msg.get('text', '') for msg in messages if msg.get('text')]
    
    # Добавляем расшифровки голосовых
    for media in media_files:
        if media.get('transcriptions'):
            message_texts.append(media['transcriptions'][0].get('text', ''))
    
    # Объединяем все тексты
    all_text = "\n".join(message_texts)
    
    return f"Опять не прочитал чат, @{target_username}? Соси огрызки\n\n{all_text}"