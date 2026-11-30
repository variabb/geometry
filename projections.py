import math
from transformations_3d import transform_3d


def dimetric_matrix(alpha):
    a = math.radians(alpha)
    b = math.asin(math.tan(a))
    c, s = math.cos(a), math.sin(a)
    cb, sb = math.cos(b), math.sin(b)
    return [[cb, 0, sb*s, 0],
            [sb, 0, -cb*s, 0],
            [0, 0, c, 0],
            [0, 0, 0, 1]]


def project(point, matrix):
    x, _, z = transform_3d(point, matrix)
    return x, z
