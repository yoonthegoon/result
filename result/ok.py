from result.base import BaseResult


class Ok[T](BaseResult):
    def __init__(self, value: T) -> None:
        self._inner = value

    def __repr__(self) -> str:
        return f"Ok({self._inner!r})"

    def is_ok(self) -> bool:
        return True

    def is_error(self) -> bool:
        return False

    def unwrap(self) -> T:
        return self._inner

    def error(self) -> None:
        return None

    def ok(self) -> T:
        return self._inner
