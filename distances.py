import numpy as np
"""
Assignment 0

Implement the three functions below.

--------------------------------------------------------------------
RULES
--------------------------------------------------------------------
* Do not rename the functions or change their signatures -- the
  autograder imports them by name.
* Do not use `math.dist`, numpy distance functions, scipy, or any third-party package.
  `math.sqrt` is fine, and so is `** 0.5`.
* Do not print anything from this file.
* Return numbers, not strings.
"""


def manhattan(a, b):
    """Return the Manhattan (taxicab) distance between points `a` and `b`.

    Sum of the absolute differences in each dimension (Think NYC)

        manhattan((0, 0), (3, 4))  ->  7
        manhattan((5, 5), (2, 1))  ->  7

    Args:
        a (tuple): a point, e.g. (0, 0).
        b (tuple): another point.

    Returns:
        int | float: the manhattan distance.
    """
    raise NotImplementedError("manhattan() is not implemented yet")


def euclidean(a, b):
    """Return the Euclidean (straight-line) distance between `a` and `b`.

    The square root of the sum of the squared differences in each
    dimension. This is distance as measured with a ruler.

        euclidean((0, 0), (3, 4))  ->  5.0
        euclidean((0, 0), (1, 1))  ->  1.4142135...

    Args:
        a (tuple): a point, e.g. (0, 0).
        b (tuple): another point with the same number of dimensions.

    Returns:
        float: the euclidean distance.
    """
    raise NotImplementedError("euclidean() is not implemented yet")


def chebyshev(a, b):
    """Return the Chebyshev distance between points `a` and `b`.

    The LARGEST absolute difference across the dimensions

        chebyshev((0, 0), (3, 4))  ->  4
        chebyshev((0, 0), (3, 3))  ->  3

    Args:
        a (tuple): a point, e.g. (0, 0).
        b (tuple): another point with the same number of dimensions.

    Returns:
        int | float: the chebyshef distance.
    """
    raise NotImplementedError("chebyshev() is not implemented yet")