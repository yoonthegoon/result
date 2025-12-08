from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

from result.error import Error
from result.ok import Ok
from result.types import Result

P = ParamSpec("P")
R = TypeVar("R")
E = TypeVar("E", bound=BaseException)


def result(
    error: type[E],
) -> Callable[[Callable[P, R]], Callable[P, Result[R, E]]]:
    def decorator(func: Callable[P, R]) -> Callable[P, Result[R, E]]:
        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> Result[R, E]:
            try:
                return Ok(func(*args, **kwargs))
            except error as e:
                return Error(e)

        return wrapper

    return decorator
