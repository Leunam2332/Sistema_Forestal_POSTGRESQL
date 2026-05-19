from __future__ import annotations

import sys
from pathlib import Path

from PySide6.QtCore import QDate, QEvent, Qt
from PySide6.QtGui import QStandardItem, QStandardItemModel
from PySide6.QtWidgets import (
    QCheckBox,
    QComboBox,
    QDateEdit,
    QDoubleSpinBox,
    QFormLayout,
    QFrame,
    QGridLayout,
    QGroupBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QScrollArea,
    QSpinBox,
    QVBoxLayout,
    QWidget,
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]
BACKEND_PATH = PROJECT_ROOT / "03_backend"

for path in (PROJECT_ROOT, BACKEND_PATH):
    path_str = str(path)
    if path_str not in sys.path:
        sys.path.insert(0, path_str)

from forestal_backend.services.especies_interes_service import EspeciesInteresService
from forestal_backend.services.estudios_service import EstudioCreate, EstudiosService


class CheckableComboBox(QComboBox):
    """QComboBox con ítems seleccionables mediante checkboxes para multi-selección."""

    def __init__(self, placeholder: str = "Selecciona especies...", parent=None) -> None:
        super().__init__(parent)
        self._placeholder = placeholder
        self._block_hide_popup = False
        self._model = QStandardItemModel(self)
        self.setModel(self._model)
        self.setEditable(True)
        self.setInsertPolicy(QComboBox.NoInsert)
        self.lineEdit().setReadOnly(True)
        self.lineEdit().setPlaceholderText(placeholder)
        self.lineEdit().setText(placeholder)
        self.lineEdit().installEventFilter(self)
        self._model.itemChanged.connect(self._update_display)
        self.view().pressed.connect(self._toggle_item_from_view)

    def add_check_item(self, text: str, user_data) -> None:
        item = QStandardItem(text)
        item.setData(user_data, Qt.UserRole)
        item.setCheckable(True)
        item.setCheckState(Qt.Unchecked)
        item.setEditable(False)
        self._model.appendRow(item)

    def checked_data(self) -> list[int]:
        result = []
        for i in range(self._model.rowCount()):
            item = self._model.item(i)
            if item and item.checkState() == Qt.Checked:
                result.append(item.data(Qt.UserRole))
        return result

    def set_checked_data(self, selected_ids: set[int]) -> None:
        for i in range(self._model.rowCount()):
            item = self._model.item(i)
            if item:
                state = Qt.Checked if item.data(Qt.UserRole) in selected_ids else Qt.Unchecked
                item.setCheckState(state)
        self._update_display()

    def clear_checks(self) -> None:
        for i in range(self._model.rowCount()):
            item = self._model.item(i)
            if item:
                item.setCheckState(Qt.Unchecked)
        self._update_display()

    def _toggle_item_from_view(self, index) -> None:
        item = self._model.itemFromIndex(index)
        if not item:
            return

        new_state = Qt.Unchecked if item.checkState() == Qt.Checked else Qt.Checked
        item.setCheckState(new_state)
        self._block_hide_popup = True
        self._update_display()

    def _update_display(self) -> None:
        names = []
        for i in range(self._model.rowCount()):
            item = self._model.item(i)
            if item and item.checkState() == Qt.Checked:
                names.append(item.text())
        count = len(names)
        if count == 0:
            self.lineEdit().setText(self._placeholder)
        elif count <= 2:
            self.lineEdit().setText(", ".join(names))
        else:
            self.lineEdit().setText(f"{count} especies seleccionadas")

    def hidePopup(self) -> None:
        if self._block_hide_popup:
            self._block_hide_popup = False
            return
        super().hidePopup()
        self._update_display()

    def eventFilter(self, source, event) -> bool:
        if source is self.lineEdit() and event.type() == QEvent.KeyPress:
            return True
        return super().eventFilter(source, event)


