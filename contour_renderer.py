from PyQt6.QtCore import Qt, QPointF
from PyQt6.QtGui import QPen, QColor
from contour_geometry import cubic_point
from transformations import transform_point

class ContourRendererMixin:
    def contour_screen(self, point):
        return QPointF(*self.to_screen(*transform_point(point,self.model_matrix)))

    def draw_contour(self,painter):
        for segment in self.contour_segments:
            points = [self.contour_points[i] for i in segment]
            painter.setPen(QPen(QColor('#2563eb'),2))
            previous = self.contour_screen(cubic_point(points,0,self.contour_tension))
            for i in range(1,self.contour_steps+1):
                current = self.contour_screen(cubic_point(points,i/self.contour_steps,self.contour_tension))
                painter.drawLine(previous,current)
                previous = current
            if self.show_polygon:
                painter.setPen(QPen(QColor('#94a3b8'),1,Qt.PenStyle.DashLine))
                for a,b in zip(points,points[1:]):
                    painter.drawLine(self.contour_screen(a),self.contour_screen(b))
        if self.show_polygon:
            painter.setPen(QPen(QColor('#15803d'),1))
            painter.setBrush(QColor('#22c55e'))
            for point in self.contour_points:
                painter.drawEllipse(self.contour_screen(point),4,4)
            painter.setBrush(Qt.BrushStyle.NoBrush)

    def mousePressEvent(self,event):
        if self.mode == 'contour' and self.show_polygon and event.button() == Qt.MouseButton.LeftButton:
            p = event.position()
            distances = [(self.contour_screen(q)-p).manhattanLength() for q in self.contour_points]
            i = min(range(len(distances)),key=distances.__getitem__)
            if distances[i] <= 12:
                self.drag_index = i
                self.contour_edit_started.emit()
                event.accept()
                return
        super().mousePressEvent(event)

    def mouseMoveEvent(self,event):
        if self.mode == 'contour' and self.drag_index is not None:
            p = event.position()
            x = (p.x()-self.width()/2)/self.scale-self.model_matrix[2][0]
            y = (self.height()/2-p.y())/self.scale-self.model_matrix[2][1]
            m = self.model_matrix
            self.contour_points[self.drag_index] = (x*m[0][0]+y*m[0][1],x*m[1][0]+y*m[1][1])
            self.update()
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self,event):
        self.drag_index = None
        super().mouseReleaseEvent(event)
