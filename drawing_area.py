from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QPen, QColor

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
        self.setMinimumSize(700, 650)


    def to_screen(self, x, y):
        screen_x = self.width() / 2 + x * self.scale
        screen_y = self.height() / 2 - y * self.scale

        return int(screen_x), int(screen_y)


    def set_model(self, parts):
        self.model_parts = parts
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
        self.draw_model(painter)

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