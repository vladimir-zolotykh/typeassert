#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from inspect import signature
from functools import wraps
import unittest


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
            return func(*args, **kwargs)

        return wrapper

    return decorate


@typeassert(int, int)
def add(x, y):
    return x + y


@typeassert(int, z=int)
def spam(x, y, z=42):
    print(x, y, z)


class TestTypeassert(unittest.TestCase):
    def test_10_add(self):
        self.assertEqual(add(2, 3), 5)

    def test_12_add(self):
        # TypeError: Argument y must be of type <class 'int'>
        add(2, "hello")
        # with self.assertRaises(TypeError):
        #     add(2, "hello")

    def test_20_spam(self):
        spam(1, 2, 3)

    def test_30_spam(self):
        # TypeError: Argument z must be of type <class 'int'>
        spam(1, "hello", "world")


if __name__ == "__main__":
    unittest.main()
