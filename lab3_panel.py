from PyQt6.QtWidgets import QWidget,QVBoxLayout,QFormLayout,QGroupBox,QCheckBox,QPushButton,QLabel

class Lab3PanelMixin:
    def create_contour_panel(self):
        self.contour_panel = QWidget()
        layout = QVBoxLayout(self.contour_panel)
        group = QGroupBox('Криволінійний контур')
        form = QFormLayout(group)
        self.polygon_checkbox = QCheckBox('Показати характеристичні ламані')
        self.polygon_checkbox.setChecked(True)
        self.tension_spin = self.spin(1,0,3)
        self.steps_spin = self.spin(60,10,200)
        self.steps_spin.setDecimals(0)
        self.steps_spin.setSingleStep(10)
        form.addRow(self.polygon_checkbox)
        form.addRow('Коефіцієнт дотичних',self.tension_spin)
        form.addRow('Кількість відрізків',self.steps_spin)
        self.polygon_checkbox.toggled.connect(self.update_contour)
        self.tension_spin.valueChanged.connect(self.update_contour)
        self.steps_spin.valueChanged.connect(self.update_contour)
        layout.addWidget(group)
        group = QGroupBox('Анімація')
        form = QFormLayout(group)
        for label,action in [('Запустити',self.start_contour_animation),('Зупинити',self.contour_timer.stop),('Відновити контур',self.reset_contour)]:
            button = QPushButton(label)
            button.clicked.connect(action)
            form.addRow(button)
        layout.addWidget(group)
        group = QGroupBox('Евклідові перетворення')
        form = QFormLayout(group)
        for attr,label,value in [('contour_dx','dx',1),('contour_dy','dy',1),('contour_angle','Кут, °',45),('contour_px','Центр X',0),('contour_py','Центр Y',0)]:
            spin = self.spin(value,-360,360)
            setattr(self,attr,spin)
            form.addRow(label,spin)
        for label,action in [('Зсунути',self.move_contour),('Обернути',self.rotate_contour),('Скинути перетворення',self.drawing_area.reset_transformations)]:
            button = QPushButton(label)
            button.clicked.connect(action)
            form.addRow(button)
        layout.addWidget(group)
