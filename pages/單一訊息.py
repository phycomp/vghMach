# channels.py
from abc import ABC, abstractmethod
from pydantic import BaseModel

class UnifiedMessage(BaseModel):
    platform: str
    user_id: str
    message: str
    timestamp: datetime
    raw_data: dict

class ChannelAdapter(ABC):
    @abstractmethod
    def receive(self, raw_data) -> UnifiedMessage:
        pass
    
    @abstractmethod
    def send(self, message: UnifiedMessage):
        pass

class LineAdapter(ChannelAdapter):
    def receive(self, raw_event):
        return UnifiedMessage(
            platform="LINE",
            user_id=raw_event.source.user_id,
            message=raw_event.message.text,
            timestamp=datetime.fromtimestamp(raw_event.timestamp / 1000),
            raw_data=raw_event
        )
    
    def send(self, message):
        # 调用LINE API发送消息
        pass

class WhatsAppAdapter(ChannelAdapter):
    def receive(self, raw_data):
        # 解析WhatsApp Webhook数据
        return UnifiedMessage(...)
    
    def send(self, message):
        # 调用WhatsApp API
        pass
