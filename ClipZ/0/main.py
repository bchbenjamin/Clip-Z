import sys
from PyQt5 import QtWidgets, QtGui, QtCore
# Import the VideoEditorGUI class from your project file.
# Make sure the file name “IDT project.py” is renamed to a valid Python module name (e.g., IDT_project.py).
from IDT_project import VideoEditorGUI

if __name__ == "__main__":
    # Enable High DPI scaling for better visuals on high resolution displays.
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_EnableHighDpiScaling, True)
    QtWidgets.QApplication.setAttribute(QtCore.Qt.AA_UseHighDpiPixmaps, True)

    app = QtWidgets.QApplication(sys.argv)

    # Improve the application's look by applying a custom dark stylesheet.
    dark_stylesheet = """
    QMainWindow {
        background-color: #2b2b2b;
    }
    QWidget {
        background-color: #3c3f41;
        color: #ffffff;
        font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        font-size: 12pt;
    }
    QPushButton {
        background-color: #4e5254;
        border: 1px solid #1e1e1e;
        padding: 5px;
        border-radius: 3px;
    }
    QPushButton:hover {
        background-color: #616367;
    }
    QLineEdit, QSpinBox, QDoubleSpinBox, QComboBox {
        background-color: #4e5254;
        color: #ffffff;
        border: 1px solid #1e1e1e;
        padding: 3px;
        border-radius: 3px;
    }
    QLabel {
        color: #ffffff;
    }
    QTabWidget::pane {
        border: 1px solid #1e1e1e;
    }
    QTabBar::tab {
        background: #4e5254;
        padding: 10px;
        margin: 1px;
        border-top-left-radius: 4px;
        border-top-right-radius: 4px;
    }
    QTabBar::tab:selected {
        background: #2b2b2b;
        border-bottom: 1px solid #2b2b2b;
    }
    QMessageBox {
        background-color: #3c3f41;
        color: #ffffff;
    }
    """
    app.setStyleSheet(dark_stylesheet)

    # Optionally, set a window icon for the application if you have one.
    # Example:
    # icon = QtGui.QIcon("resources/icon.png")
    # app.setWindowIcon(icon)

    # Create and display the main video editor window.
    editor_window = VideoEditorGUI()
    editor_window.setWindowTitle("IDT Video Editor")
    editor_window.resize(1024, 768)
    editor_window.show()

    # Execute the application's main loop.
    sys.exit(app.exec_())
