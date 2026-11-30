from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter, QColor
from grid_renderer import GridRendererMixin
from shape_renderer import ShapeRendererMixin
from curves import create_descartes_curve
from transformations import identity_matrix
from geometry import create_model, DEFAULT_PARAMETERS

from contour_renderer import ContourRendererMixin
from contour_geometry import create_contour
from contour_smoothness import find_nodes, initial_smooth_nodes, enforce_smoothness
from PyQt6.QtCore import pyqtSignal

from body_renderer import BodyRendererMixin
from geometry_3d import DEFAULT_BODY
from transformations_3d import identity_3d

from surface_renderer import SurfaceRendererMixin

class DrawingArea(SurfaceRendererMixin, BodyRendererMixin, ContourRendererMixin, GridRendererMixin, ShapeRendererMixin, QWidget):
    contour_edit_started = pyqtSignal()

    def __init__(self):
        super().__init__()
        self.default_scale = 52
        self.scale = self.default_scale
        self.min_scale = 20
        self.max_scale = 150
        self.model_matrix = identity_matrix()
        self.scene_matrix = identity_matrix()
        self.model_parameters = DEFAULT_PARAMETERS.copy()
        self.model_parts = create_model(self.model_parameters)
        self.mode = 'model'
        self.body_parameters = DEFAULT_BODY
        self.body_matrix = identity_3d()
        self.body_alpha = 20.7
        self.surface_R = 3
        self.surface_step = 10
        self.surface_matrix = identity_3d()
        self.surface_uv = (0,0,0)
        self.surface_show = True
        self.contour_points, self.contour_segments = create_contour()
        self.contour_nodes = find_nodes(self.contour_segments)
        self.smooth_nodes = initial_smooth_nodes(self.contour_points, self.contour_nodes)
        enforce_smoothness(self.contour_points, self.contour_nodes, self.smooth_nodes)
        self.contour_tension = 1.0
        self.contour_steps = 60
        self.show_polygon = True
        self.drag_index = None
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
        return (int(screen_x), int(screen_y))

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

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        painter.fillRect(self.rect(), QColor('#ffffff'))
        if self.mode == "surface":
            self.draw_surface(painter)
            return
        if self.mode == "body":
            self.draw_body(painter)
            return
        self.draw_grid(painter)
        self.draw_axes(painter)
        if self.mode == 'model':
            self.draw_model(painter)
        elif self.mode == 'curve':
            self.draw_curve(painter)
            self.draw_asymptote(painter)
            self.draw_tangent_normal(painter)
        elif self.mode == 'contour':
            self.draw_contour(painter)

    def zoom_in(self):
        self.scale = min(self.scale * 1.15, self.max_scale)
        self.update()

    def zoom_out(self):
        self.scale = max(self.scale / 1.15, self.min_scale)
        self.update()

    def reset_zoom(self):
        self.scale = self.default_scale
        self.update()

    def get_zoom_percent(self):
        return round(self.scale / self.default_scale * 100)

    def wheelEvent(self, event):
        delta = event.angleDelta().y()
        if delta > 0:
            self.zoom_in()
        elif delta < 0:
            self.zoom_out()
        event.accept()
