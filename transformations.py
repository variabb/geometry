import math


def identity_matrix():
    return [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [0.0, 0.0, 1.0],
    ]


def multiply_matrices(a, b):
    result = [
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
        [0.0, 0.0, 0.0],
    ]

    for i in range(3):
        for j in range(3):
            for k in range(3):
                result[i][j] += a[i][k] * b[k][j]

    return result


def transform_point(point, matrix):

    x, y = point

    new_x = (
        x * matrix[0][0]
        + y * matrix[1][0]
        + matrix[2][0]
    )

    new_y = (
        x * matrix[0][1]
        + y * matrix[1][1]
        + matrix[2][1]
    )

    w = (
        x * matrix[0][2]
        + y * matrix[1][2]
        + matrix[2][2]
    )

    if abs(w) < 0.000001:
        return None

    return new_x / w, new_y / w


def transform_polyline(points, matrix):
    result = []

    for point in points:
        transformed = transform_point(point, matrix)

        if transformed is not None:
            result.append(transformed)

    return result


# =========================================================
# ЕВКЛІДОВІ
# =========================================================

def translation_matrix(dx, dy):
    return [
        [1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0],
        [dx,  dy,  1.0],
    ]


def rotation_matrix(angle_degrees, px=0.0, py=0.0):

    angle = math.radians(angle_degrees)

    c = math.cos(angle)
    s = math.sin(angle)

    return [
        [c,  s, 0.0],
        [-s, c, 0.0],

        [
            px * (1 - c) + py * s,
            py * (1 - c) - px * s,
            1.0
        ],
    ]


# =========================================================
# МАСШТАБУВАННЯ
# =========================================================

def scaling_matrix(sx, sy, px=0.0, py=0.0):

    return [
        [sx, 0.0, 0.0],
        [0.0, sy, 0.0],

        [
            px * (1 - sx),
            py * (1 - sy),
            1.0
        ],
    ]


# =========================================================
# СИМЕТРІЯ ВІДНОСНО ТОЧКИ
# =========================================================

def point_symmetry_matrix(px, py):

    return [
        [-1.0, 0.0, 0.0],
        [0.0, -1.0, 0.0],
        [2 * px, 2 * py, 1.0],
    ]


# =========================================================
# АФІННЕ
# =========================================================

def affine_matrix(xx, xy, yx, yy, ox, oy):

    return [
        [xx, xy, 0.0],
        [yx, yy, 0.0],
        [ox, oy, 1.0],
    ]


# =========================================================
# ПРОЕКТИВНЕ
# =========================================================

def projective_matrix(
        xend_x, xend_y,
        yend_x, yend_y,
        ox, oy,
        wx, wy, w0
):

    return [
        [
            xend_x * wx,
            xend_y * wx,
            wx
        ],
        [
            yend_x * wy,
            yend_y * wy,
            wy
        ],
        [
            ox * w0,
            oy * w0,
            w0
        ],
    ]