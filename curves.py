
import math


def descartes_point(t, a):
    denominator = 1 + t ** 3

    if abs(denominator) < 1e-10:
        return None

    x = 3 * a * t / denominator
    y = 3 * a * t ** 2 / denominator

    return x, y


def create_descartes_curve(a=2.0, step=0.005):
    parts = []

    # Три ділянки, розділені точкою t = -1
    intervals = [
        (-20.0, -1.001),
        (-0.999, 0.0),
        (0.0, 20.0)
    ]

    for start, end in intervals:
        points = []

        count = math.ceil((end - start) / step)

        for i in range(count + 1):
            t = min(start + i * step, end)
            point = descartes_point(t, a)

            if point is not None:
                points.append(point)

        parts.append(points)

    return parts
