# Result

A Python implementation of Rust's Result type.

### Why?

Exceptions are raised without warning. You can't tell calling a function could result in a failure at a glance.
We do not have a way to annotate this in Python.

A `Result` type tells you that the function _can_ fail and in what ways. You must then be able to handle both success and
failure cases (or just [panic](https://blog.cloudflare.com/18-november-2025-outage/#memory-preallocation) and raise the
exception on failure).

## Usage

Take this simple function that _can_ fail.

```python
def reciprocal(x: float | int) -> float:
    return 1 / x
```

Let's make it known to the user _how_ it can fail and make them handle that possibility.

```python
from result import Error, Ok, Result


def reciprocal(x: float | int) -> Result[float, ZeroDivisionError]:
    if x == 0:
        return Error(ZeroDivisionError("division by zero"))
    return Ok(1 / x)
```

```pycon
>>> reciprocal(2)
Ok(0.5)
>>> reciprocal(0)
Error(ZeroDivisionError('division by zero'))
```

The available methods are `is_ok`, `is_error`, `ok`, `error`, and `unwrap`.

### `is_ok`

Returns `True` if result is `Ok`, otherwise `False`.

```pycon
>>> reciprocal(2).is_ok()
True
>>> reciprocal(0).is_ok()
False
```

### `is_error`

Returns `True` if result is `Error`, otherwise `False`.

```pycon
>>> reciprocal(2).is_error()
False
>>> reciprocal(0).is_error()
True
```

### `ok`

Returns `T` if result is `Ok[T]`, otherwise `None`.

```pycon
>>> reciprocal(2).ok()
0.5
>>> reciprocal(0).ok() is None
True
```

### `error`

Returns `E` if result is `Error[E]`, otherwise `None`

```pycon
>>> reciprocal(2).error() is None
True
>>> reciprocal(0).error()
ZeroDivisionError('division by zero')
```

### `unwrap`

Returns `T` for `Result[T, E]` if result is `Ok[T]`, otherwise raises `E`.

```pycon
>>> reciprocal(2).unwrap()
0.5
>>> reciprocal(0).unwrap()
Traceback (most recent call last):
  File "<python-input-2>", line 1, in <module>
    reciprocal(0).unwrap()
    ~~~~~~~~~~~~~~~~~~~~^^
  File ".../result/error.py", line 18, in unwrap
    raise self._inner
ZeroDivisionError: division by zero
```

### Decorator

There is also a more ergonomic, albeit less flexible, way to write functions to return results.
Using the `result` decorator, you write the function as normal. The decorator will wrap and return the successful result
with `OK` and wrap the _expected_ failure with `Error` returning that.
If an unexpected is instead raised, that will be simply reraised.

```python
from result import result


@result(ZeroDivisionError)
def reciprocal(x: float | int) -> float:
    return 1 / x
```

Although the type signature written suggests that `reciprocal` returns a `float`, the decorator actually overrides that,
hinting `Result[float, ZeroDivisionError]`.

This is no difference in behavior between this and the initial example provided.
It is limited though, as you cannot provide and automagically catch multiple types of exceptions.

Because of that, the usage of the decorator is recommended for simpler cases where only one type of exception can be
raised.
