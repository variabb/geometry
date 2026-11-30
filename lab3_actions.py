from contour_geometry import create_contour, interpolate, target_contour
from contour_smoothness import find_nodes, initial_smooth_nodes, enforce_smoothness
from transformations import translation_matrix, rotation_matrix, multiply_matrices, identity_matrix

class Lab3ActionsMixin:
    def update_contour(self):
        area = self.drawing_area
        area.show_polygon = self.polygon_checkbox.isChecked()
        area.contour_tension = self.tension_spin.value()
        area.contour_steps = int(self.steps_spin.value())
        area.update()

    def start_contour_animation(self):
        self.morph_start = self.drawing_area.contour_points.copy()
        self.morph_end = target_contour(self.morph_start)
        enforce_smoothness(self.morph_end,self.drawing_area.contour_nodes,self.drawing_area.smooth_nodes)
        self.morph_frame = 0
        self.contour_timer.start()

    def animate_contour(self):
        self.morph_frame += 1
        self.drawing_area.contour_points = interpolate(self.morph_start,self.morph_end,min(1,self.morph_frame/100))
        self.drawing_area.update()
        if self.morph_frame >= 100:
            self.contour_timer.stop()

    def move_contour(self):
        self.apply_contour_matrix(translation_matrix(self.contour_dx.value(),self.contour_dy.value()))

    def rotate_contour(self):
        self.apply_contour_matrix(rotation_matrix(self.contour_angle.value(),self.contour_px.value(),self.contour_py.value()))

    def apply_contour_matrix(self,matrix):
        area = self.drawing_area
        area.set_model_matrix(multiply_matrices(area.model_matrix,matrix))

    def reset_contour(self):
        self.contour_timer.stop()
        area = self.drawing_area
        area.contour_points,area.contour_segments = create_contour()
        area.contour_nodes = find_nodes(area.contour_segments)
        area.smooth_nodes = initial_smooth_nodes(area.contour_points,area.contour_nodes)
        enforce_smoothness(area.contour_points,area.contour_nodes,area.smooth_nodes)
        area.drag_index = None
        if area.mode == 'contour':
            area.set_model_matrix(identity_matrix())
        self.tension_spin.setValue(1)
        self.steps_spin.setValue(60)
        self.polygon_checkbox.setChecked(True)
        self.update_contour()
