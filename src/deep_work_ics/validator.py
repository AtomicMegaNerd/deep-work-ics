from deep_work_ics.models.apppointment import Appointment
from deep_work_ics.models.config import Config


def validate_candidate_blocks(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    """
    This method ensures that the candidate_blocks do not conflict with the
    existing_appts and follow all of the rules.
    """

    validators: list[ValidationFunction] = [
        validate_no_conflicts,
        validate_work_start,
        validate_work_end,
        validate_max_blocks,
        validate_gaps,
    ]
    return all(validators)


type ValidationFunction = callable[[Config, list[Appointment], list[Appointment]], bool]


def validate_no_conflicts(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    pass


def validate_work_start(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    pass


def validate_work_end(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    pass


def validate_max_blocks(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    pass


def validate_gaps(
    cfg: Config, existing_appts: list[Appointment], candidate_blocks: list[Appointment]
) -> bool:
    pass
