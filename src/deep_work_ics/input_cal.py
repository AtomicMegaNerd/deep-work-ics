from deep_work_ics.models.apppointment import Appointment
from deep_work_ics.models.config import Config


def get_appointments_from_input_calendar(cfg: Config) -> list[Appointment]:
    """
    Returns a list of Appointment objects for all events (including recurrences)
    on cfg.now.date() from the ICS file at cfg.input_calendar.

    - Parse the ICS file. Can we use data types from icalendar?
    - Transform the parsed ICS file into a list[Appointment]
    """
    pass


def parse_ics_file(ics_data: str):

    NotImplementedError(
        "This function should parse the ICS file and return the events."
        "You can use the icalevents library for this."
    )
