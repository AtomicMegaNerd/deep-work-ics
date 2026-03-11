from datetime import datetime, tzinfo
from pydantic import BaseModel, Field

CONFIG_FILE = "conf/config.toml"


class Config(BaseModel):
    """
    This file is our config loaded from our config file and from the command line flags.
    """

    now: datetime = Field(description="The current date and time")
    tz: tzinfo = Field(description="The timezone to use for all datetime objects")
    debug: bool = Field(description="Whether to enable debug logging")

    def from_toml(self, debug: bool) -> "Config":
        """
        This function loads our config from a toml file. We use the pydantic library to
        make this much easier to test and to validate our config file. The location
        of the conf file is always CONFIG_FILE.
        """

        # Replace this line with loading from toml
        cfg: Config = Config()

        # Tell the config object when now is :-)
        cfg.now = datetime.now()

        return cfg

    def _configure_logging(self) -> None:
        """
        Ths function configures our logger based on the debug command line flag.
        We want to log to stdout.
        """
        pass
