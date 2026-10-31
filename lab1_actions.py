from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QTabWidget, QPushButton, QGroupBox, QDoubleSpinBox, QCheckBox, QLabel
from geometry import create_model, DEFAULT_PARAMETERS
from curves import descartes_point
from curve_calculations import loop_length, loop_area, curvature_radius, inflection_points
from transformations import translation_matrix, rotation_matrix, scaling_matrix, point_symmetry_matrix, affine_matrix, projective_matrix, identity_matrix, multiply_matrices
import math

class Lab1ActionsMixin:

    def update_model(self):
        parameters = self.drawing_area.model_parameters.copy()
        parameters['central_radius'] = self.central_radius.value()
        parameters['small_radius'] = self.small_radius.value()
        parameters['body_half_width'] = self.half_width.value()
        parameters['top_notch_depth'] = self.notch_depth.value()
        parameters['bottom_notch_depth'] = self.notch_depth.value()
        self.drawing_area.model_parameters = parameters
        self.drawing_area.set_model(create_model(parameters))

    def apply_translation(self):
        matrix = translation_matrix(self.dx.value(), self.dy.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def apply_rotation(self):
        matrix = rotation_matrix(self.rotation_angle.value(), self.rotation_x.value(), self.rotation_y.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def apply_scaling(self):
        matrix = scaling_matrix(self.sx.value(), self.sy.value(), self.scale_x.value(), self.scale_y.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def apply_symmetry(self):
        matrix = point_symmetry_matrix(self.symmetry_x.value(), self.symmetry_y.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def apply_affine(self):
        matrix = affine_matrix(self.affine_xx.value(), self.affine_xy.value(), self.affine_yx.value(), self.affine_yy.value(), self.affine_ox.value(), self.affine_oy.value())
        self.drawing_area.set_scene_matrix(matrix)

    def apply_projective(self):
        matrix = projective_matrix(self.proj_xx.value(), self.proj_xy.value(), self.proj_yx.value(), self.proj_yy.value(), self.proj_ox.value(), self.proj_oy.value(), self.proj_wx.value(), self.proj_wy.value(), self.proj_w0.value())
        self.drawing_area.set_scene_matrix(matrix)
