from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QFormLayout, QTabWidget, QPushButton, QGroupBox, QDoubleSpinBox, QCheckBox, QLabel
from geometry import create_model, DEFAULT_PARAMETERS
from curves import descartes_point
from curve_calculations import loop_length, loop_area, curvature_radius, inflection_points
from transformations import translation_matrix, rotation_matrix, scaling_matrix, point_symmetry_matrix, affine_matrix, projective_matrix, identity_matrix, multiply_matrices
import math

class Lab2ActionsMixin:

    def update_curve(self):
        self.drawing_area.set_curve_parameter(self.curve_a_spin.value())
        self.update_curve_lines()

    def start_animation(self):
        self.animation_timer.start()

    def stop_animation(self):
        self.animation_timer.stop()

    def animate_curve(self):
        a = self.curve_a_spin.value()
        a += self.animation_step * self.animation_direction
        if a >= 5.0:
            a = 5.0
            self.animation_direction = -1
        elif a <= 0.5:
            a = 0.5
            self.animation_direction = 1
        self.curve_a_spin.setValue(a)
        self.drawing_area.set_curve_parameter(a)
        self.update_curve_lines()

    def update_curve_lines(self):
        t = self.curve_t_spin.value()
        a = self.curve_a_spin.value()
        point = descartes_point(t, a)
        if point is None:
            self.point_label.setText('Точка не визначена')
        else:
            x, y = point
            self.point_label.setText(f'({x:.3f}; {y:.3f})')
        self.drawing_area.set_curve_lines(t, self.tangent_checkbox.isChecked(), self.normal_checkbox.isChecked())

    def calculate_curve_properties(self):
        a = self.curve_a_spin.value()
        t = self.curve_t_spin.value()
        length = loop_length(a)
        area = loop_area(a)
        radius = curvature_radius(t, a)
        inflections = inflection_points(a)
        self.length_label.setText(f'{length:.4f}')
        self.area_label.setText(f'{area:.4f}')
        if radius is None:
            self.radius_label.setText('Не визначений')
        elif math.isinf(radius):
            self.radius_label.setText('∞')
        else:
            self.radius_label.setText(f'{radius:.4f}')
        if inflections:
            self.inflections_label.setText(str(inflections))
        else:
            self.inflections_label.setText('Немає')

    def move_curve(self):
        matrix = translation_matrix(self.curve_dx.value(), self.curve_dy.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def rotate_curve(self):
        matrix = rotation_matrix(self.curve_rotation_angle.value(), self.curve_rotation_x.value(), self.curve_rotation_y.value())
        self.drawing_area.model_matrix = multiply_matrices(self.drawing_area.model_matrix, matrix)
        self.drawing_area.update()

    def reset_curve_transformations(self):
        self.drawing_area.set_model_matrix(identity_matrix())
