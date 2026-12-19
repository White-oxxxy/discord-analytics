from dataclasses import dataclass
from uuid import UUID

from src.application.command.base import BaseCommand
from src.application.ports.media_storage.metadata import MediaUpload


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class StoreMessageMediaCommand(BaseCommand):
    observation_id: UUID
    upload: MediaUpload
