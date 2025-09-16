import sys
from PyQt5.QtWidgets import QMessageBox, QPushButton, QCheckBox, QComboBox,QHBoxLayout,QRadioButton, QButtonGroup, QApplication, QWidget, QLabel, QLineEdit, QGridLayout, QDateEdit
from PyQt5.QtGui import QFont, QPalette, QColor
from PyQt5.QtCore import Qt, QDate



class Ventana(QWidget):
    def validar_formulario(self):
        nombre=self.nombre_input.text().strip()
        email=self.email_input.text().strip()
        contraseña=self.contraseña_input.text().strip()
        genero=self.opciones_generos.checkedButton()
        pais=self.paises.currentText()
        acepta=self.check.isChecked()
        fecha_nacimiento = self.fecha_nacimiento_input.date()
        hoy = QDate.currentDate()
        edad = fecha_nacimiento.daysTo(hoy) // 365  # Aproximación de edad

        errores = []

        if not nombre:
            errores.append("El campo 'Nombre' está vacío.")
        if not email:
            errores.append("El campo 'Email' está vacío.")
        if not contraseña:
            errores.append("El campo 'Contraseña' está vacío.")
        if genero is None:
            errores.append("No se seleccionó ningún género.")
        if pais == "":
            errores.append("No se seleccionó un país.")
        if not acepta:
            errores.append("Debes aceptar los términos y condiciones.")
        if fecha_nacimiento > hoy:
                errores.append("La fecha de nacimiento no puede ser posterior a hoy.")
        elif edad < 13:
                errores.append("Debes tener al menos 13 años para registrarte.")

        if errores:
            QMessageBox.warning(self, "Error", "\n".join(errores))
        else:
            QMessageBox.information(self, "Éxito", "¡Registro completado con éxito!")



    def __init__(self):
        super().__init__()
        self.setWindowTitle("Registro de Usuario")
        self.setGeometry(100, 100, 400, 300)
        layout = QGridLayout()
        self.setLayout(layout)
# -----------------------------------------------------------------------------
# Ejercicio 1: Estructura básica y primer campo
# -----------------------------------------------------------------------------
# Teoría:
# - QLabel muestra texto en la interfaz.
# - QLineEdit permite ingresar texto.
# - QGridLayout organiza los widgets en filas y columnas.
#
# Consigna:
# - Ventana 400x300, título “Registro de Usuario”.
# - QLabel grande y centrado: “Formulario de Registro”.
# - QLabel “Nombre:” y QLineEdit al lado, usando QGridLayout.


        titulo=QLabel("Formulario de Registro")
        titulo.setFont(QFont("Arial", 16, QFont.Bold))
        titulo.setAlignment(Qt.AlignCenter)
        layout.addWidget(titulo,0,0,1,2)


        nombre=QLabel("Nombre: ")
        self.nombre_input=QLineEdit()
        nombre.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(nombre,1,0)
        layout.addWidget(self.nombre_input,1,1)
        
# -----------------------------------------------------------------------------
# Ejercicio 2: Más campos de texto
# -----------------------------------------------------------------------------
# Teoría:
# - QLineEdit puede usarse para email y contraseña.
# - setEchoMode(QLineEdit.Password) oculta el texto del input.
#
# Consigna:
# - Agregar debajo los campos “Email:” y “Contraseña:” (QLabel + QLineEdit).
# - El campo contraseña debe ocultar el texto.

        email=QLabel("Email: ")
        email.setFont(QFont("Arial", 12, QFont.Bold))
        self.email_input=QLineEdit()
        layout.addWidget(email,2,0)
        layout.addWidget(self.email_input,2,1)
        contraseña=QLabel("Contraseña: ")
        contraseña.setFont(QFont("Arial",12,QFont.Bold))
        self.contraseña_input=QLineEdit()
        self.contraseña_input.setEchoMode(QLineEdit.Password)
        layout.addWidget(contraseña,3,0)
        layout.addWidget(self.contraseña_input,3,1)

