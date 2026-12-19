from src.application.command.validator import valid_id, validate_observation
from src.application.command.voice.exception import CommandHandlerVoiceException
from src.application.command.voice.interrupt_voice_observation.command import (
    InterruptVoiceObservationCommand,
)
from src.application.command.voice.observe_voice_state.command import (
    ObserveVoiceStateCommand,
)
from src.application.command.voice.reconcile_voice_state.command import (
    ReconcileVoiceStateCommand,
)
from src.domain.values.voice.base import VoiceFlagsValue

type VoiceCommand = (
    ObserveVoiceStateCommand
    | ReconcileVoiceStateCommand
    | InterruptVoiceObservationCommand
)


def validate_voice(
    command: VoiceCommand,
    error: type[CommandHandlerVoiceException],
) -> None:
    validate_observation(command, error, command.user_id)

    source = (
        "reconciliation"
        if isinstance(command, ReconcileVoiceStateCommand)
        else "gateway"
    )

    if command.source != source:
        raise error()

    if isinstance(command, InterruptVoiceObservationCommand):
        return

    if command.channel_id is not None and (
        not valid_id(command.channel_id) or command.flags is None
    ):
        raise error()

    if command.flags is not None and not isinstance(command.flags, VoiceFlagsValue):
        raise error()
