import math
from PyQt6.QtWidgets import QWidget,QVBoxLayout,QFormLayout,QGroupBox,QPushButton,QComboBox,QCheckBox,QMessageBox
from transformations_3d import identity_3d,multiply_3d,translation_3d,rotation_3d


class Lab6PanelMixin:
    def create_surface_panel(self):
        self.surface_panel = QWidget()
        layout = QVBoxLayout(self.surface_panel)
        def group(title):
            box = QGroupBox(title); layout.addWidget(box); return QFormLayout(box)
        def spin(form,label,value,lo,hi):
            s = self.spin(value,lo,hi); form.addRow(label,s); return s
        def button(form,label,action):
            b = QPushButton(label); b.clicked.connect(action); form.addRow(b)
        f = group('Поверхня — часник')
        self.s_radius = spin(f,'Радіус R',3,0.2,10)
        self.s_step = spin(f,'Крок UV, °',10,3,30)
        button(f,'Побудувати',self.update_surface)
        f = group('Криволінійний контур')
        self.s_show = QCheckBox('Показувати контур'); self.s_show.setChecked(True); f.addRow(self.s_show)
        self.s_show.toggled.connect(self.update_surface)
        self.s_du = spin(f,'Зсув Δu, °',0,-360,360)
        self.s_dv = spin(f,'Зсув Δv, °',0,-50,50)
        self.s_angle = spin(f,'Кут, °',0,-360,360)
        button(f,'Перетворити контур',self.update_surface)
        f = group('Евклідові перетворення поверхні')
        self.s_shift = [spin(f,k,0,-20,20) for k in ('dx','dy','dz')]
        button(f,'Зсунути',self.move_surface)
        self.s_axis = QComboBox(); self.s_axis.addItems(['X','Y','Z']); f.addRow('Власна вісь',self.s_axis)
        self.s_rotation = spin(f,'Кут, °',45,-360,360)
        button(f,'Обернути',self.rotate_surface)
        f = group('Анімація')
        self.s_min = spin(f,'Мін. R',2,0.2,10)
        self.s_max = spin(f,'Макс. R',5,0.2,10)
        button(f,'Запустити',self.start_surface)
        button(f,'Зупинити',self.surface_timer.stop)
        button(f,'Відновити поверхню',self.reset_surface)
        layout.addStretch()

    def update_surface(self,*_):
        a = self.drawing_area
        a.surface_R = self.s_radius.value(); a.surface_step = self.s_step.value()
        a.surface_show = self.s_show.isChecked()
        a.surface_uv = tuple(math.radians(s.value()) for s in (self.s_du,self.s_dv,self.s_angle))
        a.update()

    def move_surface(self):
        a = self.drawing_area
        a.surface_matrix = multiply_3d(a.surface_matrix,translation_3d(*(s.value() for s in self.s_shift)))
        a.update()

    def rotate_surface(self):
        a = self.drawing_area
        a.surface_matrix = multiply_3d(rotation_3d(self.s_axis.currentText(),self.s_rotation.value()),a.surface_matrix)
        a.update()

    def start_surface(self):
        if self.s_min.value() >= self.s_max.value():
            QMessageBox.warning(self,'Анімація','Мінімум має бути меншим за максимум.'); return
        self.s_phase = 0
        self.surface_timer.start()

    def animate_surface(self):
        self.s_phase += 0.05
        lo,hi = sorted((self.s_min.value(),self.s_max.value()))
        self.s_radius.setValue(lo+(hi-lo)*(1-math.cos(self.s_phase))/2)
        self.update_surface()

    def reset_surface(self):
        self.surface_timer.stop()
        self.drawing_area.surface_matrix = identity_3d()
        for s,v in [(self.s_radius,3),(self.s_step,10),(self.s_du,0),(self.s_dv,0),(self.s_angle,0),(self.s_rotation,45),(self.s_min,2),(self.s_max,5)]+[(s,0) for s in self.s_shift]: s.setValue(v)
        self.s_axis.setCurrentIndex(0); self.s_show.setChecked(True)
        self.update_surface()
