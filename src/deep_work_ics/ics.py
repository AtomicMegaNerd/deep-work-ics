from deep_work_ics.models.apppointment import Appointment
from deep_work_ics.models.config import Config


def create_ics_file(cfg: Config, appts: list[Appointment]) -> None:
    """
    This function writes a valid ICS file using the icalendar library to teh file
    specified in the config option. It makes use of our build_ics_string function
    which we use to make this much easier to test.
    """
    ics_string = build_ics_string(cfg, appts)
    write_ics_to_file(cfg, ics_string)


def build_ics_string(cfg: Config, appts: list[Appointment]) -> str:
    pass


def write_ics_to_file(cfg: Config, ics_string: str) -> None:
    """
    This function handles our I/O and writes the ics string to the specified outfile.
    """
    pass