# Ejercicio 3: Selección de género
# -----------------------------------------------------------------------------
# Teoría:
# - QRadioButton permite seleccionar una opción.
# - QButtonGroup agrupa los radio buttons para que solo uno esté activo.
#
# Consigna:
# - Agregar dos QRadioButton: “Masculino” y “Femenino”, en la misma fila.
# - Usar QButtonGroup para agruparlos.

        genero=QLabel("Género: ")
        genero.setFont(QFont("Arial",12,QFont.Bold))
        
        opcion_masculino=QRadioButton("Masculino")
        opcion_femenino=QRadioButton("Femenino")
        self.opciones_generos=QButtonGroup()
        self.opciones_generos.addButton(opcion_femenino)
        self.opciones_generos.addButton(opcion_masculino)
        
        caja_generos=QHBoxLayout()
        caja_generos.addWidget(opcion_femenino)
        caja_generos.addWidget(opcion_masculino)
        contenedor_generos = QWidget()
        contenedor_generos.setLayout(caja_generos)
        contenedor_generos.setFixedHeight(35)

        layout.addWidget(genero,4,0)
        layout.addWidget(contenedor_generos,4,1)
  
# -----------------------------------------------------------------------------
# Ejercicio 4: Selección de país
# -----------------------------------------------------------------------------
# Teoría:
# - QComboBox permite elegir una opción de una lista desplegable.
#
# Consigna:
# - Agregar QLabel “País:” y QComboBox con al menos 5 países.

        pais=QLabel("País: ")
        pais.setFont(QFont("Arial",12,QFont.Bold))
        self.paises=QComboBox()
        self.paises.addItem("")
        self.paises.addItems(["Argentina","Bolivia","Brasil","Chile","Colombia","Costa Rica","Cuba","Ecuador","El Salvador"])

        layout.addWidget(pais,5,0)
        layout.addWidget(self.paises,5,1)

        fecha_nacimiento = QLabel("Fecha de nacimiento:")
        fecha_nacimiento.setFont(QFont("Arial", 12, QFont.Bold))
        self.fecha_nacimiento_input = QDateEdit()
        self.fecha_nacimiento_input.setCalendarPopup(True)
        self.fecha_nacimiento_input.setDisplayFormat("dd/MM/yyyy")
        self.fecha_nacimiento_input.setDate(QDate(2000, 1, 1)) 

        layout.addWidget(fecha_nacimiento, 6, 0)
        layout.addWidget(self.fecha_nacimiento_input, 6, 1)


# Ejercicio 5: Checkbox de términos
# -----------------------------------------------------------------------------
# Teoría:
# - QCheckBox permite aceptar o rechazar condiciones.
#
# Consigna:
# - Agregar QCheckBox: “Acepto los términos y condiciones”.

        self.check=QCheckBox("Acepto los términos y condiciones")
        layout.addWidget(self.check,7,1)

# -----------------------------------------------------------------------------
# Ejercicio 6: Botón de envío y validación
# -----------------------------------------------------------------------------
# Teoría:
# - QPushButton ejecuta una función al hacer clic.
# - QMessageBox muestra mensajes emergentes.
#
# Consigna:
# - Agregar QPushButton “Registrarse”.
# - Al hacer clic, validar que todos los campos estén completos y el checkbox marcado.
# - Mostrar mensaje de éxito o error.

        self.registrar=QPushButton("Registrarse")
        self.registrar.clicked.connect(self.validar_formulario)
        layout.addWidget(self.registrar,8,1)

