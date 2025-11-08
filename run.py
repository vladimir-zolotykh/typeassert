#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# PYTHON_ARGCOMPLETE_OK
from inspect import signature
from functools import wraps
import unittest
from io import StringIO
from contextlib import redirect_stdout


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
        with self.assertRaises(TypeError) as cm:
            add(2, "hello")
        self.assertEqual(str(cm.exception), "Argument y must be of type <class 'int'>")

    def test_20_spam(self):
        with redirect_stdout(StringIO()) as f:
            spam(1, 2, 3)
        self.assertEqual(f.getvalue(), "1 2 3\n")

    def test_30_spam(self):
        with self.assertRaises(TypeError) as cm:
            spam(1, "hello", "world")
        self.assertEqual(str(cm.exception), "Argument z must be of type <class 'int'>")


if __name__ == "__main__":
    unittest.main()
