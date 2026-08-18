# Implement the three distance metrics in distances.py.

## Manhattan
Using numpy functions:
np.asarray
np.abs
np.sum

Also known as taxicab distance, the total distance traveled on every axis.

See https://en.wikipedia.org/wiki/Taxicab_geometry

## Euclidian
Using numpy functions:
np.asarray
np.sum
np.sqrt

Distance as a crow flies.
For two dimensions the formula is as follows:

<img width="303" height="42" alt="image" src="https://github.com/user-attachments/assets/6cc50546-a0d4-459c-9410-6494be51b993" />



## Chebychev
Using numpy functions:
np.asarray
np.abs
np.max

The Chebyshev distance between two vectors or points a and b, with standard coordinates a_i and b_i, respectively, is

<img width="213" height="34" alt="image" src="https://github.com/user-attachments/assets/139e328e-822b-4ce2-98f5-ac9bf2215422" />

Images sourced from Wikipedia
