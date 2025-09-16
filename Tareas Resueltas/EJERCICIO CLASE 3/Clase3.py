


# -----------------------------------------------------------------------------
# Ejercicio 5: Personalización visual y validaciones
# -----------------------------------------------------------------------------
# Consigna:
# - Cambia colores, fuentes y tamaño de los widgets para una interfaz moderna.
# - Valida que los campos obligatorios estén completos antes de guardar.
#
# -----------------------------------------------------------------------------
# Sugerencia:
# - Usa QDateEdit para la fecha de nacimiento.
# - Usa QMessageBox para mostrar mensajes.
#

import sys
from PyQt5.QtWidgets import QMessageBox, QDateEdit,QApplication, QWidget, QLabel, QLineEdit, QGridLayout, QPushButton, QVBoxLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QDate
from datetime import date


from PyQt5.QtWidgets import QDialog, QLabel, QLineEdit, QPushButton, QVBoxLayout, QMessageBox

    
class VentanaBusquedaDNI(QDialog):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Buscar por DNI")
        self.setFixedSize(300, 150)
        self.setStyleSheet("""
            QWidget {
                background-color: red;
                border: 1px solid white;   /* Borde negro más ancho */
                padding: 1px;              /* Espacio para borde blanco */
            }
        """)
        fondo_interno = QWidget(self)
        fondo_interno.setStyleSheet("background-color: red; border: 6px solid black;")
        fondo_interno.setGeometry(0, 0, 500, 350)

        layout = QVBoxLayout()

        self.DNI = QLabel("Ingresá el DNI:")
        self.DNI.setFont(QFont('Arial',14,QFont.Bold))
        self.DNI.setAlignment(Qt.AlignCenter)
        self.input_dni = QLineEdit()
        self.input_dni.setPlaceholderText("Ej: 12345678")
        self.DNI.setStyleSheet("""
            QWidget {
                background-color: red;
                border: 3px solid transparent;   /* Borde negro más ancho */
                padding: 1px;              /* Espacio para borde blanco */
            }
        """)
        fondo_interno = QWidget(self)
        fondo_interno.setStyleSheet("background-color: red; border: 6px solid black;")
        fondo_interno.setGeometry(0, 0, 500, 350)

        self.boton_buscar = QPushButton("Buscar")
        self.boton_buscar.clicked.connect(self.buscar_dni)

        layout.addWidget(self.DNI)
        layout.addWidget(self.input_dni)
        layout.addWidget(self.boton_buscar)

        self.setLayout(layout)

    def buscar_dni(self):
        dni_buscado = self.input_dni.text().strip()

        try:
            with open("registros.txt", "r", encoding="utf-8") as archivo:
                for linea in archivo:
                    nombre, apellido, dni, fecha_nac = linea.strip().split(",")
                    if dni == dni_buscado:
                        QMessageBox.information(self, "Resultado",
                            f"Nombre: {nombre}\nApellido: {apellido}\nDNI: {dni}\nFecha de nacimiento: {fecha_nac}")
                        return
            QMessageBox.warning(self, "No encontrado", "No se encontró ningún registro con ese DNI.")
        except FileNotFoundError:
            QMessageBox.warning(self, "Error", "No hay registros guardados aún.")

