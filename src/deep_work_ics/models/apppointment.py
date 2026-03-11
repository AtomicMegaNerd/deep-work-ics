from datetime import datetime
from pydantic import BaseModel, Field


class Appointment(BaseModel):
    """
    This pydantic model has all of the data we need to read existing blocks and
    create new ones. These datetime objects should be timezone aware based on the
    tzinfo in the config object.
    """

    start: datetime = Field(description="The start time of the appointment")
    end: datetime = Field(description="The end time of the appointment")
