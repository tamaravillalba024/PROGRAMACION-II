
import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QTextEdit, QMenuBar, 
                             QAction, QFileDialog, QMessageBox, QStatusBar,
                             QVBoxLayout, QWidget,QDialog,QLabel,QLineEdit,
                             QPushButton,QHBoxLayout,QFontDialog,)
from PyQt5.QtGui import QKeySequence, QTextCharFormat,QFont, QTextCursor

from PyQt5.QtPrintSupport import QPrintPreviewDialog, QPrinter

class EditorTexto(QMainWindow):
    def __init__(self):
        super().__init__()
        self.archivo_actual = None
        self.setWindowTitle("Editor de Texto")
        self.setGeometry(100, 100, 800, 600)
        
        
        self.editor = QTextEdit()
        self.setCentralWidget(self.editor)
        self.editor.setPlaceholderText("Escribe aquí tu texto...")

        self.crear_barra_estado("Listo")


    def crear_menus(self):
        
        menubar = self.menuBar()
        menu_archivo = menubar.addMenu('&Archivo')
        menu_editar=menubar.addMenu('&Editar')
        menu_ayuda=menubar.addMenu('&Ayuda')
        
        
        accion_nuevo = QAction('&Nuevo', self)
        accion_nuevo.setShortcut(QKeySequence.New)  # Ctrl+N
        accion_nuevo.triggered.connect(self.nuevo_archivo)
        menu_archivo.addAction(accion_nuevo)

        accion_abrir=QAction('&Abrir',self)
        accion_abrir.setShortcut(QKeySequence.Open)
        accion_abrir.triggered.connect(self.abrir_archivo)
        menu_archivo.addAction(accion_abrir)

        accion_guardar=QAction('&Guardar',self)
        accion_guardar.setShortcut(QKeySequence.Save)
        accion_guardar.triggered.connect(self.guardar_archivo)
        menu_archivo.addAction(accion_guardar)

        accion_salir=QAction('&Salir',self)
        accion_salir.setShortcut(QKeySequence.Quit)
        accion_salir.triggered.connect(self.salir)
        menu_archivo.addAction(accion_salir)

        accion_vista_previa = QAction('Vista previa de impresión', self)
        accion_vista_previa.setShortcut("Ctrl+Shift+P")
        accion_vista_previa.triggered.connect(self.vista_previa_impresion)
        menu_archivo.addAction(accion_vista_previa)
        
        accion_cortar = QAction('Cor&tar', self)
        accion_cortar.setShortcut(QKeySequence.Cut)
        accion_cortar.triggered.connect(self.editor.cut)
        menu_editar.addAction(accion_cortar)
        
        accion_copiar = QAction('&Copiar', self)
        accion_copiar.setShortcut(QKeySequence.Copy)
        accion_copiar.triggered.connect(self.editor.copy)
        menu_editar.addAction(accion_copiar)
        
        accion_pegar = QAction('&Pegar', self)
        accion_pegar.setShortcut(QKeySequence.Paste)
        accion_pegar.triggered.connect(self.editor.paste)
        menu_editar.addAction(accion_pegar)
        
        accion_buscar_reemplazar=QAction('Buscar y &Reemplazar',self)
        accion_buscar_reemplazar.setShortcut("Ctrl+F")
        accion_buscar_reemplazar.triggered.connect(self.buscar_reemplazar)
        menu_editar.addAction(accion_buscar_reemplazar)

        accion_negrita = QAction('&Negrita', self)
        accion_negrita.setShortcut("Ctrl+B")
        accion_negrita.triggered.connect(self.aplicar_negrita)
        menu_editar.addAction(accion_negrita)

        accion_cursiva = QAction('&Cursiva', self)
        accion_cursiva.setShortcut("Ctrl+I")
        accion_cursiva.triggered.connect(self.aplicar_cursiva)
        menu_editar.addAction(accion_cursiva)

        accion_fuente = QAction('Configurar &Fuente...', self)
        accion_fuente.setShortcut("Ctrl+T")
        accion_fuente.triggered.connect(self.configurar_fuente)
        menu_editar.addAction(accion_fuente)

        
        accion_acerca_de = QAction('&Acerca de...', self)
        accion_acerca_de.setShortcut("Ctrl+I")
        accion_acerca_de.triggered.connect(self.acerca_de)
        menu_ayuda.addAction(accion_acerca_de)





    def nuevo_archivo(self):

        if self.editor.document().isModified():
            respuesta = QMessageBox.question(self, 'Nuevo archivo',
                                           '¿Desea guardar los cambios?',
                                           QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
            if respuesta == QMessageBox.Yes:
                self.guardar_archivo()
            elif respuesta == QMessageBox.Cancel:
                return
        
        self.editor.clear()
        self.archivo_actual = None
        self.setWindowTitle("Editor - Nuevo documento")
        self.crear_barra_estado("Nuevo documento creado")
    
    def abrir_archivo(self):
        archivo, _ = QFileDialog.getOpenFileName(self, 'Abrir archivo', '', 'Archivos de texto (*.txt)')
        if archivo:
             try:
                 with open(archivo, 'r', encoding='utf-8') as f:
                     contenido = f.read()
                     self.editor.setPlainText(contenido)
                     self.crear_barra_estado("Archivo abierto correctamente")
             except Exception as e:
                 QMessageBox.warning(self, 'Error', f'No se pudo abrir el archivo:\n{e}')

    def guardar_archivo(self):
        if self.archivo_actual:
            try:
                with open(self.archivo_actual, 'w', encoding='utf-8') as f:
                    f.write(self.editor.toPlainText())

                self.setWindowTitle(f"Editor - {self.archivo_actual}")
                self.statusBar().showMessage(f"Archivo guardado: {self.archivo_actual}", 3000)
                self.editor.document().setModified(False)

            except Exception as e:
                QMessageBox.critical(self, 'Error al guardar',
                                    f'No se pudo guardar el archivo:\n{str(e)}')
        else:
            self.guardar_como()

    def guardar_como(self):
        archivo, _ = QFileDialog.getSaveFileName(
            self,
            'Guardar archivo como',
            '',
            'Archivos de texto (*.txt);;Todos los archivos (*.*)'
        )

        if archivo:
            self.archivo_actual = archivo
            self.guardar_archivo()
        else:
            self.statusBar().showMessage("Guardado cancelado", 3000)

    def acerca_de(self):
        
        QMessageBox.information(self, 'Acerca de', 
                                'Editor de Texto v1.0\n\nCreado con PyQt5\nPara aprender desarrollo de interfaces.')
        
    def salir(self):
        
        respuesta = QMessageBox.question(self, 'Salir', 
                                         '¿Desea guardar los cambios antes de salir?',
                                         QMessageBox.Yes | QMessageBox.No | QMessageBox.Cancel)
        if respuesta == QMessageBox.Yes:
             self.guardar_archivo()
        elif respuesta == QMessageBox.No:
             self.close()
        
    def crear_barra_estado(self,mensaje):
        
        self.statusBar().showMessage(mensaje)
        
    def buscar_reemplazar(self):
        dialogo = QDialog(self)
        dialogo.setWindowTitle("Buscar y Reemplazar")

        etiqueta_buscar = QLabel("Buscar:")
        entrada_buscar = QLineEdit()
        etiqueta_reemplazar = QLabel("Reemplazar con:")
        entrada_reemplazar = QLineEdit()

        boton_buscar = QPushButton("Buscar")
        boton_reemplazar = QPushButton("Reemplazar todo")

        layout = QVBoxLayout()
        layout.addWidget(etiqueta_buscar)
        layout.addWidget(entrada_buscar)
        layout.addWidget(etiqueta_reemplazar)
        layout.addWidget(entrada_reemplazar)

        botones_layout = QHBoxLayout()
        botones_layout.addWidget(boton_buscar)
        botones_layout.addWidget(boton_reemplazar)
        layout.addLayout(botones_layout)

        dialogo.setLayout(layout)

        def buscar():
            texto = entrada_buscar.text()
            if texto:
                cursor = self.editor.textCursor()
                documento = self.editor.document()
                encontrado = documento.find(texto, cursor)
                if encontrado.isNull():
                    QMessageBox.information(dialogo, "Buscar", "Texto no encontrado.")
                else:
                    self.editor.setTextCursor(encontrado)

        def reemplazar():
            buscar_texto = entrada_buscar.text()
            reemplazar_texto = entrada_reemplazar.text()
            if buscar_texto:
                contenido = self.editor.toPlainText()
                nuevo_contenido = contenido.replace(buscar_texto, reemplazar_texto)
                self.editor.setPlainText(nuevo_contenido)
                QMessageBox.information(dialogo, "Reemplazar", "Reemplazo completado.")


        boton_buscar.clicked.connect(buscar)
        boton_reemplazar.clicked.connect(reemplazar)

        dialogo.exec_()
    
    def vista_previa_impresion(self):
        impresora = QPrinter(QPrinter.HighResolution)
        vista_previa = QPrintPreviewDialog(impresora, self)
        vista_previa.setWindowTitle("Vista previa de impresión")
        vista_previa.paintRequested.connect(self.editor.print_)
        vista_previa.exec_()

    def aplicar_negrita(self):
        cursor = self.editor.textCursor()
        if not cursor.hasSelection():
            return
        formato = QTextCharFormat()
        formato.setFontWeight(QFont.Bold)
        cursor.mergeCharFormat(formato)

    def aplicar_cursiva(self):
        cursor = self.editor.textCursor()
        if not cursor.hasSelection():
            return
        formato = QTextCharFormat()
        formato.setFontItalic(True)
        cursor.mergeCharFormat(formato)

    def configurar_fuente(self):
        fuente_actual = self.editor.currentFont()
        fuente, ok = QFontDialog.getFont(fuente_actual, self, "Seleccionar fuente")
        if ok:
            formato = QTextCharFormat()
            formato.setFont(fuente)

            cursor = self.editor.textCursor()
            cursor.select(QTextCursor.Document)
            cursor.mergeCharFormat(formato)

            self.editor.setTextCursor(cursor)
            self.crear_barra_estado(f"Fuente: {fuente.family()}, Tamaño: {fuente.pointSize()}")


if __name__ == '__main__':
    app = QApplication(sys.argv)
    editor = EditorTexto()
    editor.crear_menus()
    editor.show()
    sys.exit(app.exec_())

