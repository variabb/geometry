from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen, QColor
from curves import create_descartes_curve
from curve_calculations import tangent_and_normal
from PyQt6.QtCore import Qt

from transformations import (
    identity_matrix,
    transform_point
)
from geometry import create_model, DEFAULT_PARAMETERS


class DrawingArea(QWidget):

    def __init__(self):
        super().__init__()

        self.default_scale = 52
        self.scale = self.default_scale

        self.min_scale = 20
        self.max_scale = 150

        self.model_matrix = identity_matrix()
        self.scene_matrix = identity_matrix()
        self.model_parameters = DEFAULT_PARAMETERS.copy()

        self.model_parts = create_model(
            self.model_parameters
        )
        self.mode = "model"

        self.curve_a = 2.0
        self.curve_parts = create_descartes_curve(self.curve_a)
        self.curve_t = 0.5
        self.show_tangent = False
        self.show_normal = False
        self.show_asymptote = False
        self.setMinimumSize(700, 650)


    def to_screen(self, x, y):
        screen_x = self.width() / 2 + x * self.scale
        screen_y = self.height() / 2 - y * self.scale

        return int(screen_x), int(screen_y)


    def set_model(self, parts):
        self.model_parts = parts
        self.update()

    def set_mode(self, mode):
        self.mode = mode
        self.reset_transformations()
        self.reset_zoom()
        self.update()

    def set_curve_parameter(self, a):
        self.curve_a = a
        self.curve_parts = create_descartes_curve(a)
        self.update()

    def set_curve_lines(self, t, show_tangent, show_normal):
        self.curve_t = t
        self.show_tangent = show_tangent
        self.show_normal = show_normal
        self.update()

    def set_show_asymptote(self, show):
        self.show_asymptote = show
        self.update()
    # =====================================================
    # МАТРИЦІ
    # =====================================================

    def set_model_matrix(self, matrix):
        self.model_matrix = matrix
        self.update()

    def set_scene_matrix(self, matrix):
        self.scene_matrix = matrix
        self.update()

    def reset_transformations(self):
        self.model_matrix = identity_matrix()
        self.scene_matrix = identity_matrix()

        self.update()

    def draw_math_line(
            self,
            painter,
            point1,
            point2,
            matrix
    ):
        p1 = transform_point(point1, matrix)
        p2 = transform_point(point2, matrix)

        if p1 is None or p2 is None:
            return

        x1, y1 = self.to_screen(*p1)
        x2, y2 = self.to_screen(*p2)

        painter.drawLine(
            x1, y1,
            x2, y2
        )

    # =====================================================
    # СІТКА
    # =====================================================

    def draw_grid(self, painter):

        grid_pen = QPen(
            QColor("#d9dde2")
        )

        grid_pen.setWidth(1)

        painter.setPen(grid_pen)

        minimum = -10
        maximum = 10

        # Вертикальні
        for x in range(minimum, maximum + 1):

            for y in range(minimum, maximum):

                self.draw_math_line(
                    painter,
                    (x, y),
                    (x, y + 1),
                    self.scene_matrix
                )

        # Горизонтальні
        for y in range(minimum, maximum + 1):

            for x in range(minimum, maximum):

                self.draw_math_line(
                    painter,
                    (x, y),
                    (x + 1, y),
                    self.scene_matrix
                )

    # =====================================================
    # ОСІ
    # =====================================================

    def draw_axes(self, painter):

        axis_pen = QPen(
            QColor("#202124")
        )

        axis_pen.setWidth(2)

        painter.setPen(axis_pen)

        # X
        for x in range(-10, 10):

            self.draw_math_line(
                painter,
                (x, 0),
                (x + 1, 0),
                self.scene_matrix
            )

        # Y
        for y in range(-10, 10):

            self.draw_math_line(
                painter,
                (0, y),
                (0, y + 1),
                self.scene_matrix
            )

        if self.scene_matrix == identity_matrix():

            painter.setPen(
                QColor("#202124")
            )

            for value in range(-9, 10):

                if value == 0:
                    continue

                x, y = self.to_screen(
                    value,
                    0
                )

                painter.drawText(
                    x - 6,
                    y + 18,
                    str(value)
                )

            for value in range(-7, 8):

                if value == 0:
                    continue

                x, y = self.to_screen(
                    0,
                    value
                )

                painter.drawText(
                    x + 7,
                    y + 5,
                    str(value)
                )

            x, y = self.to_screen(0, 0)

            painter.drawText(
                x + 7,
                y + 18,
                "0"
            )

    # =====================================================
    # ДЕТАЛЬ
    # =====================================================

    def draw_model(self, painter):

        model_pen = QPen(
            QColor("#111111")
        )

        model_pen.setWidth(3)

        painter.setPen(model_pen)

        for part in self.model_parts:

            if len(part) < 2:
                continue

            for i in range(
                    len(part) - 1
            ):

                p1 = transform_point(
                    part[i],
                    self.model_matrix
                )

                p2 = transform_point(
                    part[i + 1],
                    self.model_matrix
                )

                if p1 is None or p2 is None:
                    continue

                # Потім застосовуємо
                # перетворення сцени.
                p1 = transform_point(
                    p1,
                    self.scene_matrix
                )

                p2 = transform_point(
                    p2,
                    self.scene_matrix
                )

                if p1 is None or p2 is None:
                    continue

                x1, y1 = self.to_screen(
                    *p1
                )

                x2, y2 = self.to_screen(
                    *p2
                )

                painter.drawLine(
                    x1, y1,
                    x2, y2
                )

    def draw_curve(self, painter):
        pen = QPen(QColor("#2563eb"))
        pen.setWidth(2)
        painter.setPen(pen)

        for part in self.curve_parts:
            for i in range(len(part) - 1):
                p1 = transform_point(
                    part[i], self.model_matrix
                )
                p2 = transform_point(
                    part[i + 1], self.model_matrix
                )

                if p1 is None or p2 is None:
                    continue

                x1, y1 = self.to_screen(*p1)
                x2, y2 = self.to_screen(*p2)

                painter.drawLine(x1, y1, x2, y2)

    def draw_tangent_normal(self, painter):
        result = tangent_and_normal(
            self.curve_t,
            self.curve_a
        )

        if result is None:
            return

        px, py = result["point"]
        tx, ty = result["tangent"]
        nx, ny = result["normal"]

        # Довжина відрізків у математичних одиницях
        line_length = 15

        def draw_line(direction, color):
            dx, dy = direction

            p1 = (
                px - dx * line_length,
                py - dy * line_length
            )

            p2 = (
                px + dx * line_length,
                py + dy * line_length
            )

            painter.setPen(QPen(QColor(color), 2))

            p1 = transform_point(p1, self.model_matrix)
            p2 = transform_point(p2, self.model_matrix)

            if p1 is None or p2 is None:
                return

            x1, y1 = self.to_screen(*p1)
            x2, y2 = self.to_screen(*p2)

            painter.drawLine(x1, y1, x2, y2)

        if self.show_tangent:
            draw_line((tx, ty), "#e63946")

        if self.show_normal:
            draw_line((nx, ny), "#16a34a")

        # Позначаємо вибрану точку
        if self.show_tangent or self.show_normal:
            point = transform_point(
                (px, py),
                self.model_matrix
            )

            if point is None:
                return

            x, y = self.to_screen(*point)

    def draw_asymptote(self, painter):
        if not self.show_asymptote:
            return

        a = self.curve_a

        # Дві точки прямої y = -x - a
        x1 = -20
        x2 = 20

        y1 = -x1 - a
        y2 = -x2 - a

        painter.setPen(
            QPen(
                QColor("#9333ea"),
                2,
                Qt.PenStyle.DashLine
            )
        )

        p1 = transform_point(
            (x1, y1),
            self.model_matrix
        )

        p2 = transform_point(
            (x2, y2),
            self.model_matrix
        )

        if p1 is None or p2 is None:
            return

        sx1, sy1 = self.to_screen(*p1)
        sx2, sy2 = self.to_screen(*p2)

        painter.drawLine(sx1, sy1, sx2, sy2)
        painter.drawLine(sx1, sy1, sx2, sy2)

    def paintEvent(self, event):
        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        painter.fillRect(
            self.rect(),
            QColor("#ffffff")
        )

        self.draw_grid(painter)
        self.draw_axes(painter)

        if self.mode == "model":
            self.draw_model(painter)



        elif self.mode == "curve":
            self.draw_curve(painter)
            self.draw_asymptote(painter)
            self.draw_tangent_normal(painter)

    # =====================================================
    # МАСШТАБУВАННЯ ПЕРЕГЛЯДУ
    # =====================================================

    def zoom_in(self):
        self.scale = min(
            self.scale * 1.15,
            self.max_scale
        )

        self.update()

    def zoom_out(self):
        self.scale = max(
            self.scale / 1.15,
            self.min_scale
        )

        self.update()

    def reset_zoom(self):
        self.scale = self.default_scale
        self.update()

    def get_zoom_percent(self):
        return round(
            self.scale / self.default_scale * 100
        )

    def wheelEvent(self, event):
        delta = event.angleDelta().y()

        if delta > 0:
            self.zoom_in()

        elif delta < 0:
            self.zoom_out()

        event.accept()