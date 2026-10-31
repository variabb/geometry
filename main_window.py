import math
from PyQt6.QtWidgets import (
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QFormLayout,
    QTabWidget,
    QDoubleSpinBox,
    QPushButton,
    QGroupBox,
    QScrollArea,
    QComboBox,
    QLabel,
    QCheckBox,
)
from PyQt6.QtCore import QTimer
from drawing_area import DrawingArea
from curves import descartes_point

from transformations import (
    translation_matrix,
    rotation_matrix,
    scaling_matrix,
    point_symmetry_matrix,
    affine_matrix,
    projective_matrix,
    identity_matrix,
    multiply_matrices
)
from curve_calculations import (
    loop_length,
    loop_area,
    curvature_radius,
    inflection_points
)
from styles import APP_STYLE
from geometry import create_model


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Геометричне моделювання та комп'ютерна графіка"
        )

        self.resize(
            1400,
            850
        )

        self.setStyleSheet(
            APP_STYLE
        )

        central_widget = QWidget()

        self.setCentralWidget(
            central_widget
        )

        main_layout = QHBoxLayout(
            central_widget
        )

        self.drawing_area = DrawingArea()

        main_layout.addWidget(
            self.drawing_area,
            1
        )
        panel = QWidget()

        self.panel_layout = QVBoxLayout(
            panel
        )
        self.lab_selector = QComboBox()
        self.lab_selector.addItems([
            "ЛР №1 — Плоска деталь",
            "ЛР №2 — Листок Декарта"
        ])

        self.panel_layout.addWidget(
            QLabel("Лабораторна робота:")
        )
        self.panel_layout.addWidget(self.lab_selector)

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(390)



        scroll.setWidget(panel)

        main_layout.addWidget(scroll)

        self.tabs = QTabWidget()

        self.panel_layout.addWidget(
            self.tabs
        )

        self.create_model_tab()
        self.create_euclidean_tab()
        self.create_affine_tab()
        self.create_projective_tab()
        self.lab1_tabs = self.tabs

        self.curve_panel = QWidget()
        curve_layout = QVBoxLayout(self.curve_panel)

        curve_group = QGroupBox("Параметри листка Декарта")
        curve_form = QFormLayout(curve_group)

        self.curve_a_spin = self.spin(
            value=2.0,
            minimum=0.1,
            maximum=20.0
        )

        curve_form.addRow(
            "Параметр a:",
            self.curve_a_spin
        )

        curve_button = QPushButton("Побудувати криву")
        curve_button.clicked.connect(self.update_curve)
        curve_form.addRow(curve_button)
        curve_layout.addWidget(curve_group)
        animation_group = QGroupBox("Анімація")
        animation_layout = QHBoxLayout(animation_group)

        self.start_animation_button = QPushButton("▶ Запустити")
        self.stop_animation_button = QPushButton("■ Зупинити")

        self.start_animation_button.clicked.connect(
            self.start_animation
        )
        self.stop_animation_button.clicked.connect(
            self.stop_animation
        )

        animation_layout.addWidget(self.start_animation_button)
        animation_layout.addWidget(self.stop_animation_button)

        curve_layout.addWidget(animation_group)

        # Дотична та нормаль
        lines_group = QGroupBox("Дотична та нормаль")
        lines_form = QFormLayout(lines_group)

        self.curve_t_spin = self.spin(
            value=0.5,
            minimum=-20.0,
            maximum=20.0
        )
        self.curve_t_spin.setSingleStep(0.1)

        self.tangent_checkbox = QCheckBox("Показати дотичну")
        self.normal_checkbox = QCheckBox("Показати нормаль")
        self.asymptote_checkbox = QCheckBox("Показати асимптоту")

        self.point_label = QLabel("")

        lines_form.addRow("Параметр t:", self.curve_t_spin)
        lines_form.addRow(self.tangent_checkbox)
        lines_form.addRow(self.normal_checkbox)
        lines_form.addRow(self.asymptote_checkbox)
        lines_form.addRow("Точка:", self.point_label)

        curve_layout.addWidget(lines_group)

        # Математичні характеристики кривої
        calculations_group = QGroupBox("Обчислення")
        calculations_form = QFormLayout(calculations_group)

        self.length_label = QLabel("—")
        self.area_label = QLabel("—")
        self.radius_label = QLabel("—")
        self.inflections_label = QLabel("—")

        calculations_form.addRow(
            "Довжина петлі:", self.length_label
        )
        calculations_form.addRow(
            "Площа петлі:", self.area_label
        )
        calculations_form.addRow(
            "Радіус кривини:", self.radius_label
        )
        calculations_form.addRow(
            "Точки перегину:", self.inflections_label
        )

        calculate_button = QPushButton("Обчислити")
        calculate_button.clicked.connect(
            self.calculate_curve_properties
        )

        calculations_form.addRow(calculate_button)
        curve_layout.addWidget(calculations_group)

        # Евклідові перетворення листка Декарта
        transform_group = QGroupBox("Евклідові перетворення")
        transform_layout = QVBoxLayout(transform_group)

        # Зсув
        move_group = QGroupBox("Зсув")
        move_form = QFormLayout(move_group)

        self.curve_dx = self.spin()
        self.curve_dy = self.spin()

        move_form.addRow("dx:", self.curve_dx)
        move_form.addRow("dy:", self.curve_dy)

        move_button = QPushButton("Зсунути криву")
        move_button.clicked.connect(self.move_curve)
        move_form.addRow(move_button)

        transform_layout.addWidget(move_group)

        # Обертання
        rotate_group = QGroupBox("Обертання навколо точки")
        rotate_form = QFormLayout(rotate_group)

        self.curve_rotation_x = self.spin()
        self.curve_rotation_y = self.spin()
        self.curve_rotation_angle = self.spin(
            value=0,
            minimum=-360,
            maximum=360
        )

        rotate_form.addRow("Центр X:", self.curve_rotation_x)
        rotate_form.addRow("Центр Y:", self.curve_rotation_y)
        rotate_form.addRow("Кут, °:", self.curve_rotation_angle)

        rotate_button = QPushButton("Обернути криву")
        rotate_button.clicked.connect(self.rotate_curve)
        rotate_form.addRow(rotate_button)

        transform_layout.addWidget(rotate_group)

        # Скидання перетворень
        reset_curve_button = QPushButton("Скинути перетворення")
        reset_curve_button.clicked.connect(
            self.reset_curve_transformations
        )

        transform_layout.addWidget(reset_curve_button)
        curve_layout.addWidget(transform_group)

        self.curve_t_spin.valueChanged.connect(
            self.update_curve_lines
        )
        self.tangent_checkbox.toggled.connect(
            self.update_curve_lines
        )
        self.normal_checkbox.toggled.connect(
            self.update_curve_lines
        )
        self.asymptote_checkbox.toggled.connect(
            self.drawing_area.set_show_asymptote
        )


        curve_layout.addStretch()

        self.panel_layout.addWidget(self.curve_panel)
        self.curve_panel.hide()
        self.animation_timer = QTimer(self)
        self.animation_timer.setInterval(40)
        self.animation_timer.timeout.connect(self.animate_curve)

        self.animation_direction = 1
        self.animation_step = 0.03

        self.lab_selector.currentIndexChanged.connect(
            self.change_lab
        )
        self.update_curve_lines()
        reset_button = QPushButton(
            "Скинути все"
        )

        reset_button.clicked.connect(
            self.reset_all
        )

        self.panel_layout.addWidget(
            reset_button
        )

        self.panel_layout.addStretch()

    def spin(
            self,
            value=0.0,
            minimum=-100.0,
            maximum=100.0
    ):

        box = QDoubleSpinBox()

        box.setRange(
            minimum,
            maximum
        )

        box.setDecimals(3)

        box.setSingleStep(0.1)

        box.setValue(value)

        return box

    def create_model_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)

        info = QGroupBox(
            "Параметри деталі"
        )

        form = QFormLayout(info)

        self.central_radius = self.spin(
            1.55,
            0.2,
            4
        )

        self.small_radius = self.spin(
            0.55,
            0.1,
            2
        )

        self.half_width = self.spin(
            4.6,
            2,
            8
        )

        self.notch_depth = self.spin(
            0.65,
            0.1,
            2
        )

        form.addRow(
            "Радіус центру:",
            self.central_radius
        )

        form.addRow(
            "Радіус малих отворів:",
            self.small_radius
        )

        form.addRow(
            "Половина ширини:",
            self.half_width
        )

        form.addRow(
            "Глибина вирізу:",
            self.notch_depth
        )

        layout.addWidget(info)

        button = QPushButton(
            "Змінити деталь"
        )


        button.clicked.connect(
            self.update_model
        )

        layout.addWidget(button)

        layout.addStretch()

        self.tabs.addTab(
            tab,
            "Деталь"
        )


    def create_euclidean_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)

        move_group = QGroupBox(
            "Зсув"
        )

        move_form = QFormLayout(
            move_group
        )

        self.dx = self.spin()
        self.dy = self.spin()

        move_form.addRow(
            "dx:",
            self.dx
        )

        move_form.addRow(
            "dy:",
            self.dy
        )

        move_button = QPushButton(
            "Зсунути"
        )

        move_button.clicked.connect(
            self.apply_translation
        )

        move_form.addRow(
            move_button
        )

        layout.addWidget(
            move_group
        )


        rotation_group = QGroupBox(
            "Обертання навколо точки"
        )

        rotation_form = QFormLayout(
            rotation_group
        )

        self.rotation_x = self.spin()
        self.rotation_y = self.spin()

        self.rotation_angle = self.spin(
            0,
            -360,
            360
        )

        rotation_form.addRow(
            "Центр X:",
            self.rotation_x
        )

        rotation_form.addRow(
            "Центр Y:",
            self.rotation_y
        )

        rotation_form.addRow(
            "Кут, °:",
            self.rotation_angle
        )

        rotation_button = QPushButton(
            "Обернути"
        )

        rotation_button.clicked.connect(
            self.apply_rotation
        )

        rotation_form.addRow(
            rotation_button
        )

        layout.addWidget(
            rotation_group
        )

        layout.addStretch()

        self.tabs.addTab(
            tab,
            "Евклідові"
        )


    def create_affine_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)


        scale_group = QGroupBox(
            "Масштабування"
        )

        form = QFormLayout(
            scale_group
        )

        self.sx = self.spin(
            1,
            -10,
            10
        )

        self.sy = self.spin(
            1,
            -10,
            10
        )

        self.scale_x = self.spin()
        self.scale_y = self.spin()

        form.addRow(
            "Sx:",
            self.sx
        )

        form.addRow(
            "Sy:",
            self.sy
        )

        form.addRow(
            "Центр X:",
            self.scale_x
        )

        form.addRow(
            "Центр Y:",
            self.scale_y
        )

        button = QPushButton(
            "Масштабувати"
        )

        button.clicked.connect(
            self.apply_scaling
        )

        form.addRow(button)

        layout.addWidget(
            scale_group
        )


        symmetry_group = QGroupBox(
            "Симетрія відносно точки"
        )

        form = QFormLayout(
            symmetry_group
        )

        self.symmetry_x = self.spin()
        self.symmetry_y = self.spin()

        form.addRow(
            "X:",
            self.symmetry_x
        )

        form.addRow(
            "Y:",
            self.symmetry_y
        )

        button = QPushButton(
            "Виконати симетрію"
        )

        button.clicked.connect(
            self.apply_symmetry
        )

        form.addRow(button)

        layout.addWidget(
            symmetry_group
        )

        affine_group = QGroupBox(
            "Новий афінний базис"
        )

        form = QFormLayout(
            affine_group
        )

        self.affine_xx = self.spin(1)
        self.affine_xy = self.spin(0)

        self.affine_yx = self.spin(0)
        self.affine_yy = self.spin(1)

        self.affine_ox = self.spin(0)
        self.affine_oy = self.spin(0)

        form.addRow(
            "Xx:",
            self.affine_xx
        )

        form.addRow(
            "Xy:",
            self.affine_xy
        )

        form.addRow(
            "Yx:",
            self.affine_yx
        )

        form.addRow(
            "Yy:",
            self.affine_yy
        )

        form.addRow(
            "Ox:",
            self.affine_ox
        )

        form.addRow(
            "Oy:",
            self.affine_oy
        )

        button = QPushButton(
            "Застосувати афінне"
        )

        button.clicked.connect(
            self.apply_affine
        )

        form.addRow(button)

        layout.addWidget(
            affine_group
        )

        layout.addStretch()

        self.tabs.addTab(
            tab,
            "Афінні"
        )
    def create_projective_tab(self):

        tab = QWidget()

        layout = QVBoxLayout(tab)

        group = QGroupBox(
            "Проективна система координат"
        )

        form = QFormLayout(
            group
        )

        # Xend

        self.proj_xx = self.spin(10)
        self.proj_xy = self.spin(0)
        self.proj_wx = self.spin(
            1,
            0.01,
            100
        )


        self.proj_yx = self.spin(0)
        self.proj_yy = self.spin(10)
        self.proj_wy = self.spin(
            1,
            0.01,
            100
        )


        self.proj_ox = self.spin(0)
        self.proj_oy = self.spin(0)
        self.proj_w0 = self.spin(
            10,
            0.01,
            100
        )

        form.addRow(
            "Xend X:",
            self.proj_xx
        )

        form.addRow(
            "Xend Y:",
            self.proj_xy
        )

        form.addRow(
            "wx:",
            self.proj_wx
        )

        form.addRow(
            "Yend X:",
            self.proj_yx
        )

        form.addRow(
            "Yend Y:",
            self.proj_yy
        )

        form.addRow(
            "wy:",
            self.proj_wy
        )

        form.addRow(
            "O X:",
            self.proj_ox
        )

        form.addRow(
            "O Y:",
            self.proj_oy
        )

        form.addRow(
            "w0:",
            self.proj_w0
        )

        button = QPushButton(
            "Застосувати проективне"
        )

        button.clicked.connect(
            self.apply_projective
        )

        form.addRow(button)

        layout.addWidget(group)

        layout.addStretch()

        self.tabs.addTab(
            tab,
            "Проективні"
        )

    def update_model(self):
        parameters = (
            self.drawing_area.model_parameters.copy()
        )

        parameters["central_radius"] = (
            self.central_radius.value()
        )

        parameters["small_radius"] = (
            self.small_radius.value()
        )

        parameters["body_half_width"] = (
            self.half_width.value()
        )

        parameters["top_notch_depth"] = (
            self.notch_depth.value()
        )

        # Щоб нижній виріз змінювався разом
        # із верхнім
        parameters["bottom_notch_depth"] = (
            self.notch_depth.value()
        )

        self.drawing_area.model_parameters = parameters

        self.drawing_area.set_model(
            create_model(parameters)
        )

    def apply_translation(self):

        matrix = translation_matrix(
            self.dx.value(),
            self.dy.value()
        )

        self.drawing_area.model_matrix = (
            multiply_matrices(
                self.drawing_area.model_matrix,
                matrix
            )
        )

        self.drawing_area.update()

    def apply_rotation(self):

        matrix = rotation_matrix(
            self.rotation_angle.value(),
            self.rotation_x.value(),
            self.rotation_y.value()
        )

        self.drawing_area.model_matrix = (
            multiply_matrices(
                self.drawing_area.model_matrix,
                matrix
            )
        )

        self.drawing_area.update()

    def apply_scaling(self):

        matrix = scaling_matrix(
            self.sx.value(),
            self.sy.value(),
            self.scale_x.value(),
            self.scale_y.value()
        )

        self.drawing_area.model_matrix = (
            multiply_matrices(
                self.drawing_area.model_matrix,
                matrix
            )
        )

        self.drawing_area.update()

    def apply_symmetry(self):

        matrix = point_symmetry_matrix(
            self.symmetry_x.value(),
            self.symmetry_y.value()
        )

        self.drawing_area.model_matrix = (
            multiply_matrices(
                self.drawing_area.model_matrix,
                matrix
            )
        )

        self.drawing_area.update()

    def apply_affine(self):

        matrix = affine_matrix(
            self.affine_xx.value(),
            self.affine_xy.value(),

            self.affine_yx.value(),
            self.affine_yy.value(),

            self.affine_ox.value(),
            self.affine_oy.value()
        )

        self.drawing_area.set_scene_matrix(
            matrix
        )

    def apply_projective(self):

        matrix = projective_matrix(

            self.proj_xx.value(),
            self.proj_xy.value(),

            self.proj_yx.value(),
            self.proj_yy.value(),

            self.proj_ox.value(),
            self.proj_oy.value(),

            self.proj_wx.value(),
            self.proj_wy.value(),
            self.proj_w0.value()
        )

        self.drawing_area.set_scene_matrix(
            matrix
        )

    def change_lab(self, index):
        self.stop_animation()
        if index == 0:
            self.curve_panel.hide()
            self.lab1_tabs.show()
            self.drawing_area.set_mode("model")

        else:
            self.lab1_tabs.hide()
            self.curve_panel.show()
            self.drawing_area.set_mode("curve")

    def update_curve(self):
        self.drawing_area.set_curve_parameter(
            self.curve_a_spin.value()
        )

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
            self.point_label.setText(
                "Точка не визначена"
            )
        else:
            x, y = point
            self.point_label.setText(
                f"({x:.3f}; {y:.3f})"
            )

        self.drawing_area.set_curve_lines(
            t,
            self.tangent_checkbox.isChecked(),
            self.normal_checkbox.isChecked()
        )

    def calculate_curve_properties(self):
        a = self.curve_a_spin.value()
        t = self.curve_t_spin.value()

        length = loop_length(a)
        area = loop_area(a)
        radius = curvature_radius(t, a)
        inflections = inflection_points(a)

        self.length_label.setText(f"{length:.4f}")
        self.area_label.setText(f"{area:.4f}")

        if radius is None:
            self.radius_label.setText("Не визначений")
        elif math.isinf(radius):
            self.radius_label.setText("∞")
        else:
            self.radius_label.setText(f"{radius:.4f}")

        if inflections:
            self.inflections_label.setText(
                str(inflections)
            )
        else:
            self.inflections_label.setText("Немає")

    def move_curve(self):
        matrix = translation_matrix(
            self.curve_dx.value(),
            self.curve_dy.value()
        )

        self.drawing_area.model_matrix = multiply_matrices(
            self.drawing_area.model_matrix,
            matrix
        )

        self.drawing_area.update()

    def rotate_curve(self):
        matrix = rotation_matrix(
            self.curve_rotation_angle.value(),
            self.curve_rotation_x.value(),
            self.curve_rotation_y.value()
        )

        self.drawing_area.model_matrix = multiply_matrices(
            self.drawing_area.model_matrix,
            matrix
        )

        self.drawing_area.update()

    def reset_curve_transformations(self):
        self.drawing_area.set_model_matrix(
            identity_matrix()
        )

    def reset_all(self):
        self.stop_animation()
        self.animation_direction = 1
        self.drawing_area.model_matrix = (
            identity_matrix()
        )

        self.drawing_area.scene_matrix = (
            identity_matrix()
        )
        self.central_radius.setValue(1.55)
        self.small_radius.setValue(0.55)
        self.half_width.setValue(4.6)
        self.notch_depth.setValue(0.65)

        from geometry import DEFAULT_PARAMETERS

        self.drawing_area.model_parameters = (
            DEFAULT_PARAMETERS.copy()
        )

        self.drawing_area.set_model(
            create_model(
                self.drawing_area.model_parameters
            )
        )
        self.curve_a_spin.setValue(2.0)
        self.drawing_area.set_curve_parameter(2.0)

        self.drawing_area.update()