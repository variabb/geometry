APP_STYLE = """
QMainWindow {
    background: #f4f5f7;
}

QWidget {
    color: #202124;
    font-size: 14px;
}

QScrollArea {
    background: #ffffff;
    border: none;
}

QScrollArea > QWidget > QWidget {
    background: #ffffff;
}

QTabWidget::pane {
    border: 1px solid #cfd3d8;
    background: #ffffff;
}

QTabBar::tab {
    background: #e9ebee;
    color: #202124;

    border: 1px solid #cfd3d8;

    padding: 9px 11px;

    min-width: 65px;
}

QTabBar::tab:selected {
    background: #ffffff;
    font-weight: bold;
}

QLabel {
    color: #202124;
}

QGroupBox {
    background: #ffffff;

    border: 1px solid #d0d5da;
    border-radius: 7px;

    margin-top: 15px;

    padding: 12px;
    padding-top: 20px;

    font-weight: bold;
}

QGroupBox::title {
    subcontrol-origin: margin;

    left: 10px;

    padding: 0 5px;

    color: #202124;
}

QDoubleSpinBox {
    color: #202124;
    background: #ffffff;

    border: 1px solid #b9c0c7;
    border-radius: 5px;

    padding: 5px;

    min-height: 26px;
}

QDoubleSpinBox:focus {
    border: 2px solid #59636e;
}

QPushButton {
    color: #202124;
    background: #e9ecef;

    border: 1px solid #b9c0c7;
    border-radius: 6px;

    padding: 8px;

    min-height: 30px;
}

QPushButton:hover {
    background: #dde1e5;
}

QPushButton:pressed {
    background: #cfd4d9;
}
"""