import os
import threading
from .paths_config import CLAMAV_FRESHCLAM_CONFIG_PATH
from .stores_config import DEFAULT_FRESHCLAM_CONFIG
from .flock import flock_shared, flock_exclusive
from .atomic_file import atomic_write_text_file

__config_cache: dict[str, str] | None = None
__config_lock = threading.RLock()


def __read_config() -> dict[str, str]:
    global __config_cache
    with __config_lock:
        if __config_cache is not None:
            return __config_cache.copy()  # prevent external mutation

        config = {}
        if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
            __write_config_atomic(DEFAULT_FRESHCLAM_CONFIG)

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
                            config[key] = value
        except OSError:
            raise

        __config_cache = config
        return config.copy()


def __write_config_atomic(config: dict[str, str]):
    lines = [f"{key} {value}\n" for key, value in config.items()]

    with __config_lock:
        with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "a+") as f:
            with flock_exclusive(f):
                atomic_write_text_file(CLAMAV_FRESHCLAM_CONFIG_PATH, lines)

        global __config_cache
        __config_cache = config.copy()


def __initialize_freshclam_config():
    if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
        __write_config_atomic(DEFAULT_FRESHCLAM_CONFIG)
        return

    config = __read_config()
    changed = False

    for key, value in DEFAULT_FRESHCLAM_CONFIG.items():
        if key not in config:
            config[key] = value
            changed = True

    for key in list(config.keys()):
        if key not in DEFAULT_FRESHCLAM_CONFIG:
            del config[key]
            changed = True

    if changed:
        __write_config_atomic(config)


def force_reload_freshclam_config():
    global __config_cache
    with __config_lock:
        __config_cache = None


def reset_freshclam_config():
    __write_config_atomic(DEFAULT_FRESHCLAM_CONFIG)


def get_freshclam_config(key: str) -> str | None:
    return __read_config().get(key)


def get_freshclam_config_int(key: str) -> int | None:
    value = get_freshclam_config(key)
    if value is not None:
        try:
            return int(value)
        except ValueError:
            return None
    return None


def get_freshclam_config_bool(key: str) -> bool | None:
    value = get_freshclam_config(key)
    if value is not None:
        return value.lower() in {"1", "true", "yes", "on"}
    return None


def set_freshclam_config(key: str, value: str):
    config = __read_config()
    config[key] = value
    __write_config_atomic(config)


def set_freshclam_config_int(key: str, value: int):
    set_freshclam_config(key, str(value))


def set_freshclam_config_bool(key: str, value: bool):
    set_freshclam_config(key, "true" if value else "false")


def delete_freshclam_config(key: str):
    config = __read_config()
    if key in config:
        del config[key]
        __write_config_atomic(config)


def list_freshclam_keys() -> list[str]:
    return list(__read_config().keys())


__initialize_freshclam_config()
