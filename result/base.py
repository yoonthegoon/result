from abc import ABC, abstractmethod


class BaseResult[T, E: BaseException](ABC):
    @abstractmethod
    def is_ok(self) -> bool: ...

    @abstractmethod
    def is_error(self) -> bool: ...

    @abstractmethod
    def unwrap(self) -> T: ...

    @abstractmethod
    def error(self) -> E | None: ...

    @abstractmethod
    def ok(self) -> T | None: ...
