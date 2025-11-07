#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from inspect import signature
from functools import wraps


def typeassert(*ty_args, **ty_kwargs):
    def decorate(func):
        if not __debug__:
            return func
        sig = signature(func)
        bound_types = sig.bind_partial(*ty_args, **ty_kwargs).arguments

        @wraps(func)
        def wrapper(*args, **kwargs):
            bound_values = sig.bind(*args, **kwargs)
            for name, value in bound_values.arguments.items():
                if name in bound_types:
                    if not isinstance(value, bound_types[name]):
                        raise TypeError(
                            "Argument {} must be of type {}".format(
                                name, bound_types[name]
                            )
                        )

        return wrapper

    return decorate


@typeassert(int, int)
def add(x, y):
    return x + y


@typeassert(int, z=int)
def spam(x, y, z=42):
    print(x, y, z)


if __name__ == "__main__":
    add(2, 3)
    add(2, "hello")
    spam(1, 2, 3)
    spam(1, "hello", 3)
