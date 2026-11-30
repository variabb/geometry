from PyQt6.QtWidgets import QWidget, QVBoxLayout, QFormLayout, QGroupBox, QPushButton, QComboBox, QLabel
from geometry_3d import DEFAULT_BODY


class Lab5PanelMixin:
    def create_body_panel(self):
        self.body_panel = QWidget()
        layout = QVBoxLayout(self.body_panel)
        def group(title):
            box = QGroupBox(title)
            layout.addWidget(box)
            return QFormLayout(box)
        def button(form, title, action):
            b = QPushButton(title)
            b.clicked.connect(action)
            form.addRow(b)
        form = group('Розміри будинку')
        self.body_spins = []
        for label, value in zip(('Ширина', 'Глибина', 'Висота стін', 'Висота даху'), DEFAULT_BODY):
            spin = self.spin(value, 0.2, 15)
            self.body_spins.append(spin)
            form.addRow(label, spin)
            spin.valueChanged.connect(self.update_body)
        form = group('Диметрія на y = 0')
        self.body_alpha_spin = self.spin(20.7, 1, 44)
        form.addRow('Кут α, °', self.body_alpha_spin)
        self.body_beta_label = QLabel()
        form.addRow('Кут β, °', self.body_beta_label)
        self.body_alpha_spin.valueChanged.connect(self.update_projection)
        form = group('Евклідові перетворення')
        self.body_shift = [self.spin(0, -20, 20) for _ in range(3)]
        for label, spin in zip(('dx', 'dy', 'dz'), self.body_shift):
            form.addRow(label, spin)
        button(form, 'Зсунути', self.move_body)
        self.body_axis = QComboBox()
        self.body_axis.addItems(['X', 'Y', 'Z'])
        self.body_angle = self.spin(45, -360, 360)
        form.addRow('Власна вісь', self.body_axis)
        form.addRow('Кут, °', self.body_angle)
        button(form, 'Обернути', self.rotate_body)
        form = group('Анімація')
        self.body_min = self.spin(2, 0.2, 15)
        self.body_max = self.spin(5, 0.2, 15)
        self.body_offset = self.spin(1, -30, 30)
        form.addRow('Мін. висота стін', self.body_min)
        form.addRow('Макс. висота стін', self.body_max)
        form.addRow('Обертання за кадр, °', self.body_offset)
        button(form, 'Запустити', self.start_body_animation)
        button(form, 'Зупинити', self.body_timer.stop)
        button(form, 'Відновити будинок', self.reset_body)
        layout.addStretch()
        self.update_projection()
