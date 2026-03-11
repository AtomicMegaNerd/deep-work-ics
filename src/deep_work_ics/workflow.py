from deep_work_ics.blocks import build_block_list
from deep_work_ics.ics import create_ics_file
from deep_work_ics.input_cal import get_appointments_from_input_calendar
from deep_work_ics.models import Config


def run_workflow(cfg: Config):
    """
    This class runs our whole workflow (see AGENTS.md)
    """

    existing_appts = get_appointments_from_input_calendar(cfg)

    deep_work_blocks = build_block_list(cfg, existing_appts)

    create_ics_file(cfg, deep_work_blocks)
