from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Any, Generic, Optional, TypeVar

T = TypeVar('T')


class ResultCode(str, Enum):
    OK = 'ok'
    NO_ROOT = 'no_root'
    INVALID_INPUT = 'invalid_input'
    DIVERGED = 'diverged'
    TIMEOUT = 'timeout'
    ERROR = 'error'


@dataclass(frozen=True)
class ComputationResult(Generic[T]):
    """Typed result used by numerical methods instead of None/str/list mixes."""

    ok: bool
    value: Optional[T] = None
    code: ResultCode = ResultCode.OK
    message: str = ''
    meta: dict[str, Any] = field(default_factory=dict)

    @classmethod
    def success(cls, value: T, message: str = '', **meta: Any) -> 'ComputationResult[T]':
        return cls(ok=True, value=value, code=ResultCode.OK, message=message, meta=meta)

    @classmethod
    def failure(
        cls,
        message: str,
        code: ResultCode = ResultCode.ERROR,
        **meta: Any,
    ) -> 'ComputationResult[T]':
        return cls(ok=False, value=None, code=code, message=message, meta=meta)

    def or_none(self) -> Optional[T]:
        return self.value if self.ok else None
