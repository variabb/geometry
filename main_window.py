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
    QScrollArea
)

from drawing_area import DrawingArea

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

from styles import APP_STYLE
from geometry import create_model


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle(
            "Лінійні перетворення"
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

        scroll = QScrollArea()

        scroll.setWidgetResizable(True)
        scroll.setFixedWidth(390)

        panel = QWidget()

        self.panel_layout = QVBoxLayout(
            panel
        )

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

    def reset_all(self):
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

        self.drawing_area.update()