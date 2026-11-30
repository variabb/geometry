from PyQt6.QtCore import Qt, QPointF
from PyQt6.QtGui import QPen, QColor
from contour_geometry import cubic_point
from transformations import transform_point
from contour_smoothness import move_point, smooth_control_point

class ContourRendererMixin:
    def contour_screen(self, point):
        x,y = transform_point(point,self.model_matrix)
        return QPointF(self.width()/2+x*self.scale,self.height()/2-y*self.scale)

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
            for i,point in enumerate(self.contour_points):
                color = "#dc2626" if i in self.smooth_nodes else "#f59e0b" if i in self.contour_nodes else "#22c55e"
                painter.setPen(QPen(QColor(color),1))
                painter.setBrush(QColor(color))
                painter.drawEllipse(self.contour_screen(point),5 if i in self.contour_nodes else 4,5 if i in self.contour_nodes else 4)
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
            position = (x*m[0][0]+y*m[0][1],x*m[1][0]+y*m[1][1])
            move_point(self.contour_points,self.contour_nodes,self.smooth_nodes,self.drag_index,position)
            self.update()
            event.accept()
            return
        super().mouseMoveEvent(event)

    def mouseReleaseEvent(self,event):
        self.drag_index = None
        super().mouseReleaseEvent(event)

    def mouseDoubleClickEvent(self,event):
        if self.mode == 'contour' and self.show_polygon and event.button() == Qt.MouseButton.LeftButton:
            node = min(self.contour_nodes,key=lambda i:(self.contour_screen(self.contour_points[i])-event.position()).manhattanLength())
            if (self.contour_screen(self.contour_points[node])-event.position()).manhattanLength() <= 12:
                self.contour_edit_started.emit()
                self.drag_index = None
                if node in self.smooth_nodes:
                    self.smooth_nodes.remove(node)
                else:
                    self.smooth_nodes.add(node)
                    a,b = self.contour_nodes[node]
                    self.contour_points[b] = smooth_control_point(self.contour_points[node],self.contour_points[a])
                self.update()
                event.accept()
                return
        super().mouseDoubleClickEvent(event)
