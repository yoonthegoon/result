from result.base import BaseResult


class Error[E: BaseException](BaseResult):
    def __init__(self, value: E) -> None:
        self._inner = value

    def __repr__(self) -> str:
        return f"Error({self._inner!r})"

    def is_ok(self) -> bool:
        return False

    def is_error(self) -> bool:
        return True

    def unwrap(self):
        raise self._inner

    def error(self) -> E:
        return self._inner

    def ok(self) -> None:
        return None
