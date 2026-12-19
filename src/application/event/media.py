from dataclasses import dataclass

from src.application.ports.media_storage.metadata import MediaUpload


@dataclass(
    frozen=True,
    slots=True,
    kw_only=True,
)
class MediaStored:
    upload: MediaUpload
