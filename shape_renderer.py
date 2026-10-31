from PyQt6.QtGui import QPen, QColor
from PyQt6.QtCore import Qt
from transformations import identity_matrix, transform_point
from curve_calculations import tangent_and_normal

class ShapeRendererMixin:

    def draw_model(self, painter):
        model_pen = QPen(QColor('#111111'))
        model_pen.setWidth(3)
        painter.setPen(model_pen)
        for part in self.model_parts:
            if len(part) < 2:
                continue
            for i in range(len(part) - 1):
                p1 = transform_point(part[i], self.model_matrix)
                p2 = transform_point(part[i + 1], self.model_matrix)
                if p1 is None or p2 is None:
                    continue
                p1 = transform_point(p1, self.scene_matrix)
                p2 = transform_point(p2, self.scene_matrix)
                if p1 is None or p2 is None:
                    continue
                x1, y1 = self.to_screen(*p1)
                x2, y2 = self.to_screen(*p2)
                painter.drawLine(x1, y1, x2, y2)

    def draw_curve(self, painter):
        pen = QPen(QColor('#2563eb'))
        pen.setWidth(2)
        painter.setPen(pen)
        for part in self.curve_parts:
            for i in range(len(part) - 1):
                p1 = transform_point(part[i], self.model_matrix)
                p2 = transform_point(part[i + 1], self.model_matrix)
                if p1 is None or p2 is None:
                    continue
                x1, y1 = self.to_screen(*p1)
                x2, y2 = self.to_screen(*p2)
                painter.drawLine(x1, y1, x2, y2)

    def draw_tangent_normal(self, painter):
        result = tangent_and_normal(self.curve_t, self.curve_a)
        if result is None:
            return
        px, py = result['point']
        tx, ty = result['tangent']
        nx, ny = result['normal']
        line_length = 15

        def draw_line(direction, color):
            dx, dy = direction
            p1 = (px - dx * line_length, py - dy * line_length)
            p2 = (px + dx * line_length, py + dy * line_length)
            painter.setPen(QPen(QColor(color), 2))
            p1 = transform_point(p1, self.model_matrix)
            p2 = transform_point(p2, self.model_matrix)
            if p1 is None or p2 is None:
                return
            x1, y1 = self.to_screen(*p1)
            x2, y2 = self.to_screen(*p2)
            painter.drawLine(x1, y1, x2, y2)
        if self.show_tangent:
            draw_line((tx, ty), '#e63946')
        if self.show_normal:
            draw_line((nx, ny), '#16a34a')
        if self.show_tangent or self.show_normal:
            point = transform_point((px, py), self.model_matrix)
            if point is None:
                return
            x, y = self.to_screen(*point)
            painter.setPen(QPen(QColor("#111111"), 1))
            painter.setBrush(QColor("#111111"))
            painter.drawEllipse(x - 4, y - 4, 8, 8)

    def draw_asymptote(self, painter):
        if not self.show_asymptote:
            return
        a = self.curve_a
        x1 = -20
        x2 = 20
        y1 = -x1 - a
        y2 = -x2 - a
        painter.setPen(QPen(QColor('#9333ea'), 2, Qt.PenStyle.DashLine))
        p1 = transform_point((x1, y1), self.model_matrix)
        p2 = transform_point((x2, y2), self.model_matrix)
        if p1 is None or p2 is None:
            return
        sx1, sy1 = self.to_screen(*p1)
        sx2, sy2 = self.to_screen(*p2)
        painter.drawLine(sx1, sy1, sx2, sy2)
