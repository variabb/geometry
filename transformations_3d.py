import math


def identity_3d():
    return [[float(i == j) for j in range(4)] for i in range(4)]


def multiply_3d(a, b):
    return [[sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]


def transform_3d(point, matrix):
    p = (*point, 1)
    return tuple(sum(p[i]*matrix[i][j] for i in range(4)) for j in range(3))


def translation_3d(dx, dy, dz):
    m = identity_3d()
    m[3][:3] = [dx, dy, dz]
    return m


def rotation_3d(axis, angle):
    c = math.cos(math.radians(angle))
    s = math.sin(math.radians(angle))
    m = identity_3d()
    i, j = {'X': (1, 2), 'Y': (2, 0), 'Z': (0, 1)}[axis]
    m[i][i] = m[j][j] = c
    m[i][j], m[j][i] = s, -s
    return m


def rotation_about(axis, angle, center):
    return multiply_3d(multiply_3d(translation_3d(*(-v for v in center)),
                                   rotation_3d(axis, angle)), translation_3d(*center))