class EstudiosPage(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.service = EstudiosService()
        self.especies_service = EspeciesInteresService()
        self._setup_ui()
        self._cargar_catalogo_especies()
        self._refresh_data()

    def _setup_ui(self) -> None:
        self.setStyleSheet(
            """
            QWidget {
                color: #111827;
                background: #ffffff;
            }

            QScrollArea {
                background: #ffffff;
                border: none;
            }

            QGroupBox {
                background: #ffffff;
                border: 1px solid #dbe3ef;
                border-radius: 12px;
                margin-top: 12px;
                padding: 14px;
                font-weight: 600;
            }

            QGroupBox::title {
                subcontrol-origin: margin;
                left: 12px;
                padding: 0 8px;
                background: #ffffff;
                color: #1f3b64;
            }

            QLineEdit,
            QDateEdit,
            QDoubleSpinBox,
            QSpinBox,
            QComboBox {
                background: #ffffff;
                border: 1px solid #cfd8e3;
                border-radius: 8px;
                padding: 8px;
                color: #111827;
            }

            QLineEdit:focus,
            QDateEdit:focus,
            QDoubleSpinBox:focus,
            QSpinBox:focus,
            QComboBox:focus {
                border: 1px solid #2563eb;
            }

            QComboBox::drop-down {
                border: none;
                width: 24px;
            }

            QComboBox QAbstractItemView {
                background: #ffffff;
                border: 1px solid #cfd8e3;
                selection-background-color: #dbeafe;
                selection-color: #111827;
                color: #111827;
            }

            QPushButton {
                background: #2563eb;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 10px 18px;
                font-weight: 600;
                font-size: 10pt;
                min-height: 28px;
                min-width: 120px;
            }

            QPushButton:hover {
                background: #1d4ed8;
                color: #ffffff;
            }

            QPushButton:pressed {
                background: #1e40af;
                color: #ffffff;
            }

            QPushButton[objectName="dangerButton"] {
                background: #dc2626;
                color: #ffffff;
            }

            QPushButton[objectName="dangerButton"]:hover {
                background: #b91c1c;
                color: #ffffff;
            }

            QPushButton[objectName="dangerButton"]:pressed {
                background: #991b1b;
                color: #ffffff;
            }
            """
        )

        outer_layout = QVBoxLayout(self)
        outer_layout.setContentsMargins(0, 0, 0, 0)
        outer_layout.setSpacing(0)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.NoFrame)
        scroll.setStyleSheet("background: #ffffff;")

        content = QWidget()
        scroll.setWidget(content)
        outer_layout.addWidget(scroll)

        root = QVBoxLayout(content)
        root.setContentsMargins(20, 20, 20, 20)
        root.setSpacing(16)
        root.setAlignment(Qt.AlignTop)

        title = QLabel("Estudios")
        title.setStyleSheet("font-size: 28px; font-weight: 700; color: #0f172a;")

        subtitle = QLabel(
            "Gestiona los estudios, las especies de interés y la distribución "
            "de superficies por rodal."
        )
        subtitle.setWordWrap(True)
        subtitle.setStyleSheet("font-size: 14px; color: #475569; background: transparent;")

        self.estudio_activo_label = QLabel("Estudio activo actual: Ninguno")
        self.estudio_activo_label.setStyleSheet(
            "font-size: 14px; padding: 12px; background: #eef6ff; "
            "border: 1px solid #bfdbfe; border-radius: 10px;"
        )

        actions_layout = QHBoxLayout()
        actions_layout.setSpacing(10)

        _btn_primary = (
            "QPushButton { background: #2563eb; color: #ffffff; border: none; "
            "border-radius: 8px; padding: 10px 18px; font-weight: 600; font-size: 10pt; "
            "min-height: 28px; min-width: 120px; } "
            "QPushButton:hover { background: #1d4ed8; } "
            "QPushButton:pressed { background: #1e40af; }"
        )
        _btn_danger = (
            "QPushButton { background: #dc2626; color: #ffffff; border: none; "
            "border-radius: 8px; padding: 10px 18px; font-weight: 600; font-size: 10pt; "
            "min-height: 28px; min-width: 120px; } "
            "QPushButton:hover { background: #b91c1c; } "
            "QPushButton:pressed { background: #991b1b; }"
        )

        self.activar_button = QPushButton("✔ Activar estudio")
        self.activar_button.setObjectName("primaryButton")
        self.activar_button.clicked.connect(self._activar_estudio)
        self.activar_button.setStyleSheet(_btn_primary)

        self.eliminar_button = QPushButton("✕ Eliminar estudio")
        self.eliminar_button.setObjectName("dangerButton")
        self.eliminar_button.clicked.connect(self._eliminar_estudio)
        self.eliminar_button.setStyleSheet(_btn_danger)

        self.save_button_top = QPushButton("💾 Guardar estudio")
        self.save_button_top.setObjectName("primaryButton")
        self.save_button_top.clicked.connect(self._guardar_estudio)
        self.save_button_top.setStyleSheet(_btn_primary)

        actions_layout.addWidget(self.activar_button)
        actions_layout.addWidget(self.eliminar_button)
        actions_layout.addWidget(self.save_button_top)
        actions_layout.addStretch()

        main_grid = QGridLayout()
        main_grid.setHorizontalSpacing(16)
        main_grid.setVerticalSpacing(16)

        left_column = QVBoxLayout()
        left_column.setSpacing(16)

        right_column = QVBoxLayout()
        right_column.setSpacing(16)

        # ---------------------------
        # Datos generales
        # ---------------------------
        form_group = QGroupBox("Datos generales del estudio")
        form_layout = QFormLayout(form_group)
        form_layout.setSpacing(12)
        form_layout.setLabelAlignment(Qt.AlignRight)
        form_layout.setFormAlignment(Qt.AlignTop)
        form_layout.setFieldGrowthPolicy(QFormLayout.AllNonFixedFieldsGrow)

        self.nombre_input = QLineEdit()
        self.cliente_input = QLineEdit()
        self.municipio_input = QLineEdit()
        self.estado_input = QLineEdit()

        self.superficie_input = QDoubleSpinBox()
        self.superficie_input.setMaximum(999999999.99)
        self.superficie_input.setDecimals(2)
        self.superficie_input.setSuffix(" ha")
        self.superficie_input.setValue(0.00)

        self.rodales_input = QSpinBox()
        self.rodales_input.setMinimum(1)
        self.rodales_input.setMaximum(999)
        self.rodales_input.setValue(1)

        self.tiene_subrodales_check = QCheckBox("Sí")
        self.tiene_subrodales_check.stateChanged.connect(self._toggle_subrodales)

        self.subrodales_input = QSpinBox()
        self.subrodales_input.setMinimum(0)
        self.subrodales_input.setMaximum(9999)
        self.subrodales_input.setValue(0)
        self.subrodales_input.setEnabled(False)

        self.fecha_input = QDateEdit()
        self.fecha_input.setCalendarPopup(True)
        self.fecha_input.setDate(QDate.currentDate())

        self.responsable_tecnico_input = QLineEdit()
        self.responsable_botanico_input = QLineEdit()
        self.coordinador_campo_input = QLineEdit()
        self.responsable_calculos_input = QLineEdit()

        form_layout.addRow("Nombre:", self.nombre_input)
        form_layout.addRow("Cliente/Propietario:", self.cliente_input)
        form_layout.addRow("Municipio:", self.municipio_input)
        form_layout.addRow("Estado:", self.estado_input)
        form_layout.addRow("Superficie total:", self.superficie_input)
        form_layout.addRow("Cantidad de rodales:", self.rodales_input)
        form_layout.addRow("Tiene subrodales:", self.tiene_subrodales_check)
        form_layout.addRow("Cantidad de subrodales:", self.subrodales_input)
        form_layout.addRow("Fecha:", self.fecha_input)
        form_layout.addRow("Responsable técnico:", self.responsable_tecnico_input)
        form_layout.addRow("Responsable botánico:", self.responsable_botanico_input)
        form_layout.addRow("Coordinador de campo:", self.coordinador_campo_input)
        form_layout.addRow("Responsable de cálculos:", self.responsable_calculos_input)

        save_layout = QHBoxLayout()
        save_layout.addStretch()

        self.save_button_bottom = QPushButton("💾 Guardar estudio")
        self.save_button_bottom.setObjectName("primaryButton")
        self.save_button_bottom.clicked.connect(self._guardar_estudio)
        self.save_button_bottom.setStyleSheet(_btn_primary)
        save_layout.addWidget(self.save_button_bottom)

        # ---------------------------
        # Especies
        # ---------------------------
        especies_group = QGroupBox("Especies de interés del estudio")
        especies_layout = QVBoxLayout(especies_group)

        especies_info = QLabel("Marca una o varias especies del catálogo.")
        especies_info.setStyleSheet("color: #475569; background: transparent;")

        self.especies_combo = CheckableComboBox("Selecciona especies...")
        self.especies_combo.setMinimumHeight(40)

        especies_layout.addWidget(especies_info)
        especies_layout.addWidget(self.especies_combo)

        # ---------------------------
        # Lista de estudios desplegable
        # ---------------------------
        estudios_group = QGroupBox("Lista de estudios")
        estudios_layout = QVBoxLayout(estudios_group)

        estudios_info = QLabel("Selecciona un estudio para activarlo o eliminarlo.")
        estudios_info.setStyleSheet("color: #475569; background: transparent;")

        self.estudios_combo = QComboBox()
        self.estudios_combo.setMinimumHeight(40)

        estudios_layout.addWidget(estudios_info)
        estudios_layout.addWidget(self.estudios_combo)

        # ---------------------------
        # Semáforo
        # ---------------------------
        self.semaforo_group = QGroupBox("Validación de superficies")
        semaforo_layout = QVBoxLayout(self.semaforo_group)

        self.semaforo_estado = QLabel("Sin datos")
        self.semaforo_estado.setAlignment(Qt.AlignCenter)
        self.semaforo_estado.setMinimumHeight(48)
        self.semaforo_estado.setStyleSheet(
            "background: #e5e7eb; color: #111827; border-radius: 10px; "
            "font-weight: 700; padding: 10px;"
        )

        self.semaforo_detalle = QLabel("No hay estudio activo.")
        self.semaforo_detalle.setWordWrap(True)
        self.semaforo_detalle.setStyleSheet("background: transparent;")

        self.semaforo_totales = QLabel("")
        self.semaforo_totales.setStyleSheet("background: transparent;")

        semaforo_layout.addWidget(self.semaforo_estado)
        semaforo_layout.addWidget(self.semaforo_detalle)
        semaforo_layout.addWidget(self.semaforo_totales)

        # ---------------------------
        # Rodales
        # ---------------------------
        rodales_group = QGroupBox("Rodales del estudio activo")
        rodales_layout = QVBoxLayout(rodales_group)
        rodales_layout.setSpacing(12)

        self.rodales_container = QVBoxLayout()
        self.rodales_container.setSpacing(10)

        rodales_layout.addLayout(self.rodales_container)

        left_column.addWidget(form_group)
        left_column.addLayout(save_layout)
        left_column.addWidget(especies_group)

        right_column.addWidget(estudios_group)
        right_column.addWidget(self.semaforo_group)
        right_column.addWidget(rodales_group)
        right_column.addStretch()

        left_widget = QWidget()
        left_widget.setLayout(left_column)

        right_widget = QWidget()
        right_widget.setLayout(right_column)

        main_grid.addWidget(left_widget, 0, 0)
        main_grid.addWidget(right_widget, 0, 1)
        main_grid.setColumnStretch(0, 3)
        main_grid.setColumnStretch(1, 2)

        root.addWidget(title)
        root.addWidget(subtitle)
        root.addWidget(self.estudio_activo_label)
        root.addLayout(actions_layout)
        root.addLayout(main_grid)
        root.addStretch()

    def _toggle_subrodales(self) -> None:
        enabled = self.tiene_subrodales_check.isChecked()
        self.subrodales_input.setEnabled(enabled)
        if not enabled:
            self.subrodales_input.setValue(0)

    def _cargar_catalogo_especies(self) -> None:
        self.especies_combo.clear()
        especies = self.especies_service.listar_activas()

        for especie in especies:
            texto = f'{especie["nombre_comun"]} ({especie["nombre_cientifico"]})'
            self.especies_combo.add_check_item(texto, especie["id"])

    def _refresh_data(self) -> None:
        self._load_estudio_activo()
        self._load_estudios()
        self._load_semaforo()
        self._load_rodales()
        self._load_especies_estudio_activo()

    def _load_estudio_activo(self) -> None:
        estudio = self.service.obtener_estudio_activo()
        if not estudio:
            self.estudio_activo_label.setText("Estudio activo actual: Ninguno")
            return

        fecha = estudio["fecha_estudio"].strftime("%d/%m/%Y")
        self.estudio_activo_label.setText(
            f'Estudio activo actual: {estudio["clave"]} | {fecha} | {estudio["nombre"]}'
        )

    def _load_estudios(self) -> None:
        self.estudios_combo.clear()
        self.estudios_combo.addItem("Selecciona un estudio...", None)

        estudios = self.service.listar_estudios()
        estudio_activo = self.service.obtener_estudio_activo()
        activo_id = estudio_activo["id"] if estudio_activo else None

        selected_index = 0

        for index, estudio in enumerate(estudios, start=1):
            fecha = estudio["fecha_estudio"].strftime("%d/%m/%Y")
            texto = (
                f'{estudio["clave"]} | {fecha} | '
                f'{estudio["nombre"]} | {estudio["estatus"]}'
            )
            self.estudios_combo.addItem(texto, estudio["id"])

            if estudio["id"] == activo_id:
                selected_index = index

        self.estudios_combo.setCurrentIndex(selected_index)

    def _clear_layout(self, layout) -> None:
        while layout.count():
            item = layout.takeAt(0)
            widget = item.widget()
            child_layout = item.layout()
            if widget is not None:
                widget.deleteLater()
            elif child_layout is not None:
                self._clear_layout(child_layout)

    def _load_rodales(self) -> None:
        self._clear_layout(self.rodales_container)
        rodales = self.service.listar_rodales_estudio_activo()

        if not rodales:
            self.rodales_container.addWidget(QLabel("No hay rodales para mostrar."))
            return

        for rodal in rodales:
            card = QFrame()
            card.setStyleSheet(
                "QFrame { background: #f8fafc; border: 1px solid #dbe3ef; border-radius: 10px; }"
            )

            card_layout = QVBoxLayout(card)
            card_layout.setContentsMargins(12, 12, 12, 12)
            card_layout.setSpacing(10)

            header = QHBoxLayout()
            header.setSpacing(10)

            rodal_numero = int(rodal.get("numero_rodal") or 0)
            rodal_nombre = QLabel(rodal["nombre"] or f"Rodal {rodal_numero}")
            rodal_nombre.setMinimumWidth(150)
            rodal_nombre.setStyleSheet("font-weight: 700; background: transparent;")

            superficie = QDoubleSpinBox()
            superficie.setMaximum(999999999.99)
            superficie.setDecimals(2)
            superficie.setSuffix(" ha")
            superficie.setValue(float(rodal["superficie_ha"] or 0))
            superficie.setMinimumWidth(190)
            superficie.editingFinished.connect(
                lambda rodal_id=rodal["id"], spin=superficie: self._actualizar_superficie_rodal(
                    rodal_id,
                    spin.value(),
                )
            )

            header.addWidget(rodal_nombre)
            header.addStretch()
            header.addWidget(QLabel("Superficie:"))
            header.addWidget(superficie)

            controls = QHBoxLayout()
            controls.setSpacing(8)

            tiene_subrodales = QCheckBox("Tiene subrodales")
            cantidad_subrodales = QSpinBox()
            cantidad_subrodales.setRange(0, 99)
            cantidad_subrodales.setMinimumWidth(70)

            subrodales = self.service.listar_subrodales_por_rodal(rodal["id"])
            cantidad_actual = len(subrodales)
            cantidad_subrodales.setValue(cantidad_actual)
            tiene_subrodales.setChecked(cantidad_actual > 0)
            cantidad_subrodales.setEnabled(cantidad_actual > 0)

            tiene_subrodales.toggled.connect(
                lambda checked,
                rodal_item=rodal,
                spin=cantidad_subrodales,
                local_subs=subrodales: self._toggle_subrodales_rodal(
                    rodal_item,
                    checked,
                    spin,
                    len(local_subs),
                )
            )
            cantidad_subrodales.valueChanged.connect(
                lambda value, rodal_item=rodal: self._ajustar_subrodales_rodal(
                    rodal_item,
                    value,
                )
            )

            controls.addWidget(tiene_subrodales)
            controls.addWidget(QLabel("Cantidad:"))
            controls.addWidget(cantidad_subrodales)
            controls.addStretch()

            validacion = self.service.obtener_validacion_subrodales_rodal(
                rodal_id=rodal["id"],
                superficie_rodal=float(rodal["superficie_ha"] or 0),
            )
            status_label = QLabel(self._texto_validacion_rodal(validacion))
            status_label.setStyleSheet(self._estilo_validacion_rodal(validacion["estado"]))

            subrodales_box = QFrame()
            subrodales_box.setStyleSheet(
                "QFrame { background: #ffffff; border: 1px solid #e2e8f0; border-radius: 8px; }"
            )
            subrodales_layout = QVBoxLayout(subrodales_box)
            subrodales_layout.setContentsMargins(10, 10, 10, 10)
            subrodales_layout.setSpacing(6)

            if not subrodales:
                empty_label = QLabel("Sin subrodales para este rodal.")
                empty_label.setStyleSheet("color: #64748b; background: transparent;")
                subrodales_layout.addWidget(empty_label)
            else:
                for subrodal in subrodales:
                    row = QHBoxLayout()
                    row.setSpacing(8)

                    clave_label = QLabel(subrodal["clave"])
                    clave_label.setMinimumWidth(120)
                    clave_label.setStyleSheet("font-weight: 600; background: transparent;")

                    sub_superficie = QDoubleSpinBox()
                    sub_superficie.setMaximum(999999999.99)
                    sub_superficie.setDecimals(2)
                    sub_superficie.setSuffix(" ha")
                    sub_superficie.setValue(float(subrodal["superficie_ha"] or 0))
                    sub_superficie.setMinimumWidth(170)
                    sub_superficie.editingFinished.connect(
                        lambda subrodal_id=subrodal["id"], spin=sub_superficie: self._actualizar_superficie_subrodal(
                            subrodal_id,
                            spin.value(),
                        )
                    )

                    row.addWidget(clave_label)
                    row.addStretch()
                    row.addWidget(sub_superficie)
                    subrodales_layout.addLayout(row)

            card_layout.addLayout(header)
            card_layout.addLayout(controls)
            card_layout.addWidget(status_label)
            card_layout.addWidget(subrodales_box)

            self.rodales_container.addWidget(card)

    def _toggle_subrodales_rodal(
        self,
        rodal: dict,
        checked: bool,
        spin: QSpinBox,
        previous_count: int,
    ) -> None:
        spin.setEnabled(checked)
        if checked:
            if spin.value() == 0:
                spin.setValue(max(1, previous_count))
                return
            self._ajustar_subrodales_rodal(rodal, spin.value())
            return

        if spin.value() != 0:
            spin.setValue(0)
            return

        self._ajustar_subrodales_rodal(rodal, 0)

    def _ajustar_subrodales_rodal(self, rodal: dict, cantidad: int) -> None:
        self.service.ajustar_subrodales_rodal(
            rodal_id=rodal["id"],
            numero_rodal=int(rodal.get("numero_rodal") or 0),
            cantidad_subrodales=int(cantidad),
        )
        self._load_rodales()

    def _actualizar_superficie_subrodal(self, subrodal_id: int, superficie_ha: float) -> None:
        self.service.actualizar_superficie_subrodal(subrodal_id, superficie_ha)
        self._load_rodales()
        self._load_semaforo()

    def _estilo_validacion_rodal(self, estado: str) -> str:
        if estado == "verde":
            return (
                "background: #dcfce7; color: #166534; border: 1px solid #86efac; "
                "border-radius: 8px; padding: 8px; font-weight: 600;"
            )
        if estado == "amarillo":
            return (
                "background: #fef3c7; color: #92400e; border: 1px solid #fcd34d; "
                "border-radius: 8px; padding: 8px; font-weight: 600;"
            )
        if estado == "rojo":
            return (
                "background: #fee2e2; color: #991b1b; border: 1px solid #fca5a5; "
                "border-radius: 8px; padding: 8px; font-weight: 600;"
            )
        return (
            "background: #f1f5f9; color: #334155; border: 1px solid #cbd5e1; "
            "border-radius: 8px; padding: 8px; font-weight: 600;"
        )

    def _texto_validacion_rodal(self, validacion: dict) -> str:
        return (
            f"Subrodales: {validacion['suma_subrodales']:.2f} ha | "
            f"{validacion['mensaje']}"
        )

    def _load_semaforo(self) -> None:
        resumen = self.service.obtener_resumen_superficies_estudio_activo()

        estado = resumen["estado"]
        mensaje = resumen["mensaje"]

        if estado == "verde":
            estilo = (
                "background: #dcfce7; color: #166534; border-radius: 10px; "
                "font-weight: 700; padding: 10px;"
            )
            texto = "VERDE"
        elif estado == "amarillo":
            estilo = (
                "background: #fef3c7; color: #92400e; border-radius: 10px; "
                "font-weight: 700; padding: 10px;"
            )
            texto = "AMARILLO"
        elif estado == "rojo":
            estilo = (
                "background: #fee2e2; color: #991b1b; border-radius: 10px; "
                "font-weight: 700; padding: 10px;"
            )
            texto = "ROJO"
        else:
            estilo = (
                "background: #e5e7eb; color: #111827; border-radius: 10px; "
                "font-weight: 700; padding: 10px;"
            )
            texto = "SIN DATOS"

        self.semaforo_estado.setText(texto)
        self.semaforo_estado.setStyleSheet(estilo)
        self.semaforo_detalle.setText(mensaje)
        self.semaforo_totales.setText(
            "Superficie estudio: "
            f'{resumen["superficie_estudio"]:.2f} ha | '
            "Rodales: "
            f'{resumen["superficie_rodales"]:.2f} ha | '
            "Diferencia: "
            f'{resumen["diferencia"]:.2f} ha'
        )

    def _load_especies_estudio_activo(self) -> None:
        seleccionadas = {e["id"] for e in self.service.obtener_especies_estudio_activo()}
        self.especies_combo.set_checked_data(seleccionadas)

    def _obtener_especies_seleccionadas(self) -> list[int]:
        return self.especies_combo.checked_data()

    def _guardar_estudio(self) -> None:
        superficie = self.superficie_input.value()
        superficie_value = superficie if superficie > 0 else None

        cantidad_subrodales = (
            self.subrodales_input.value() if self.tiene_subrodales_check.isChecked() else 0
        )

        data = EstudioCreate(
            nombre=self.nombre_input.text(),
            cliente_propietario=self.cliente_input.text(),
            municipio=self.municipio_input.text(),
            estado=self.estado_input.text(),
            superficie_total=superficie_value,
            cantidad_rodales=self.rodales_input.value(),
            cantidad_subrodales=cantidad_subrodales,
            fecha_estudio=self.fecha_input.date().toPython(),
            responsable_tecnico=self.responsable_tecnico_input.text(),
            responsable_botanico=self.responsable_botanico_input.text(),
            coordinador_campo=self.coordinador_campo_input.text(),
            responsable_calculos=self.responsable_calculos_input.text(),
            especies_ids=self._obtener_especies_seleccionadas(),
        )

        ok, message = self.service.crear_estudio(data)

        if ok:
            QMessageBox.information(self, "Éxito", message)
            self._limpiar_formulario()
            self._refresh_data()
        else:
            QMessageBox.warning(self, "Validación", message)

    def _activar_estudio(self) -> None:
        estudio_id = self.estudios_combo.currentData()
        if not estudio_id:
            QMessageBox.warning(self, "Atención", "Selecciona un estudio para activarlo.")
            return

        ok, message = self.service.activar_estudio(estudio_id)

        if ok:
            QMessageBox.information(self, "Éxito", message)
            self._refresh_data()

    def _eliminar_estudio(self) -> None:
        estudio_id = self.estudios_combo.currentData()
        if not estudio_id:
            QMessageBox.warning(self, "Atención", "Selecciona un estudio para eliminarlo.")
            return

        confirm = QMessageBox.question(
            self,
            "Confirmar eliminación",
            "¿Deseas eliminar lógicamente el estudio seleccionado?",
        )

        if confirm != QMessageBox.Yes:
            return

        ok, message = self.service.eliminar_estudio(estudio_id)

        if ok:
            QMessageBox.information(self, "Éxito", message)
            self._refresh_data()

    def _actualizar_superficie_rodal(self, rodal_id: int, superficie_ha: float) -> None:
        self.service.actualizar_superficie_rodal(rodal_id, superficie_ha)
        self._load_semaforo()
        self._load_rodales()

    def _limpiar_formulario(self) -> None:
        self.nombre_input.clear()
        self.cliente_input.clear()
        self.municipio_input.clear()
        self.estado_input.clear()
        self.superficie_input.setValue(0.00)
        self.rodales_input.setValue(1)
        self.tiene_subrodales_check.setChecked(False)
        self.subrodales_input.setValue(0)
        self.subrodales_input.setEnabled(False)
        self.fecha_input.setDate(QDate.currentDate())
        self.responsable_tecnico_input.clear()
        self.responsable_botanico_input.clear()
        self.coordinador_campo_input.clear()
        self.responsable_calculos_input.clear()

        self.especies_combo.clear_checks()