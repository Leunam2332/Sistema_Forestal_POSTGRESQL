from __future__ import annotations

import sys
from pathlib import Path
from forestal_qt.pages.estudios_page import EstudiosPage

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QMainWindow,
    QPushButton,
    QStackedWidget,
    QVBoxLayout,
    QWidget,
)

PROJECT_ROOT = Path(__file__).resolve().parents[2]
BACKEND_PATH = PROJECT_ROOT / "03_backend"

for path in (PROJECT_ROOT, BACKEND_PATH):
    path_str = str(path)
    if path_str not in sys.path:
        sys.path.insert(0, path_str)

from forestal_backend.db.connection import test_connection


class SimplePage(QWidget):
    def __init__(self, title: str, description: str) -> None:
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(12)

        title_label = QLabel(title)
        title_label.setStyleSheet("font-size: 24px; font-weight: 700;")

        description_label = QLabel(description)
        description_label.setWordWrap(True)
        description_label.setStyleSheet("font-size: 14px; color: #444;")

        layout.addWidget(title_label)
        layout.addWidget(description_label)
        layout.addStretch()


class HomePage(QWidget):
    def __init__(self) -> None:
        super().__init__()

        layout = QVBoxLayout(self)
        layout.setContentsMargins(24, 24, 24, 24)
        layout.setSpacing(16)

        title = QLabel("🌿 Sistema Forestal PostgreSQL")
        title.setStyleSheet("font-size: 28px; font-weight: 700;")

        subtitle = QLabel(
            "Aplicación de escritorio para captura, validación y consolidación "
            "de información forestal."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet("font-size: 14px; color: #444;")

        self.connection_status = QLabel("Estado de conexión: pendiente")
        self.connection_status.setStyleSheet(
            "font-size: 13px; padding: 10px; background: #f4f4f4; border-radius: 8px;"
        )

        check_button = QPushButton("Probar conexión a PostgreSQL")
        check_button.clicked.connect(self.check_database_connection)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addWidget(self.connection_status)
        layout.addWidget(check_button, alignment=Qt.AlignLeft)
        layout.addStretch()

    def check_database_connection(self) -> None:
        ok, message = test_connection()
        self.connection_status.setText(message)

        if ok:
            self.connection_status.setStyleSheet(
                "font-size: 13px; padding: 10px; background: #e8f7e8; "
                "border: 1px solid #8fd18f; border-radius: 8px;"
            )
        else:
            self.connection_status.setStyleSheet(
                "font-size: 13px; padding: 10px; background: #fdeaea; "
                "border: 1px solid #e29b9b; border-radius: 8px;"
            )


class MainWindow(QMainWindow):
    def __init__(self) -> None:
        super().__init__()

        self.setWindowTitle("Sistema Forestal PostgreSQL")
        self.resize(1360, 820)

        self._setup_ui()
        self._apply_styles()

    def _setup_ui(self) -> None:
        central = QWidget()
        self.setCentralWidget(central)

        root_layout = QHBoxLayout(central)
        root_layout.setContentsMargins(0, 0, 0, 0)
        root_layout.setSpacing(0)

        sidebar = self._build_sidebar()
        content = self._build_content()

        root_layout.addWidget(sidebar)
        root_layout.addWidget(content, 1)

    def _build_sidebar(self) -> QWidget:
        frame = QFrame()
        frame.setObjectName("sidebar")
        frame.setFixedWidth(260)

        layout = QVBoxLayout(frame)
        layout.setContentsMargins(16, 16, 16, 16)
        layout.setSpacing(12)

        title = QLabel("Sistema Forestal")
        title.setStyleSheet("font-size: 20px; font-weight: 700; color: white;")

        subtitle = QLabel("Cliente Qt")
        subtitle.setStyleSheet("font-size: 12px; color: #cfd8dc;")

        self.menu = QListWidget()
        self.menu.setObjectName("menu")
        self.menu.setSpacing(6)

        sections = [
            "Inicio",
            "Estudios",
            "Resumen de sitios",
            "Captura",
            "Especies de interés",
            "Flora asociada",
            "Reportes",
        ]

        for section in sections:
            self.menu.addItem(QListWidgetItem(section))

        self.menu.setCurrentRow(0)
        self.menu.currentRowChanged.connect(self._change_page)

        layout.addWidget(title)
        layout.addWidget(subtitle)
        layout.addSpacing(10)
        layout.addWidget(self.menu, 1)

        return frame

    def _build_content(self) -> QWidget:
        container = QWidget()
        layout = QVBoxLayout(container)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        topbar = QFrame()
        topbar.setObjectName("topbar")
        topbar_layout = QHBoxLayout(topbar)
        topbar_layout.setContentsMargins(20, 14, 20, 14)

        self.page_title = QLabel("Inicio")
        self.page_title.setStyleSheet("font-size: 18px; font-weight: 600;")

        topbar_layout.addWidget(self.page_title)
        topbar_layout.addStretch()

        self.stack = QStackedWidget()
        self.stack.addWidget(HomePage())
        self.stack.addWidget(EstudiosPage())
        self.stack.addWidget(
            SimplePage(
                "Resumen de sitios",
                "Aquí se mostrará el resumen diario de sitios capturados "
                "y su estado.",
            )
        )
        self.stack.addWidget(
            SimplePage(
                "Captura",
                "Aquí vivirá el flujo principal de captura de datos del sistema.",
            )
        )
        self.stack.addWidget(
            SimplePage(
                "Especies de interés",
                "Aquí se administrará la base de datos de especies de interés.",
            )
        )
        self.stack.addWidget(
            SimplePage(
                "Flora asociada",
                "Aquí se administrará la base de datos y validación "
                "de flora asociada.",
            )
        )
        self.stack.addWidget(
            SimplePage(
                "Reportes",
                "Aquí se ubicarán las exportaciones y reportes rediseñados.",
            )
        )

        layout.addWidget(topbar)
        layout.addWidget(self.stack, 1)

        return container

    def _change_page(self, index: int) -> None:
        self.stack.setCurrentIndex(index)
        item = self.menu.item(index)
        self.page_title.setText(item.text() if item else "Sistema Forestal")

    def _apply_styles(self) -> None:
                        self.setStyleSheet(
            """
            QMainWindow {
                background: #f3f6fb;
                color: #111827;
            }

            QWidget {
                font-size: 10pt;
            }

            #sidebar {
                background: #1f2937;
            }

            #topbar {
                background: white;
                border-bottom: 1px solid #e5e7eb;
            }

            QListWidget#menu {
                background: transparent;
                border: none;
                color: white;
                outline: none;
                font-size: 10pt;
            }

            QListWidget#menu::item {
                background: transparent;
                border-radius: 8px;
                padding: 12px 10px;
                margin: 2px 0;
                color: white;
            }

            QListWidget#menu::item:selected {
                background: #374151;
                color: white;
            }

            QListWidget#menu::item:hover {
                background: #2b3647;
                color: white;
            }

            QLabel {
                color: #111827;
                background: transparent;
            }

            QGroupBox {
                color: #111827;
                font-weight: 600;
                border: 1px solid #d1d5db;
                border-radius: 10px;
                margin-top: 12px;
                padding: 12px;
                background: #ffffff;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 6px 0 6px;
                color: #374151;
                background: #ffffff;
            }

            QLineEdit,
            QTextEdit,
            QListWidget,
            QDateEdit,
            QDoubleSpinBox {
                background: #ffffff;
                color: #111827;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 8px;
                selection-background-color: #2563eb;
                selection-color: white;
            }

            QLineEdit:focus,
            QTextEdit:focus,
            QListWidget:focus,
            QDateEdit:focus,
            QDoubleSpinBox:focus {
                border: 1px solid #2563eb;
            }

            QListWidget {
                background: #ffffff;
            }

            QListWidget::item {
                color: #111827;
                padding: 8px;
                border-radius: 6px;
            }

            QListWidget::item:selected {
                background: #dbeafe;
                color: #111827;
            }

            QListWidget::item:hover {
                background: #eff6ff;
                color: #111827;
            }

            QPushButton {
                background: #2563eb;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 14px;
                font-weight: 600;
            }

            QPushButton:hover {
                background: #1d4ed8;
            }

            QPushButton:pressed {
                background: #1e40af;
            }

            QMessageBox {
                background: #ffffff;
            }

            QMessageBox QLabel {
                color: #111827;
                background: #ffffff;
                min-width: 280px;
            }

            QMessageBox QPushButton {
                min-width: 90px;
            }
            """
        )