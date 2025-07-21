import fcntl
from contextlib import contextmanager


@contextmanager
def flock_shared(file_obj):
    """Shared (read) lock."""
    fcntl.flock(file_obj.fileno(), fcntl.LOCK_SH)
    try:
        yield
    finally:
        fcntl.flock(file_obj.fileno(), fcntl.LOCK_UN)


@contextmanager
def flock_exclusive(file_obj):
    """Exclusive (write) lock."""
    fcntl.flock(file_obj.fileno(), fcntl.LOCK_EX)
    try:
        yield
    finally:
        fcntl.flock(file_obj.fileno(), fcntl.LOCK_UN)
