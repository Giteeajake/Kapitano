import os
import threading
from typing import List, Tuple

from .flock import flock_shared, flock_exclusive
from .atomic_file import atomic_write_text_file
from .preferences_store import get_preference_bool

from .paths_config import CLAMAV_FRESHCLAM_CONFIG_PATH, CLAMAV_DATABASE_DIR
from .stores_config import DEFAULT_FRESHCLAM_CONFIG, FRESHCLAM_DATABASE_MAP

__config_reference: List[Tuple[str, str]] | None = (
    None  # merged base + enabled optional DBs
)
__config_cache: List[Tuple[str, str]] | None = None  # actual on-disk config cache
__config_lock = threading.RLock()


def __build_reference_config() -> List[Tuple[str, str]]:
    config = list(DEFAULT_FRESHCLAM_CONFIG)

    for pref_key, db_list in FRESHCLAM_DATABASE_MAP.items():
        if get_preference_bool("freshclam", pref_key):
            config.extend(db_list)

    return config


def __read_config() -> List[Tuple[str, str]]:
    global __config_cache
    with __config_lock:
        if __config_cache is not None:
            return __config_cache.copy()

        config: List[Tuple[str, str]] = []

        if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
            # on first run, write reference config to disk
            __write_config_atomic(__config_reference)
            __config_cache = __config_reference
            return __config_cache.copy()

        try:
            with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "r", encoding="utf-8") as f:
                with flock_shared(f):
                    for line in f:
                        line = line.strip()
                        if not line or line.startswith("#"):
                            continue
                        parts = line.split(None, 1)
                        if len(parts) == 2:
                            key, value = parts
                            config.append((key, value))
        except OSError:
            raise

        __config_cache = config
        return config.copy()


def __write_config_atomic(config: List[Tuple[str, str]]):
    lines = [f"{key} {value}\n" for key, value in config]

    with __config_lock:
        # write with exclusive lock to avoid race
        with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "w") as f:
            with flock_exclusive(f):
                atomic_write_text_file(CLAMAV_FRESHCLAM_CONFIG_PATH, lines)

        global __config_cache
        __config_cache = config.copy()


def initialize_freshclam_config():
    global __config_reference, __config_cache

    with __config_lock:
        __config_reference = __build_reference_config()

        if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
            __write_config_atomic(__config_reference)
            return

        current_config = set(__read_config())
        reference_set = set(__config_reference)

        if current_config != reference_set:
            __write_config_atomic(__config_reference)


def force_reload_freshclam_config():
    global __config_cache
    with __config_lock:
        __config_cache = None


def sync_freshclam_config():
    global __config_reference
    with __config_lock:
        __config_reference = __build_reference_config()
        __write_config_atomic(__config_reference)


def get_freshclam_config(key: str) -> List[str]:
    return [v for k, v in __read_config() if k == key]


def get_freshclam_config_int(key: str) -> List[int]:
    values = []
    for v in get_freshclam_config(key):
        try:
            values.append(int(v))
        except ValueError:
            continue
    return values


def get_freshclam_config_bool(key: str) -> List[bool]:
    truthy = {"1", "true", "yes", "on"}
    return [v.lower() in truthy for v in get_freshclam_config(key)]


def set_freshclam_config(key: str, value: str):
    config = [entry for entry in __read_config() if entry[0] != key]
    config.append((key, value))
    __write_config_atomic(config)


def set_freshclam_config_int(key: str, value: int):
    set_freshclam_config(key, str(value))


def set_freshclam_config_bool(key: str, value: bool):
    set_freshclam_config(key, "true" if value else "false")


def delete_freshclam_config(key: str):
    config = [entry for entry in __read_config() if entry[0] != key]
    __write_config_atomic(config)


def list_freshclam_keys() -> List[str]:
    return list({k for k, _ in __read_config()})


# initialize on module import
initialize_freshclam_config()
