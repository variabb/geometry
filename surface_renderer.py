from PyQt6.QtGui import QColor, QPen
from projections import dimetric_matrix, project
from transformations_3d import transform_3d
from surface_geometry import create_surface, map_contour


class SurfaceRendererMixin:
    def draw_surface(self, painter):
        projection = dimetric_matrix(self.body_alpha)
        def screen(p):
            return self.to_screen(*project(p, projection))
        def model_screen(p):
            return screen(transform_3d(p, self.surface_matrix))
        origin = screen((0,0,0))
        for label, p, color in [('X',(7,0,0),'#dc2626'), ('Y',(0,7,0),'#16a34a'), ('Z',(0,0,7),'#64748b')]:
            end = screen(p)
            painter.setPen(QPen(QColor(color),1))
            painter.drawLine(*origin,*end)
            painter.drawText(end[0]+5,end[1]-5,label)
        mesh = [[model_screen(p) for p in row] for row in create_surface(self.surface_R,self.surface_step)]
        painter.setPen(QPen(QColor('#64748b'),1))
        for i,row in enumerate(mesh):
            for j,p in enumerate(row):
                if j+1 < len(row): painter.drawLine(*p,*row[j+1])
                if i+1 < len(mesh): painter.drawLine(*p,*mesh[i+1][j])
        if self.surface_show:
            painter.setPen(QPen(QColor('#d946ef'),2))
            for line in map_contour(self.contour_points,self.contour_segments,self.contour_tension,self.surface_R,*self.surface_uv):
                pts = [model_screen(p) for p in line]
                for a,b in zip(pts,pts[1:]): painter.drawLine(*a,*b)
