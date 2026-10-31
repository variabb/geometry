
import math
from curves import descartes_point, create_descartes_curve


def descartes_derivatives(t, a):
    denominator = (1 + t ** 3) ** 2

    if denominator < 1e-12:
        return None

    dx = 3 * a * (1 - 2 * t ** 3) / denominator
    dy = 3 * a * t * (2 - t ** 3) / denominator

    return dx, dy


def tangent_and_normal(t, a):
    point = descartes_point(t, a)
    derivatives = descartes_derivatives(t, a)

    if point is None or derivatives is None:
        return None

    dx, dy = derivatives
    length = math.hypot(dx, dy)

    if length < 1e-12:
        return None

    # Одиничний вектор дотичної
    tx = dx / length
    ty = dy / length

    # Одиничний вектор нормалі
    nx = -ty
    ny = tx

    return {
        "point": point,
        "tangent": (tx, ty),
        "normal": (nx, ny)
    }


def second_derivatives(t, a):
    denominator = (1 + t ** 3) ** 3

    if abs(denominator) < 1e-12:
        return None

    ddx = 18 * a * t ** 2 * (t ** 3 - 2) / denominator
    ddy = 6 * a * (t ** 6 - 7 * t ** 3 + 1) / denominator

    return ddx, ddy


def curvature_radius(t, a):
    first = descartes_derivatives(t, a)
    second = second_derivatives(t, a)

    if first is None or second is None:
        return None

    dx, dy = first
    ddx, ddy = second

    speed_squared = dx ** 2 + dy ** 2

    if speed_squared < 1e-12:
        return None

    numerator = speed_squared ** 1.5
    denominator = abs(dx * ddy - dy * ddx)

    if denominator < 1e-12:
        return math.inf

    return numerator / denominator


def loop_length(a):
    # Чисельне інтегрування методом трапецій.
    # Заміна t = u / (1-u) переводить
    # нескінченний проміжок у [0, 1].

    steps = 10000
    h = 1.0 / steps
    total = 0.0

    def speed(u):
        if u >= 1.0:
            return 3 * a

        t = u / (1 - u)
        derivatives = descartes_derivatives(t, a)

        dx, dy = derivatives
        return math.hypot(dx, dy) / (1 - u) ** 2

    for i in range(steps):
        u1 = i * h
        u2 = (i + 1) * h

        total += (speed(u1) + speed(u2)) * h / 2

    return total


def loop_area(a):
    return 1.5 * a ** 2


def inflection_points(a):
    # Для a > 0 листок Декарта не має
    # регулярних точок перегину.
    return []
