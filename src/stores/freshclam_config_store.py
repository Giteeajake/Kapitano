import os
from .paths_config import CLAMAV_DATABASE_DIR, CLAMAV_FRESHCLAM_CONFIG_PATH

DEFAULT_FRESHCLAM_CONFIG = {
    "DatabaseMirror": "database.clamav.net",
    "DatabaseDirectory": CLAMAV_DATABASE_DIR,
}


def __initialize_freshclam_config():
    if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
        __write_config(DEFAULT_FRESHCLAM_CONFIG)


def __read_config() -> dict:
    config = {}

    if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
        return config

    with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "r") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) == 2:
                key, value = parts
                config[key] = value

    return config


def __write_config(config: dict):
    with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "w") as f:
        for key, value in config.items():
            f.write(f"{key} {value}\n")


def load_freshclam_config():
    """
    Triggers initialization of the freshclam configuration file.

    Calling it ensures that the module is imported, which will automatically create
    the freshclam.conf file with default values if it does not already exist.
    """
    pass


def get_freshclam_config(key: str) -> str | None:
    config = __read_config()
    return config.get(key)


def set_freshclam_config(key: str, value: str):
    config = __read_config()
    config[key] = value
    __write_config(config)


def delete_freshclam_config_by_key(key: str):
    config = __read_config()
    if key in config:
        del config[key]
        __write_config(config)


def list_freshclam_keys() -> list:
    return list(__read_config().keys())


# Auto-create config on import
__initialize_freshclam_config()

