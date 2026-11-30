from PyQt6.QtGui import QColor, QPen
from geometry_3d import create_house
from transformations_3d import transform_3d
from projections import dimetric_matrix, project


class BodyRendererMixin:
    def draw_body(self, painter):
        projection = dimetric_matrix(self.body_alpha)
        def screen(p):
            return self.to_screen(*project(p, projection))
        origin = screen((0, 0, 0))
        for label, point, color in [('X', (7, 0, 0), '#dc2626'),
                                    ('Y', (0, 7, 0), '#16a34a'),
                                    ('Z', (0, 0, 7), '#64748b')]:
            end = screen(point)
            painter.setPen(QPen(QColor(color), 1))
            painter.drawLine(*origin, *end)
            painter.drawText(end[0]+5, end[1]-5, label)
        vertices, edges = create_house(*self.body_parameters)
        points = [screen(transform_3d(p, self.body_matrix)) for p in vertices]
        painter.setPen(QPen(QColor('#0066ff'), 2))
        for i, j in edges:
            painter.drawLine(*points[i], *points[j])