# -----------------------------------------------------------------------------
# Ejercicio 7: Personalización visual
# -----------------------------------------------------------------------------
# Consigna:
# - Cambiar colores de fondo, fuentes y tamaño de los widgets.
# - Centrar el formulario en la ventana.
     
        paleta = QPalette()
        paleta.setColor(QPalette.Window, QColor("#EDE2E2"))
        self.setAutoFillBackground(True)
        self.setPalette(paleta)

        color_titulo = QPalette()
        color_titulo.setColor(QPalette.Window, QColor("#633D3D"))
        titulo.setPalette(color_titulo)
        titulo.setAutoFillBackground(True)

        titulo.setStyleSheet("color: #EDE2E2")
        nombre.setStyleSheet("color: #633D3D")
        email.setStyleSheet("color: #633D3D")
        contraseña.setStyleSheet("color: #633D3D")
        genero.setStyleSheet("color: #633D3D")
        pais.setStyleSheet("color: #633D3D")
        fecha_nacimiento.setStyleSheet("color: #633D3D")

        
        self.registrar.setStyleSheet("""
                QPushButton {
                background-color: "#452828";
                color: white;
                font-weight: bold;
                padding: 8px;
                border-radius: 5px;
                }
        """)
        opcion_masculino.setStyleSheet("""
                QRadioButton {
                        color:#633D3D ; 
                        spacing: 8px;
                }
                QRadioButton::indicator {
                        width: 10px;
                        height: 10px;
                }
                QRadioButton::indicator:unchecked {
                        border: 2px solid #633D3D;
                        background-color: #EDE2E2;
                }
                QRadioButton::indicator:checked {
                        border: 2px solid #633D3D;
                        background-color: #633D3D; 
                }
        """)

        opcion_femenino.setStyleSheet("""
                QRadioButton {
                        color:#633D3D ; 
                        spacing: 8px;
                }
                QRadioButton::indicator {
                        width: 10px;
                        height: 10px;
                }
                QRadioButton::indicator:unchecked {
                        border: 2px solid #633D3D;
                        background-color: #EDE2E2;
                }
                QRadioButton::indicator:checked {
                        border: 2px solid #633D3D;
                        background-color: #633D3D; 
                }
        """)

        self.check.setStyleSheet("""
                QCheckBox {
                        color:#633D3D ; 
                        spacing: 8px;
                }
                QCheckBox::indicator {
                        width: 10px;
                        height: 10px;
                }
                QCheckBox::indicator:unchecked {
                        border: 2px solid #633D3D;
                        background-color: #EDE2E2;
                }
                QCheckBox::indicator:checked {
                        border: 2px solid #633D3D;
                        background-color: #633D3D; 
                }
        """)

        self.nombre_input.setStyleSheet("""
                QLineEdit {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;              
                        border: 1px solid #633D3D;    
                        border-radius: 2px;           
                        padding: 4px;                  
                }
        """)

        self.email_input.setStyleSheet("""
                QLineEdit {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;              
                        border: 1px solid #633D3D;   
                        border-radius: 2px;          
                        padding: 4px;                
                }
        """)
        self.contraseña_input.setStyleSheet("""
                QLineEdit {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;              
                        border: 1px solid #633D3D;   
                        border-radius: 2px;          
                        padding: 4px;                
                }
        """)


        self.paises.setStyleSheet("""
                QComboBox {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;           
                        border: 1px solid #633D3D; 
                        border-radius: 2px;        
                        padding: 4px; 
                }
                QComboBox:hover {
                        background-color:#633D3D ;        
                }
                QComboBox:focus {
                        border: 1px solid #633D3D;        
                        background-color: #EDE2E2;
                }
                
                QComboBox QAbstractItemView {
                        background-color: #EDE2E2;            
                        color: #633D3D;                       
                        selection-background-color:#633D3D ;  
                        selection-color: #EDE2E2;             
                }
                                  

        """)
        
        self.fecha_nacimiento_input.setStyleSheet("""
                QDateEdit {
                        background-color: #EDE2E2;
                        color: #633D3D;
                        border: 1px solid #633D3D;
                        border-radius: 2px;
                        padding: 4px;
                        font-size: 12px;
                }

                QDateEdit::drop-down {
                        subcontrol-origin: padding;
                        subcontrol-position: top right;
                        width: 20px;
                        border-left: 1px solid #633D3D;
                        background-color: #633D3D;
                }

                QDateEdit::down-arrow {
                        image: none;
                        width: 0px;
                        height: 0px;
                        border: none;
                }

                QCalendarWidget QWidget {
                        background-color: #EDE2E2;
                        color: #633D3D;
                }

                QCalendarWidget QToolButton {
                        background-color: #633D3D;
                        color: #EDE2E2;
                        border: none;
                        margin: 5px;
                        padding-right: 10px;
                }

                QCalendarWidget QToolButton::menu-indicator {
                        image: none;
                        width: 0px;
                        height: 0px;
                }

                QCalendarWidget QSpinBox {
                        background-color: #EDE2E2;
                        color: #633D3D;
                        border: 1px solid #633D3D;
                }

                QCalendarWidget QAbstractItemView {
                        selection-background-color: #633D3D;
                        selection-color: #EDE2E2;
                        background-color: #EDE2E2;
                        color: #633D3D;
                }
                """)



if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec_())