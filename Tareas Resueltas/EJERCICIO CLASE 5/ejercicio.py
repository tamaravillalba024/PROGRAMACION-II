
import sys
import os
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QGridLayout, QLabel, QLineEdit, 
                             QPushButton, QTextEdit, QComboBox, QMessageBox,
                             QFileDialog, QGroupBox, QListWidget, QSplitter, QListWidgetItem)
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

class SistemaDocentes(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Sistema de Gestión de Docentes")
        self.setGeometry(100, 100, 1000, 700)
        
        # Archivo donde se guardarán los datos
        self.archivo_datos = "docentes.txt"
        
        # Configurar interfaz
        self.configurar_interfaz()
        self.cargar_datos()
        
        # Estilo personalizado
        self.setStyleSheet("""
            QMainWindow {
                background-color: #f8f9fa;
            }
            QGroupBox {
                font-weight: bold;
                border: 2px solid #dee2e6;
                border-radius: 8px;
                margin: 10px;
                padding-top: 15px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 10px 0 10px;
                color: #495057;
            }
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                padding: 8px 16px;
                border-radius: 4px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
            QLineEdit, QComboBox {
                padding: 8px;
                border: 1px solid #ced4da;
                border-radius: 4px;
                background-color: white;
            }
            QLineEdit:focus, QComboBox:focus {
                border-color: #007bff;
            }
            QListWidget {
                border: 1px solid #ced4da;
                border-radius: 4px;
                background-color: white;
            }
            QTextEdit {
                border: 1px solid #ced4da;
                border-radius: 4px;
                background-color: white;
            }
        """)

    def configurar_interfaz(self):
        """Configurar la interfaz principal"""
        # Widget central con división
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Layout principal horizontal
        main_layout = QHBoxLayout()
        central_widget.setLayout(main_layout)
        
        # Crear splitter para dividir la pantalla
        splitter = QSplitter(Qt.Horizontal)
        main_layout.addWidget(splitter)
        
        # Panel izquierdo: Formulario y botones
        panel_izquierdo = self.crear_panel_formulario()
        splitter.addWidget(panel_izquierdo)
        
        # Panel derecho: Lista y detalles
        panel_derecho = self.crear_panel_lista()
        splitter.addWidget(panel_derecho)
        
        # Configurar proporciones del splitter
        splitter.setSizes([400, 600])

    def crear_panel_formulario(self):
        """Crear el panel con el formulario de datos"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        #COMPLETAR: Crear grupo de formulario
        grupo_form = QGroupBox("Datos del Docente")
        form_layout = QGridLayout()
        


        # COMPLETAR: Crear campos del formulario
        self.legajo_edit = QLineEdit()
        self.legajo_edit.setPlaceholderText("Ej: DOC001")
        form_layout.addWidget(QLabel("Legajo:"), 0, 0)
        form_layout.addWidget(self.legajo_edit, 0, 1)
        
        # Repite para: Nombre, Apellido, DNI, Email, Teléfono, Materia
        
        self.nombre_edit = QLineEdit()
        self.nombre_edit.setPlaceholderText("Ej: Juan")
        form_layout.addWidget(QLabel("Nombre:"), 1, 0)
        form_layout.addWidget(self.nombre_edit, 1, 1)

        self.apellido_edit = QLineEdit()
        self.apellido_edit.setPlaceholderText("Ej: Ruiz")
        form_layout.addWidget(QLabel("Apellido:"), 2, 0)
        form_layout.addWidget(self.apellido_edit, 2, 1)

        self.DNI_edit = QLineEdit()
        self.DNI_edit.setPlaceholderText("Ej: 34502601")
        form_layout.addWidget(QLabel("DNI:"), 3, 0)
        form_layout.addWidget(self.DNI_edit, 3, 1)

        self.email_edit = QLineEdit()
        self.email_edit.setPlaceholderText("Ej: juanruiz@gmail.com")
        form_layout.addWidget(QLabel("Email:"), 4, 0)
        form_layout.addWidget(self.email_edit, 4, 1)

        self.telefono_edit = QLineEdit()
        self.telefono_edit.setPlaceholderText("Ej: 12345678")
        form_layout.addWidget(QLabel("Teléfono:"), 5, 0)
        form_layout.addWidget(self.telefono_edit, 5, 1)

        self.materia_edit = QLineEdit()
        self.materia_edit.setPlaceholderText("Ej: Matemática")
        form_layout.addWidget(QLabel("Materia:"), 6, 0)
        form_layout.addWidget(self.materia_edit, 6, 1)


        # COMPLETAR: Campo Categoría con ComboBox
        self.categoria_combo = QComboBox()
        self.categoria_combo.addItems(["Titular", "Asociado", "Adjunto", "Auxiliar", "Interino"])
        form_layout.addWidget(QLabel("Categoría:"), 7, 0)
        form_layout.addWidget(self.categoria_combo, 7, 1)
        
        grupo_form.setLayout(form_layout)
        layout.addWidget(grupo_form)
        
        # COMPLETAR: Crear grupo de botones
        grupo_botones = QGroupBox("Acciones")
        botones_layout = QVBoxLayout()
        
        self.btn_agregar = QPushButton("Agregar Docente")
        self.btn_agregar.clicked.connect(self.agregar_docente)
        botones_layout.addWidget(self.btn_agregar)
        
        # Repite para: Buscar, Modificar, Eliminar, Limpiar
        
        self.btn_agregar = QPushButton("Buscar")
        self.btn_agregar.clicked.connect(self.buscar_docente)
        botones_layout.addWidget(self.btn_agregar)

        self.btn_agregar = QPushButton("Modificar")
        self.btn_agregar.clicked.connect(self.modificar_docente)
        botones_layout.addWidget(self.btn_agregar)

        self.btn_agregar = QPushButton("Eliminar")
        self.btn_agregar.clicked.connect(self.eliminar_docente)
        botones_layout.addWidget(self.btn_agregar)

        self.btn_agregar = QPushButton("Limpiar")
        self.btn_agregar.clicked.connect(self.limpiar_formulario)
        botones_layout.addWidget(self.btn_agregar)

        grupo_botones.setLayout(botones_layout)
        layout.addWidget(grupo_botones)
        
        widget.setLayout(layout)
        return widget



    def cargar_datos(self):
        """Cargar datos desde el archivo"""
        # COMPLETAR: Verificar si existe el archivo
        if not os.path.exists(self.archivo_datos):
            return
        
        # COMPLETAR: Leer líneas del archivo
        try:
            with open(self.archivo_datos, 'r', encoding='utf-8') as archivo:
                for linea in archivo:
                    if linea.strip():  # Ignorar líneas vacías
                        datos = linea.strip().split('|')
                        if len(datos) == 8:  # Verificar que tenga todos los campos
                            self.agregar_a_lista(datos)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error al cargar datos:\n{e}')
        
    
    def guardar_datos(self):
        """Guardar todos los datos al archivo"""
        # COMPLETAR: Obtener todos los elementos de la lista
        try:
            with open(self.archivo_datos, 'w', encoding='utf-8') as archivo:
                for i in range(self.lista_docentes.count()):
                    item = self.lista_docentes.item(i)
                    datos = item.data(Qt.UserRole)  # Datos completos guardados en el item
                    linea = '|'.join(datos) + '\n'
                    archivo.write(linea)
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'Error al guardar datos:\n{e}')
        
    
    def agregar_docente(self):
        """Agregar un nuevo docente"""
        # COMPLETAR: Validar campos obligatorios
        if not self.legajo_edit.text().strip():
            QMessageBox.warning(self, 'Error', 'El legajo es obligatorio')
            return
        
        # COMPLETAR: Verificar que el legajo no exista
        legajo = self.legajo_edit.text().strip()
        if self.buscar_por_legajo(legajo):
            QMessageBox.warning(self, 'Error', 'Ya existe un docente con ese legajo')
            return
        
        # COMPLETAR: Recopilar datos del formulario
        datos = [
            self.legajo_edit.text().strip(),
            self.nombre_edit.text().strip(),
            self.apellido_edit.text().strip(),
            self.dni_edit.text().strip(),
            self.email_edit.text().strip(),
            self.telefono_edit.text().strip(),
            self.materia_edit.text().strip(),
            self.categoria_combo.currentText()
        ]
        
        # COMPLETAR: Agregar a la lista y guardar
        self.agregar_a_lista(datos)
        self.guardar_datos()
        self.limpiar_formulario()
        QMessageBox.information(self, 'Éxito', 'Docente agregado correctamente')
        

    def crear_panel_lista(self):
        """Crear el panel con la lista y detalles"""
        widget = QWidget()
        layout = QVBoxLayout()
        
        # COMPLETAR: Crear área de búsqueda
        busqueda_layout = QHBoxLayout()
        busqueda_layout.addWidget(QLabel("Buscar:"))
        self.busqueda_edit = QLineEdit()
        self.busqueda_edit.setPlaceholderText("Buscar por apellido, nombre o legajo...")
        self.busqueda_edit.textChanged.connect(self.filtrar_lista)
        busqueda_layout.addWidget(self.busqueda_edit)
        layout.addLayout(busqueda_layout)
        
        # COMPLETAR: Crear lista de docentes
        self.lista_docentes = QListWidget()
        self.lista_docentes.itemClicked.connect(self.mostrar_detalles)
        layout.addWidget(self.lista_docentes)
        
        # COMPLETAR: Crear área de detalles
        grupo_detalles = QGroupBox("Detalles del Docente Seleccionado")
        self.detalles_text = QTextEdit()
        self.detalles_text.setReadOnly(True)
        self.detalles_text.setMaximumHeight(200)
        detalles_layout = QVBoxLayout()
        detalles_layout.addWidget(self.detalles_text)
        grupo_detalles.setLayout(detalles_layout)
        layout.addWidget(grupo_detalles)
        
        widget.setLayout(layout)
        return widget
    
    def agregar_a_lista(self, datos):
        """Agregar un docente a la lista"""
        # COMPLETAR: Crear texto para mostrar en la lista
        texto_item = f"{datos[2]}, {datos[1]} ({datos[0]})"  # Apellido, Nombre (Legajo)
        item = QListWidgetItem(texto_item)
        item.setData(Qt.UserRole, datos)  # Guardar datos completos
        self.lista_docentes.addItem(item)
        
    
    def filtrar_lista(self):
        """Filtrar la lista según el texto de búsqueda"""
        # COMPLETAR: Obtener texto de búsqueda
        texto_busqueda = self.busqueda_edit.text().lower()
        
        # COMPLETAR: Mostrar/ocultar items según coincidencia
        for i in range(self.lista_docentes.count()):
            item = self.lista_docentes.item(i)
            datos = item.data(Qt.UserRole)
        # Buscar en legajo, nombre y apellido
            coincide = (texto_busqueda in datos[0].lower() or  # legajo
                       texto_busqueda in datos[1].lower() or   # nombre
                       texto_busqueda in datos[2].lower())     # apellido
            item.setHidden(not coincide)
        
    
    def mostrar_detalles(self, item):
        """Mostrar detalles del docente seleccionado"""
        # COMPLETAR: Obtener datos del item seleccionado
        datos = item.data(Qt.UserRole)
        detalles = f"""
         INFORMACIÓN DEL DOCENTE
         ========================
         Legajo: {datos[0]}
         Nombre: {datos[1]}
         Apellido: {datos[2]}
         DNI: {datos[3]}
         Email: {datos[4]}
         Teléfono: {datos[5]}
         Materia: {datos[6]}
         Categoría: {datos[7]}
         """
        self.detalles_text.setPlainText(detalles)
        

    def buscar_docente(self):
        """Buscar docente por legajo"""
        # COMPLETAR: Pedir legajo a buscar
        legajo = self.legajo_edit.text().strip()
        if not legajo:
            QMessageBox.warning(self, 'Error', 'Ingrese un legajo para buscar')
            return
        
        # COMPLETAR: Buscar en la lista y seleccionar
        for i in range(self.lista_docentes.count()):
            item = self.lista_docentes.item(i)
            datos = item.data(Qt.UserRole)
            if datos[0].lower() == legajo.lower():
                self.lista_docentes.setCurrentItem(item)
                self.mostrar_detalles(item)
                return
        
        QMessageBox.information(self, 'No encontrado', f'No se encontró docente con legajo: {legajo}')
        
    
    def modificar_docente(self):
        """Modificar el docente seleccionado"""
        # COMPLETAR: Verificar que hay un elemento seleccionado
        item_actual = self.lista_docentes.currentItem()
        if not item_actual:
            QMessageBox.warning(self, 'Error', 'Seleccione un docente para modificar')
            return
        
        # COMPLETAR: Cargar datos en el formulario
        datos = item_actual.data(Qt.UserRole)
        self.legajo_edit.setText(datos[0])
        self.nombre_edit.setText(datos[1])
        self.apellido_edit.setText(datos[2])
        self.DNI_edit.setText(datos[3])
        self.email_edit.setText(datos[4])
        self.telefono_edit.setText(datos[5])
        self.materia_edit.setText(datos[6])
        self.categoria_combo.setText(datos[7])
        
        # COMPLETAR: Cambiar botón "Agregar" por "Actualizar"
        self.btn_agregar.setText("Actualizar Docente")
        self.btn_agregar.clicked.disconnect()
        self.btn_agregar.clicked.connect(lambda: self.actualizar_docente(item_actual))
        
    
    def actualizar_docente(self, item):
        """Actualizar los datos del docente"""
        
        # COMPLETAR: Validar y obtener nuevos datos
        if not self.nombre_edit.text().strip() or not self.apellido_edit.text().strip():
            QMessageBox.warning(self, 'Error', 'Nombre y apellido son obligatorios')
            return
        
        nuevos_datos = [
            self.legajo_edit.text().strip().upper(),
            self.nombre_edit.text().strip(),
            self.apellido_edit.text().strip(),
            self.DNI_edit.text().strip(),
            self.email_edit.text().strip(),
            self.telefono_edit.text().strip(),
            self.materia_edit.text().strip(),
            self.categoria_combo.currentText()
        ]

        # COMPLETAR: Actualizar el item en la lista

        item.setData(Qt.UserRole, nuevos_datos)
        item.setText(f"{nuevos_datos[2]}, {nuevos_datos[1]} ({nuevos_datos[0]})")


        # COMPLETAR: Guardar cambios y restaurar botón "Agregar"

        self.guardar_todos_los_datos()
        
        # Restaurar botón agregar
        self.btn_agregar.setText("Agregar Docente")
        self.btn_agregar.clicked.disconnect()
        self.btn_agregar.clicked.connect(self.agregar_docente)
        
        self.limpiar_formulario()
        QMessageBox.information(self, 'Éxito', 'Docente actualizado correctamente')

    
    def eliminar_docente(self):
        """Eliminar el docente seleccionado"""
        # COMPLETAR: Verificar selección
        item_actual = self.lista_docentes.currentItem()
        if not item_actual:
            QMessageBox.warning(self, 'Error', 'Seleccione un docente para eliminar')
            return
        
        # COMPLETAR: Pedir confirmación
        datos = item_actual.data(Qt.UserRole)
        respuesta = QMessageBox.question(self, 'Confirmar eliminación',
                                       f'¿Está seguro de eliminar a {datos[1]} {datos[2]}?',
                                       QMessageBox.Yes | QMessageBox.No)
        
        if respuesta == QMessageBox.Yes:
            # COMPLETAR: Eliminar de la lista y guardar
            row = self.lista_docentes.row(item_actual)
            self.lista_docentes.takeItem(row)
            self.guardar_datos()
            QMessageBox.information(self, 'Éxito', 'Docente eliminado correctamente')
        
    
    def limpiar_formulario(self):
        """Limpiar todos los campos del formulario"""
        # COMPLETAR: Limpiar todos los campos
        self.legajo_edit.clear()
        self.nombre_edit.clear()
        self.apellido_edit.clear()
        self.DNI_edit.clear()
        self.email_edit.clear()
        self.telefono_edit.clear()
        self.materia_edit.clear()
        self.categoria_combo.setCurrentIndex(0)
        

# -----------------------------------------------------------------------------
# Ejercicio 5: Funciones adicionales
# -----------------------------------------------------------------------------
# Consigna:
# - Implementar exportar datos a otro archivo.
# - Agregar validación de email y teléfono.
# - Crear estadísticas (cantidad por categoría).

    def exportar_datos(self):
        """Exportar datos a un archivo CSV"""
        import re
        from collections import Counter

        def validar_email(email):
            patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'
            return re.match(patron, email)

        def validar_telefono(telefono):
            patron = r'^\+?\d[\d\s\-]{6,}$'
            return re.match(patron, telefono)

        archivo, _ = QFileDialog.getSaveFileName(self, 'Exportar datos',
                                                'docentes_export.csv',
                                                'Archivos CSV (*.csv)')
        if not archivo:
            return

        docentes_validos = []
        docentes_invalidos = 0
        categorias = []

        for docente in self.lista_docentes:
            if len(docente) != 8:
                docentes_invalidos += 1
                continue
            email = docente[4]
            telefono = docente[5]
            if not validar_email(email) or not validar_telefono(telefono):
                docentes_invalidos += 1
                continue
            docentes_validos.append(docente)
            categorias.append(docente[7])

        try:
            with open(archivo, 'w', encoding='utf-8') as f:
                f.write('Legajo,Nombre,Apellido,DNI,Email,Teléfono,Materia,Categoría\n')
                for docente in docentes_validos:
                    f.write(','.join(docente) + '\n')
        except Exception as e:
            QMessageBox.critical(self, 'Error', f'No se pudo exportar:\n{e}')
            
            conteo = Counter(categorias)
            mensaje = f" Exportación completada.\n\nDocentes exportados: {len(docentes_validos)}\n"
            mensaje += f" Docentes ignorados por datos inválidos: {docentes_invalidos}\n\n"
            mensaje += " Cantidad por categoría:\n"
            for categoria, cantidad in conteo.items():
                mensaje += f"  - {categoria}: {cantidad}\n"

            QMessageBox.information(self, 'Resumen de exportación', mensaje)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    sistema = SistemaDocentes()
    sistema.show()
    sys.exit(app.exec_())

