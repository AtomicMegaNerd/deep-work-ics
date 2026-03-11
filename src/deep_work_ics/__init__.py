import argparse


from deep_work_ics.models.config import Config
from deep_work_ics.workflow import run_workflow


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--debug", action="store_true", help="Enable debug logging")
    args = parser.parse_args()

    cfg = Config.from_toml(args.debug)

    run_workflow(cfg)


if __name__ == "__main__":
    main()
