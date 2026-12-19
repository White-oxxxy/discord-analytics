from abc import ABC, abstractmethod
from dataclasses import dataclass

from src.application.event.media import MediaStored
from src.domain.event.base import DomainEvent

type PublishedEvent = DomainEvent | MediaStored


@dataclass
class EventBus(ABC):
    @abstractmethod
    async def publish(self, event: PublishedEvent) -> None: ...
