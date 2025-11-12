import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QAction, QTextEdit, QFileDialog, QMessageBox

from PyQt5.QtGui import QIcon

class TextEditor(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQt5 Text Editor")
        self.resize(700, 500)
        self.text_area = QTextEdit()
        self.setCentralWidget(self.text_area)

        # Create actions
        open_action = QAction(QIcon("open.png"), "Open", self)
        save_action = QAction(QIcon("save.png"), "Save", self)
        exit_action = QAction(QIcon("exit.png"), "Exit", self)

        open_action.triggered.connect(self.open_file)
        save_action.triggered.connect(self.save_file)
        exit_action.triggered.connect(self.close)

        # Menubar
        menu = self.menuBar()
        file_menu = menu.addMenu("File")
        file_menu.addAction(open_action)
        file_menu.addAction(save_action)
        file_menu.addSeparator()
        file_menu.addAction(exit_action)

        # Toolbar
        toolbar = self.addToolBar("Toolbar")
        toolbar.addAction(open_action)
        toolbar.addAction(save_action)

        # Status Bar
        self.statusBar().showMessage("Ready")

        # Global Style
        self.setStyleSheet("""
            QMainWindow{
                background-color: #fafafa;
            }
            QTextEdit {
                font-family: 'Consolas';
                font-size: 14px;
                border: 1px solid #ccc;
                padding: 5px;
            }
        """)

    def open_file(self):
        path, _ = QFileDialog.getOpenFileName(self, "Open File", "", "Text Files (*.txt)")
        if path:
            with open(path, "r", encoding="utf-8") as file:
                self.text_area.setText(file.read())
            self.statusBar().showMessage(f"Open: {path}")

    def save_file(self):
        path, _ = QFileDialog.getSaveFileName(self, "Save File", "", "Text Files (*.txt)")
        if path:
            with open(path, "w", encoding="utf-8") as file:
                file.write(self.text_area.toPlainText())
            QMessageBox.information(self, "Saved", "File saved successfully!")


app = QApplication(sys.argv)
window = TextEditor()
window.show()
sys.exit(app.exec_())