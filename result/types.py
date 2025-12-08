from result.error import Error
from result.ok import Ok

type Result[T, E: BaseException] = Ok[T] | Error[E]
