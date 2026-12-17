from enum import Enum
from dataclasses import dataclass

class ErrorCode(str, Enum):
    pass

@dataclass(frozen=True)
class ErrorConfig:
    level: int
    notify_user: bool
    message: str