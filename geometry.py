import math

DEFAULT_PARAMETERS = {
    "central_radius": 1.55,
    "small_radius": 0.55,

    "upper_hole_x": 2.35,
    "upper_hole_y": 2.25,
    "lower_hole_y": -2.65,

    "body_half_width": 4.6,
    "body_top": 5.0,

    "top_notch_half_width": 0.55,
    "top_notch_depth": 0.65,

    "upper_side_y": 3.35,
    "lower_side_y": -2.0,

    "side_step": 0.4,

    "lower_diagonal_x": 3.15,
    "lower_diagonal_y": -4.05,

    "bottom_notch_half_width": 0.9,
    "bottom_notch_depth": 0.65
}

def create_line(x1, y1, x2, y2):
    return [
        (x1, y1),
        (x2, y2)
    ]


def create_arc(
        center_x,
        center_y,
        radius,
        start_degree,
        end_degree
):
    points = []

    for degree in range(start_degree, end_degree + 1):
        angle = math.radians(degree)

        x = center_x + radius * math.cos(angle)
        y = center_y + radius * math.sin(angle)

        points.append((x, y))

    return points


def create_circle(center_x, center_y, radius):
    return create_arc(
        center_x,
        center_y,
        radius,
        0,
        360
    )


def create_curve_between(x1, y1, x2, y2):
    points = []

    steps = 100

    for i in range(steps + 1):
        t = i / steps

        x = x1 + (x2 - x1) * t

        straight_y = y1 + (y2 - y1) * t

        curve = math.sin(math.pi * t) * 0.7

        y = straight_y + curve

        points.append((x, y))

    return points


# =========================================================
# СТВОРЕННЯ МОДЕЛІ
# =========================================================

def create_model(parameters=None):

    if parameters is None:
        parameters = DEFAULT_PARAMETERS.copy()

    central_radius = parameters["central_radius"]
    small_radius = parameters["small_radius"]

    upper_hole_x = parameters["upper_hole_x"]
    upper_hole_y = parameters["upper_hole_y"]
    lower_hole_y = parameters["lower_hole_y"]

    body_half_width = parameters["body_half_width"]
    body_top = parameters["body_top"]

    top_notch_half_width = parameters["top_notch_half_width"]
    top_notch_depth = parameters["top_notch_depth"]

    upper_side_y = parameters["upper_side_y"]
    lower_side_y = parameters["lower_side_y"]

    side_step = parameters["side_step"]

    lower_diagonal_x = parameters["lower_diagonal_x"]
    lower_diagonal_y = parameters["lower_diagonal_y"]

    bottom_notch_half_width = parameters[
        "bottom_notch_half_width"
    ]

    bottom_notch_depth = parameters[
        "bottom_notch_depth"
    ]

    model = []

    # =====================================================
    # ОТВОРИ
    # =====================================================

    model.extend([
        create_circle(
            0,
            0,
            central_radius
        ),

        create_circle(
            -upper_hole_x,
            upper_hole_y,
            small_radius
        ),

        create_circle(
            upper_hole_x,
            upper_hole_y,
            small_radius
        ),

        create_circle(
            0,
            lower_hole_y,
            small_radius
        )
    ])

    # =====================================================
    # ВЕРХНІЙ ВИРІЗ
    # =====================================================

    top_left_vertical = create_line(
        -top_notch_half_width,
        body_top,
        -top_notch_half_width,
        body_top - top_notch_depth
    )

    top_horizontal = create_line(
        -top_notch_half_width,
        body_top - top_notch_depth,
        top_notch_half_width,
        body_top - top_notch_depth
    )

    top_right_vertical = create_line(
        top_notch_half_width,
        body_top - top_notch_depth,
        top_notch_half_width,
        body_top
    )

    # =====================================================
    # ВЕРХНІ КРИВІ
    # =====================================================

    upper_left_curve = create_curve_between(
        -top_notch_half_width,
        body_top,
        -body_half_width,
        upper_side_y
    )

    upper_right_curve = create_curve_between(
        top_notch_half_width,
        body_top,
        body_half_width,
        upper_side_y
    )

    # =====================================================
    # БОКОВІ СТІНКИ
    # =====================================================

    left_side = create_line(
        -body_half_width,
        upper_side_y,
        -body_half_width,
        lower_side_y
    )

    right_side = create_line(
        body_half_width,
        upper_side_y,
        body_half_width,
        lower_side_y
    )

    # =====================================================
    # БОКОВІ СХОДИНКИ
    # =====================================================

    left_step_horizontal = create_line(
        -body_half_width,
        lower_side_y,
        -body_half_width - side_step,
        lower_side_y
    )

    left_step_vertical = create_line(
        -body_half_width - side_step,
        lower_side_y,
        -body_half_width - side_step,
        lower_side_y - side_step
    )

    right_step_horizontal = create_line(
        body_half_width,
        lower_side_y,
        body_half_width + side_step,
        lower_side_y
    )

    right_step_vertical = create_line(
        body_half_width + side_step,
        lower_side_y,
        body_half_width + side_step,
        lower_side_y - side_step
    )

    # =====================================================
    # НИЖНІ ДІАГОНАЛІ
    # =====================================================

    left_diagonal = create_line(
        -body_half_width - side_step,
        lower_side_y - side_step,
        -lower_diagonal_x,
        lower_diagonal_y
    )

    right_diagonal = create_line(
        body_half_width + side_step,
        lower_side_y - side_step,
        lower_diagonal_x,
        lower_diagonal_y
    )

    # =====================================================
    # НИЖНІ ГОРИЗОНТАЛЬНІ ЧАСТИНИ
    # =====================================================

    bottom_left = create_line(
        -lower_diagonal_x,
        lower_diagonal_y,
        -bottom_notch_half_width,
        lower_diagonal_y
    )

    bottom_right = create_line(
        lower_diagonal_x,
        lower_diagonal_y,
        bottom_notch_half_width,
        lower_diagonal_y
    )

    # =====================================================
    # НИЖНІЙ ВИРІЗ
    # =====================================================

    bottom_left_vertical = create_line(
        -bottom_notch_half_width,
        lower_diagonal_y,
        -bottom_notch_half_width,
        lower_diagonal_y + bottom_notch_depth
    )

    bottom_horizontal = create_line(
        -bottom_notch_half_width,
        lower_diagonal_y + bottom_notch_depth,
        bottom_notch_half_width,
        lower_diagonal_y + bottom_notch_depth
    )

    bottom_right_vertical = create_line(
        bottom_notch_half_width,
        lower_diagonal_y + bottom_notch_depth,
        bottom_notch_half_width,
        lower_diagonal_y
    )

    # =====================================================
    # ДОДАЄМО КОНТУР
    # =====================================================

    model.extend([
        top_left_vertical,
        top_horizontal,
        top_right_vertical,

        upper_left_curve,
        upper_right_curve,

        left_side,
        right_side,

        left_step_horizontal,
        left_step_vertical,

        right_step_horizontal,
        right_step_vertical,

        left_diagonal,
        right_diagonal,

        bottom_left,
        bottom_right,

        bottom_left_vertical,
        bottom_horizontal,
        bottom_right_vertical
    ])

    return model