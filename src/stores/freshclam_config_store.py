import os
import tempfile
import shutil
import threading
import fcntl
from contextlib import contextmanager
from .paths_config import CLAMAV_FRESHCLAM_CONFIG_PATH
from .stores_config import DEFAULT_FRESHCLAM_CONFIG

__config_cache: dict[str, str] | None = None
__config_lock = threading.RLock()


@contextmanager
def flock_shared(file_obj):
    fcntl.flock(file_obj.fileno(), fcntl.LOCK_SH)
    try:
        yield
    finally:
        fcntl.flock(file_obj.fileno(), fcntl.LOCK_UN)


@contextmanager
def flock_exclusive(file_obj):
    fcntl.flock(file_obj.fileno(), fcntl.LOCK_EX)
    try:
        yield
    finally:
        fcntl.flock(file_obj.fileno(), fcntl.LOCK_UN)


def __write_config_atomic(config: dict[str, str]):
    dir_name = os.path.dirname(CLAMAV_FRESHCLAM_CONFIG_PATH)
    with tempfile.NamedTemporaryFile(
        "w", dir=dir_name, delete=False, encoding="utf-8"
    ) as tmpfile:
        for key, value in config.items():
            tmpfile.write(f"{key} {value}\n")
        temp_path = tmpfile.name

    with open(CLAMAV_FRESHCLAM_CONFIG_PATH, "a+"):
        with flock_exclusive(open(CLAMAV_FRESHCLAM_CONFIG_PATH, "a+")):
            shutil.move(temp_path, CLAMAV_FRESHCLAM_CONFIG_PATH)


def __read_config() -> dict[str, str]:
    global __config_cache
    with __config_lock:
        if __config_cache is not None:
            return __config_cache

        config = {}
        if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
            __write_config_atomic(DEFAULT_FRESHCLAM_CONFIG)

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

        __config_cache = config
        return config


def __set_config(config: dict[str, str]):
    global __config_cache
    with __config_lock:
        __write_config_atomic(config)
        __config_cache = config


def __initialize_freshclam_config():
    """Ensure freshclam config exists and is migrated if needed."""
    if not os.path.exists(CLAMAV_FRESHCLAM_CONFIG_PATH):
        __set_config(DEFAULT_FRESHCLAM_CONFIG)
        return

    config = __read_config()
    changed = False

    # Add missing default keys
    for key, value in DEFAULT_FRESHCLAM_CONFIG.items():
        if key not in config:
            config[key] = value
            changed = True

    # Remove keys not in defaults
    for key in list(config.keys()):
        if key not in DEFAULT_FRESHCLAM_CONFIG:
            del config[key]
            changed = True

    if changed:
        __set_config(config)


def force_reload_freshclam_config():
    global __config_cache
    with __config_lock:
        __config_cache = None


def reset_freshclam_config():
    __set_config(DEFAULT_FRESHCLAM_CONFIG)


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
    __set_config(config)


def set_freshclam_config_int(key: str, value: int):
    set_freshclam_config(key, str(value))


def set_freshclam_config_bool(key: str, value: bool):
    set_freshclam_config(key, "true" if value else "false")


def delete_freshclam_config(key: str):
    config = __read_config()
    if key in config:
        del config[key]
        __set_config(config)


def list_freshclam_keys() -> list[str]:
    return list(__read_config().keys())


# Auto-init and migrate
__initialize_freshclam_config()
