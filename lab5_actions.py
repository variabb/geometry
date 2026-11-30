import math
from PyQt6.QtWidgets import QMessageBox
from geometry_3d import DEFAULT_BODY
from transformations_3d import identity_3d, multiply_3d, translation_3d, rotation_about


class Lab5ActionsMixin:
    def update_body(self, *_):
        self.drawing_area.body_parameters = tuple(s.value() for s in self.body_spins)
        self.drawing_area.update()

    def update_projection(self, *_):
        a = self.body_alpha_spin.value()
        self.drawing_area.body_alpha = a
        self.body_beta_label.setText(f'{math.degrees(math.asin(math.tan(math.radians(a)))):.3f}')
        self.drawing_area.update()

    def move_body(self):
        area = self.drawing_area
        area.body_matrix = multiply_3d(area.body_matrix, translation_3d(*(s.value() for s in self.body_shift)))
        area.update()

    def rotate_body(self, angle=None):
        area = self.drawing_area
        if angle is None or isinstance(angle, bool):
            angle = self.body_angle.value()
        center = (0, 0, area.body_parameters[2]/2)
        matrix = rotation_about(self.body_axis.currentText(), angle, center)
        area.body_matrix = multiply_3d(matrix, area.body_matrix)
        area.update()

    def start_body_animation(self):
        if self.body_min.value() >= self.body_max.value() or self.body_offset.value() == 0:
            QMessageBox.warning(self, 'Анімація', 'Задайте мінімум менший за максимум і ненульовий кут.')
            return
        self.body_phase = 0
        self.body_timer.start()

    def animate_body(self):
        self.body_phase += 0.05
        lo, hi = sorted((self.body_min.value(), self.body_max.value()))
        self.body_spins[2].setValue(lo+(hi-lo)*(1-math.cos(self.body_phase))/2)
        self.rotate_body(self.body_offset.value())

    def reset_body(self):
        self.body_timer.stop()
        self.drawing_area.body_matrix = identity_3d()
        for spin, value in zip(self.body_spins, DEFAULT_BODY):
            spin.setValue(value)
        self.body_alpha_spin.setValue(20.7)
        self.update_body()
        self.update_projection()
