from PyQt6.QtGui import QPen, QColor
from PyQt6.QtCore import Qt
from transformations import identity_matrix, transform_point
from curve_calculations import tangent_and_normal

class GridRendererMixin:

    def draw_math_line(self, painter, point1, point2, matrix):
        p1 = transform_point(point1, matrix)
        p2 = transform_point(point2, matrix)
        if p1 is None or p2 is None:
            return
        x1, y1 = self.to_screen(*p1)
        x2, y2 = self.to_screen(*p2)
        painter.drawLine(x1, y1, x2, y2)

    def draw_grid(self, painter):
        grid_pen = QPen(QColor('#d9dde2'))
        grid_pen.setWidth(1)
        painter.setPen(grid_pen)
        minimum = -10
        maximum = 10
        for x in range(minimum, maximum + 1):
            for y in range(minimum, maximum):
                self.draw_math_line(painter, (x, y), (x, y + 1), self.scene_matrix)
        for y in range(minimum, maximum + 1):
            for x in range(minimum, maximum):
                self.draw_math_line(painter, (x, y), (x + 1, y), self.scene_matrix)

    def draw_axes(self, painter):
        axis_pen = QPen(QColor('#202124'))
        axis_pen.setWidth(2)
        painter.setPen(axis_pen)
        for x in range(-10, 10):
            self.draw_math_line(painter, (x, 0), (x + 1, 0), self.scene_matrix)
        for y in range(-10, 10):
            self.draw_math_line(painter, (0, y), (0, y + 1), self.scene_matrix)
        if self.scene_matrix == identity_matrix():
            painter.setPen(QColor('#202124'))
            for value in range(-9, 10):
                if value == 0:
                    continue
                x, y = self.to_screen(value, 0)
                painter.drawText(x - 6, y + 18, str(value))
            for value in range(-7, 8):
                if value == 0:
                    continue
                x, y = self.to_screen(0, value)
                painter.drawText(x + 7, y + 5, str(value))
            x, y = self.to_screen(0, 0)
            painter.drawText(x + 7, y + 18, '0')
