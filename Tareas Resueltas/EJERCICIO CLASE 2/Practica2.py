import sys
from PyQt5.QtWidgets import QMessageBox,QApplication,QSpinBox, QPushButton,QRadioButton, QHBoxLayout,QButtonGroup, QDateEdit, QComboBox,QWidget, QLabel, QLineEdit, QGridLayout
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt, QDate
from datetime import date


class Ventana(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Compra de Pasaje Aéreo")
        self.setGeometry(100, 100, 500, 350)
        layout = QGridLayout()
        self.setLayout(layout)

        titulo=QLabel("COMPRA DE PASAJE AEREO")
        titulo.setFont(QFont("Arial", 16, QFont.Bold))
        titulo.setAlignment(Qt.AlignCenter)
        layout.addWidget(titulo,0,0,1,2)

        formulario=QLabel("Formulario de Compra")
        formulario.setFont(QFont('Arial',15,QFont.Bold))
        formulario.setAlignment(Qt.AlignCenter)
        layout.addWidget(formulario,1,0,1,2)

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


        origen=QLabel("Origen: ")
        origen.setFont(QFont("Arial",12,QFont.Bold))
        self.ciudades=QComboBox()
        self.ciudades.addItem("")
        self.ciudades.addItems(["Buenos Aires","Rosario","Córdoba"])
        
        layout.addWidget(origen,5,0)
        layout.addWidget(self.ciudades,5,1)

        destino=QLabel("Destino: ")
        destino.setFont(QFont("Arial",12,QFont.Bold))
        self.ciudades1=QComboBox()
        self.ciudades1.addItem("")
        self.ciudades1.addItems(["París","Nueva York","Río de Janeiro"])

        layout.addWidget(destino,6,0)
        layout.addWidget(self.ciudades1,6,1)

        fecha_vuelo=QLabel("Fecha de vuelo: ")
        self.fecha_vuelo_input=QDateEdit()
        fecha_vuelo.setFont(QFont("Arial", 12, QFont.Bold))
        self.fecha_vuelo_input.setCalendarPopup(True)
        self.fecha_vuelo_input.setDisplayFormat("dd/MM/yyyy")
        self.fecha_vuelo_input.setDate(QDate(2000, 1, 1))
        layout.addWidget(fecha_vuelo,7,0)
        layout.addWidget(self.fecha_vuelo_input,7,1)


        clase=QLabel("Clase: ")
        clase.setFont(QFont("Arial",12,QFont.Bold))
        
        opcion_turista=QRadioButton("Turista")
        opcion_ejecutiva=QRadioButton("Ejecutiva")
        self.opciones=QButtonGroup()
        self.opciones.addButton(opcion_turista)
        self.opciones.addButton(opcion_ejecutiva)
        
        caja_clase=QHBoxLayout()
        caja_clase.addWidget(opcion_turista)
        caja_clase.addWidget(opcion_ejecutiva)
        contenedor_clase = QWidget()
        contenedor_clase.setLayout(caja_clase)
        contenedor_clase.setFixedHeight(35)

        layout.addWidget(clase,8,0)
        layout.addWidget(contenedor_clase,8,1)

        cantidad = QLabel("Cantidad de pasajeros:")
        cantidad.setFont(QFont("Arial",12,QFont.Bold))
        cantidad_pasajeros = QSpinBox()
        cantidad_pasajeros.setMinimum(1)
        cantidad_pasajeros.setMaximum(10)

        layout.addWidget(cantidad,9,0)
        layout.addWidget(cantidad_pasajeros,9,1)

        self.comprar=QPushButton("Comprar")
        self.comprar.clicked.connect(self.validar_formulario)
        layout.addWidget(self.comprar,10,1)



        self.setStyleSheet("""
                QComboBox {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;           
                        border: 1px solid #633D3D; 
                        border-radius: 2px;        
                        padding: 4px; 
                }
                QComboBox:hover {
                        background-color:#633D3D ;        /* Fondo al pasar el mouse */
                }
                QComboBox:focus {
                        border: 1px solid #633D3D;        /* Borde azul al enfocar */
                        background-color: #EDE2E2;
                }
                
                QComboBox QAbstractItemView {
                        background-color: #EDE2E2;            
                        color: #633D3D;                       
                        selection-background-color:#633D3D ;  
                        selection-color: #EDE2E2;             
                }
                QLineEdit {
                        color:#633D3D ;              
                        background-color:#EDE2E2 ;
                        font-size: 12px;              
                        border: 1px solid #633D3D;   
                        border-radius: 2px;          
                        padding: 4px;                
                }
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
                QLabel {
                        background-color: #EDE2E2 ;
                        color:#633D3D ;
                        border: 2px solid #633D3D;
                        padding: 2px;
                }
                QPushButton {
                        background-color: "#452828";
                        color: white;
                        font-weight: bold;
                        padding: 8px;
                        border-radius: 5px;
                }
                
            """)
        self.fecha_vuelo_input.setStyleSheet("""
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
                    background-color: transparent;
                }

                QDateEdit::down-arrow {
                    image: none;
                    width: 0;
                    height: 0;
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
                    padding-right: 10px; /* opcional: da espacio al texto */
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
        cantidad_pasajeros.setStyleSheet("""
                QSpinBox {
                    background-color: #EDE2E2;
                    color: #633D3D;
                    border: 1px solid #633D3D;
                    border-radius: 2px;
                    padding: 4px;
                    font-size: 12px;
                }

                QSpinBox::up-button {
                    subcontrol-origin: border;
                    subcontrol-position: top right;
                    width: 16px;
                    background-color: transparent;
                    border-left: 1px solid #633D3D;
                }

                QSpinBox::down-button {
                    subcontrol-origin: border;
                    subcontrol-position: bottom right;
                    width: 16px;
                    background-color: transparent;
                    border-left: 1px solid #633D3D;
                }

                QSpinBox::up-arrow, QSpinBox::down-arrow {
                    image: none;
                    width: 0px;
                    height: 0px;
                }
            """)


    def validar_formulario(self):
        nombre=self.nombre_input.text().strip()
        apellido=self.apellido_input.text().strip()
        dni=self.dni_input.text().strip()

        fecha_vuelo = self.fecha_vuelo_input.date().toPyDate()
        clase=self.opciones.checkedButton()
        mensaje = f"""
            <b>¡Registro guardado con éxito!</b><br><br>
            <b>Nombre:</b> {nombre}<br>
            <b>Apellido:</b> {apellido}<br>
            <b>DNI:</b> {dni}<br>
            <b>Fecha de vuelo:</b> {fecha_vuelo}<br>
            <b>Clase::</b> {clase}<br>
            """
        
        hoy = date.today()
        
        errores = []

        if not nombre:
            errores.append("El campo 'Nombre' está vacío.")
        if not apellido:
            errores.append("El campo 'Apellido' está vacío.")
        if not dni.isdigit():
            errores.append("El campo 'Dni' está ingresado incorrectamente, recuende ingresar el DNI sin espacios ni '.'.")
        if fecha_vuelo>hoy:
            errores.append("Fecha errónea.")
        

        if errores:
            QMessageBox.warning(self, "Error", "\n".join(errores))
        else:
            QMessageBox.information(self, "Éxito", "¡Registro completado con éxito!")
            msg = QMessageBox(self)
            msg.setWindowTitle("Éxito")
            msg.setIcon(QMessageBox.Information)
            msg.setTextFormat(Qt.RichText)
            msg.setText(mensaje)
            msg.setStandardButtons(QMessageBox.Ok)
            msg.show()



if __name__ == '__main__':
    app = QApplication(sys.argv)
    ventana = Ventana()
    ventana.show()
    sys.exit(app.exec_())