class VentanaFormulario(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Afiliados - Chacarita Juniors")
        self.setGeometry(100, 100, 500, 350)
        self.setStyleSheet("""
            QWidget {
                background-color: red;
                border: 1.5px solid white;   
                padding: 1px;              
            }
        """)
        fondo_interno = QWidget(self)
        fondo_interno.setStyleSheet("background-color: red; border: 6px solid black;")
        fondo_interno.setGeometry(0, 0, 500, 350)
        layout = QGridLayout()
        self.setLayout(layout)

# Ejercicio 1: Crear la ventana de contexto (formulario de afiliados)
# -----------------------------------------------------------------------------
# Teoría:
# - QWidget es la base para crear ventanas.
# - QGridLayout organiza los widgets en filas y columnas.
# - QLabel y QLineEdit permiten mostrar e ingresar datos.
#
# Consigna:
# - Crear una ventana principal (QWidget) de 500x350, título "Afiliados - Chacarita Juniors".
# - Agregar QLabel grande y centrado: "Formulario de Afiliación".
# - Agregar QLabel y QLineEdit para Nombre, Apellido, DNI y Fecha de nacimiento.  
        
        titulo=QLabel("AFILIADOS - CHACARITA JUNIORS")
        titulo.setFont(QFont('Arial',20,QFont.Bold))
        titulo.setAlignment(Qt.AlignCenter)
        layout.addWidget(titulo,0,0,1,2)
        titulo.setStyleSheet("""
            color: black;
            background-color: transparent;
            border: 2px solid transparent;
            padding: 1px;
        """)

        formulario=QLabel("Formulario de Afiliación")
        formulario.setFont(QFont('Arial',15,QFont.Bold))
        formulario.setAlignment(Qt.AlignCenter)
        layout.addWidget(formulario,1,0,1,2)
        formulario.setStyleSheet("""
            color: black;
            background-color: transparent;
            border: 2px solid transparent;
            padding: 1px;
        """)

        nombre=QLabel("Nombre: ")
        self.nombre_input=QLineEdit()
        nombre.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(nombre,2,0)
        layout.addWidget(self.nombre_input,2,1)

        apellido=QLabel("Apellido: ")
        self.apellido_input=QLineEdit()
        apellido.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(apellido,3,0)
        layout.addWidget(self.apellido_input,3,1)

        dni=QLabel("DNI: ")
        self.dni_input=QLineEdit()
        dni.setFont(QFont("Arial", 12, QFont.Bold))
        layout.addWidget(dni,4,0)
        layout.addWidget(self.dni_input,4,1)

        fecha_nacimiento=QLabel("Fecha de nacimiento: ")
        self.fecha_nacimiento_input=QDateEdit()
        fecha_nacimiento.setFont(QFont("Arial", 12, QFont.Bold))
        self.fecha_nacimiento_input.setCalendarPopup(True)
        self.fecha_nacimiento_input.setDisplayFormat("dd/MM/yyyy")
        self.fecha_nacimiento_input.setDate(QDate(2000, 1, 1))
        layout.addWidget(fecha_nacimiento,5,0)
        layout.addWidget(self.fecha_nacimiento_input,5,1)

        self.ventana_herramientas=VentanaHerramientas(self)


# -----------------------------------------------------------------------------
# Ejercicio 4: Conectar botones de herramientas con el formulario
# -----------------------------------------------------------------------------
# Teoría:
# - Los botones pueden ejecutar funciones que interactúan con la otra ventana.
# - Puedes pasar referencias entre ventanas para manipular datos.
#
# Consigna:
# - Haz que el botón "Guardar" muestre un mensaje con los datos ingresados en el formulario.
# - El botón "Salir" debe cerrar ambas ventanas.
#
    def validar_formulario(self):
        nombre=self.nombre_input.text().strip()
        apellido=self.apellido_input.text().strip()
        dni=self.dni_input.text().strip()
        fecha_nac = self.fecha_nacimiento_input.date().toPyDate()
        
        hoy = date.today()
        edad = hoy.year - fecha_nac.year - ((hoy.month, hoy.day) < (fecha_nac.month, fecha_nac.day))

        errores = []

        if not nombre:
            errores.append("El campo 'Nombre' está vacío.")
        if not apellido:
            errores.append("El campo 'Apellido' está vacío.")
        if not dni.isdigit():
            errores.append("El campo 'Dni' está ingresado incorrectamente, recuende ingresar el DNI sin espacios ni '.'.")
        if edad < 18:
            errores.append("Debés ser mayor de 18 años para registrarte.")
        
        return errores




    def guardar(self):
        nombre=self.nombre_input.text().strip()
        apellido=self.apellido_input.text().strip()
        dni=self.dni_input.text().strip()
        fecha=self.fecha_nacimiento_input.text()


        mensaje = f"""
            <b>¡Registro guardado con éxito!</b><br><br>
            <b>Nombre:</b> {nombre}<br>
            <b>Apellido:</b> {apellido}<br>
            <b>DNI:</b> {dni}<br>
            <b>Fecha de nacimiento:</b> {fecha}
            """
        self.errores=[]
        self.errores=self.validar_formulario()
        
        if self.errores:
            QMessageBox.warning(self, "Error", "\n".join(self.errores))
        else:

            msg = QMessageBox(self)
            msg.setWindowTitle("Éxito")
            msg.setIcon(QMessageBox.Information)
            msg.setTextFormat(Qt.RichText)
            msg.setText(mensaje)
            msg.setStandardButtons(QMessageBox.Ok)
            msg.show()

            with open("registros.txt", "a", encoding="utf-8") as archivo:archivo.write(f"{nombre},{apellido},{dni},{fecha}\n")

            QMessageBox.information(self, "Guardado", "¡Registro completado con éxito!")

    def abrir(self):
        try:
            with open("registros.txt", "r", encoding="utf-8") as archivo:
                contenido = archivo.read()

            QMessageBox.information(self, "Contenido del archivo", contenido)
        except FileNotFoundError:
            QMessageBox.warning(self, "Error", "El archivo no existe aún.")



class VentanaHerramientas(QWidget):
    def __init__(self, ventana):
        super().__init__()
        self.setWindowTitle("Herramientas")
        self.setGeometry(650, 100, 200, 300)
        self.setStyleSheet("""
            QWidget {
                background-color: red;
                border: 1px solid white;   /* Borde negro más ancho */
                padding: 1px;              /* Espacio para borde blanco */
            }
        """)
        fondo_interno = QWidget(self)
        fondo_interno.setStyleSheet("background-color: red; border: 6px solid black;")
        fondo_interno.setGeometry(0, 0, 500, 350)
        layout = QVBoxLayout()
        self.setLayout(layout)
# -----------------------------------------------------------------------------
# Ejercicio 2: Crear la ventana de herramientas
# -----------------------------------------------------------------------------
# Teoría:
# - Otra instancia de QWidget puede funcionar como ventana secundaria.
# - QPushButton permite crear botones de acción.
# - QVBoxLayout organiza widgets en columna.
#
# Consigna:
# - Crear una ventana secundaria de 200x300, título "Herramientas".
# - Agregar botones: "Guardar", "Abrir", "Buscar", "Salir".
        
        self.ventana_principal=ventana

        boton_guardar = QPushButton("Guardar")
        boton_guardar.clicked.connect(self.ventana_principal.guardar)
        layout.addWidget(boton_guardar)

        boton_abrir = QPushButton("Abrir")
        boton_abrir.clicked.connect(self.ventana_principal.abrir)
        layout.addWidget(boton_abrir)

        self.boton_abrir_busqueda = QPushButton("Buscar DNI")
        self.boton_abrir_busqueda.clicked.connect(self.abrir_ventana_dni)
        layout.addWidget(self.boton_abrir_busqueda)

        boton_salir = QPushButton("Salir")
        boton_salir.clicked.connect(QApplication.quit)
        layout.addWidget(boton_salir)

    def abrir_ventana_dni(self):
        ventana = VentanaBusquedaDNI()
        ventana.exec_()

if __name__ == '__main__':
    app = QApplication(sys.argv)

    # -----------------------------------------------------------------------------
# Ejercicio 3: Mostrar ambas ventanas a la vez
# -----------------------------------------------------------------------------
# Teoría:
# - Puedes crear y mostrar varias ventanas instanciando varias clases QWidget.
# - show() en cada ventana las hace visibles simultáneamente.
#
# Consigna:
# - Modifica el script para que ambas ventanas se muestren al ejecutar el programa.
# COMPLETAR: mostrar ambas ventanas

formulario = VentanaFormulario()
herramientas = VentanaHerramientas(formulario)

formulario.show()
herramientas.show()






sys.exit(app.exec_())
