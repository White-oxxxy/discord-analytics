import logging
from dataclasses import dataclass
from typing import override

from src.application.command.voice.reconcile_voice_state.command import (
    ReconcileVoiceStateCommand,
)
from src.application.command.voice.reconcile_voice_state.exception import (
    InvalidObservationException,
)
from src.application.command.voice.state import VoiceStateHandler
from src.application.command.voice.validator import validate_voice

logger = logging.getLogger(__name__)


@dataclass(
    slots=True,
    kw_only=True,
)
class ReconcileVoiceStateCommandHandler(
    VoiceStateHandler[ReconcileVoiceStateCommand],
):
    @override
    async def handle(self, command: ReconcileVoiceStateCommand) -> None:
        log_context = self._log_context(
            logger,
            command,
            user_discord_id=command.user_id,
            channel_discord_id=command.channel_id,
        )

        with log_context:
            validate_voice(command, InvalidObservationException)

            log_context.unchanged = not await self._observe_state(
                command,
                snapshot=True,
            )
