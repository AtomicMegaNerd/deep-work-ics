from deep_work_ics.models.apppointment import Appointment
from deep_work_ics.models.config import Config


def build_block_list(
    cfg: Config, existing_appts: list[Appointment]
) -> list[Appointment]:
    """
    This function builds a list of candidate deep work blocks based on the rules
    defined in our config file and the existing appointments we have to work around.
    """
    pass
