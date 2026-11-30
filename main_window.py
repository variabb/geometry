import math
from PyQt6.QtWidgets import QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QScrollArea, QComboBox, QLabel, QDoubleSpinBox, QTabWidget, QPushButton
from PyQt6.QtCore import QTimer
from drawing_area import DrawingArea
from styles import APP_STYLE
from lab1_panel import Lab1PanelMixin
from lab1_actions import Lab1ActionsMixin
from lab2_panel import Lab2PanelMixin
from lab2_actions import Lab2ActionsMixin
from geometry import create_model
from geometry import DEFAULT_PARAMETERS
from transformations import identity_matrix

from lab3_panel import Lab3PanelMixin
from lab3_actions import Lab3ActionsMixin

from lab5_panel import Lab5PanelMixin
from lab5_actions import Lab5ActionsMixin

from lab6_panel import Lab6PanelMixin

class MainWindow(Lab6PanelMixin, Lab5PanelMixin, Lab5ActionsMixin, Lab3PanelMixin, Lab3ActionsMixin, Lab1PanelMixin, Lab1ActionsMixin, Lab2PanelMixin, Lab2ActionsMixin, QMainWindow):

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Геометричне моделювання та комп'ютерна графіка")
        self.resize(1400, 850)
        self.setStyleSheet(APP_STYLE)
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        main_layout = QHBoxLayout(central_widget)
        self.drawing_area = DrawingArea()
        main_layout.addWidget(self.drawing_area, 1)
        panel = QWidget()
        self.panel_layout = QVBoxLayout(panel)
        self.lab_selector = QComboBox()
        self.lab_selector.addItems(['ЛР №1 — Плоска деталь', 'ЛР №2 — Листок Декарта', 'ЛР №3–4 — Криволінійний контур', 'ЛР №5 — Проекціювання', 'ЛР №6 — Поверхні'])
        self.panel_layout.addWidget(QLabel('Лабораторна робота:'))
        self.panel_layout.addWidget(self.lab_selector)
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(390)
        scroll.setWidget(panel)
        main_layout.addWidget(scroll)
        self.tabs = QTabWidget()
        self.panel_layout.addWidget(self.tabs)
        self.create_model_tab()
        self.create_euclidean_tab()
        self.create_affine_tab()
        self.create_projective_tab()
        self.lab1_tabs = self.tabs
        self.create_curve_panel()
        self.panel_layout.addWidget(self.curve_panel)
        self.curve_panel.hide()
        self.contour_timer = QTimer(self)
        self.contour_timer.setInterval(30)
        self.contour_timer.timeout.connect(self.animate_contour)
        self.drawing_area.contour_edit_started.connect(self.contour_timer.stop)
        self.create_contour_panel()
        self.panel_layout.addWidget(self.contour_panel)
        self.contour_panel.hide()
        self.animation_timer = QTimer(self)
        self.animation_timer.setInterval(40)
        self.animation_timer.timeout.connect(self.animate_curve)
        self.animation_direction = 1
        self.animation_step = 0.03
        self.body_timer = QTimer(self)
        self.body_timer.setInterval(40)
        self.body_timer.timeout.connect(self.animate_body)
        self.create_body_panel()
        self.panel_layout.addWidget(self.body_panel)
        self.body_panel.hide()
        self.surface_timer = QTimer(self)
        self.surface_timer.setInterval(40)
        self.surface_timer.timeout.connect(self.animate_surface)
        self.create_surface_panel()
        self.panel_layout.addWidget(self.surface_panel)
        self.surface_panel.hide()
        self.lab_selector.currentIndexChanged.connect(self.change_lab)
        self.update_curve_lines()
        reset_button = QPushButton('Скинути все')
        reset_button.clicked.connect(self.reset_all)
        self.panel_layout.addWidget(reset_button)
        self.panel_layout.addStretch()

    def spin(self, value=0.0, minimum=-100.0, maximum=100.0):
        box = QDoubleSpinBox()
        box.setRange(minimum, maximum)
        box.setDecimals(3)
        box.setSingleStep(0.1)
        box.setValue(value)
        return box

    def change_lab(self, index):
        self.stop_animation()
        self.body_timer.stop()
        self.surface_timer.stop()
        self.contour_timer.stop()
        self.lab1_tabs.setVisible(index == 0)
        self.curve_panel.setVisible(index == 1)
        self.contour_panel.setVisible(index == 2)
        self.body_panel.setVisible(index == 3)
        self.surface_panel.setVisible(index == 4)
        self.drawing_area.drag_index = None
        self.drawing_area.set_mode(['model','curve','contour','body','surface'][index])

    def reset_all(self):
        self.reset_body()
        self.reset_surface()
        self.reset_contour()
        self.stop_animation()
        self.animation_direction = 1
        self.drawing_area.model_matrix = identity_matrix()
        self.drawing_area.scene_matrix = identity_matrix()
        self.central_radius.setValue(1.55)
        self.small_radius.setValue(0.55)
        self.half_width.setValue(4.6)
        self.notch_depth.setValue(0.65)
        from geometry import DEFAULT_PARAMETERS
        self.drawing_area.model_parameters = DEFAULT_PARAMETERS.copy()
        self.drawing_area.set_model(create_model(self.drawing_area.model_parameters))
        self.curve_a_spin.setValue(2.0)
        self.drawing_area.set_curve_parameter(2.0)
        self.drawing_area.update()
