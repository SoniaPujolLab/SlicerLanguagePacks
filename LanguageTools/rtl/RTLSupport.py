import qt
from slicer.ScriptedLoadableModule import *


class RTLManager:
    """
    RTL support manager. May be used to activate/deactivate RTL support
    """

    def enableRTL(self):
        """
        Enable RTL support for the entire application
        """
        try:
            # Set application layout direction to RTL
            app = qt.QApplication.instance()
            app.setLayoutDirection(qt.Qt.RightToLeft)

            # Apply global stylesheet for RTL support
            app.setStyleSheet("""
                * {
                    font-family: Arial;
                    text-align: right;
                }
                QPushButton, QToolButton {
                    text-align: center;
                }
                QLabel, QLineEdit, QComboBox, QCheckBox, QRadioButton {
                    text-align: right;
                }
                QMenuBar::item {
                    padding: 4px 8px;
                }
                QMenu::item {
                    padding: 4px 25px 4px 20px;
                }
            """)

            # Apply RTL to all existing widgets
            for widget in app.topLevelWidgets():
                self.applyRTLToWidget(widget)

                # Apply RTL text alignment to all buttons and labels
                self.applyRTLTextAlignment(widget)

            # Force update all widgets
            app.processEvents()

        except Exception as e:
            # Show error message if something goes wrong
            print("An unexpected error happened when activating RTL support")
            import traceback
            error_msg = f"{str(e)}\n\n{traceback.format_exc()}"
            print(error_msg)

    def applyRTLTextAlignment(self, widget):
        """
        Apply RTL text alignment to all supported widgets
        """
        try:
            # Buttons do not need special handling: Qt mirrors them based on the layout direction

            # Apply to labels
            if isinstance(widget, qt.QLabel):
                widget.setAlignment(qt.Qt.AlignRight | qt.Qt.AlignVCenter | qt.Qt.AlignAbsolute)
                widget.setIndent(5)

            # Apply to line edits
            elif isinstance(widget, qt.QLineEdit):
                widget.setAlignment(qt.Qt.AlignRight | qt.Qt.AlignVCenter)
                widget.setLayoutDirection(qt.Qt.RightToLeft)
                widget.setStyleSheet("""
                    QLineEdit {
                        text-align: right;
                        padding-right: 5px;
                    }
                """)

            # Apply to text edits
            elif isinstance(widget, qt.QTextEdit):
                widget.setAlignment(qt.Qt.AlignRight)
            elif isinstance(widget, qt.QPlainTextEdit):
                # QPlainTextEdit does not have setAlignment method, therefore set alignment in the document
                widget.document().setDefaultTextOption(qt.QTextOption(qt.Qt.AlignRight | qt.Qt.AlignVCenter))

            # Apply to combo boxes
            elif isinstance(widget, qt.QComboBox):
                widget.setLayoutDirection(qt.Qt.RightToLeft)
                widget.setStyleSheet("""
                    QComboBox {
                        text-align: right;
                        padding-right: 5px;
                    }
                    QComboBox QAbstractItemView {
                        text-align: right;
                    }
                """)

            # Apply to checkboxes and radio buttons
            elif isinstance(widget, (qt.QCheckBox, qt.QRadioButton)):
                widget.setLayoutDirection(qt.Qt.RightToLeft)
                widget.setStyleSheet("""
                    QCheckBox, QRadioButton {
                        spacing: 5px;
                    }
                """)

            # Apply to group boxes
            elif isinstance(widget, qt.QGroupBox):
                widget.setLayoutDirection(qt.Qt.RightToLeft)

            # Apply to tab widgets
            elif isinstance(widget, qt.QTabWidget):
                widget.setLayoutDirection(qt.Qt.RightToLeft)
                widget.setStyleSheet("""
                    QTabBar::tab {
                        padding: 5px 10px;
                    }
                """)

            # Force update the widget
            widget.update()

            # Apply to all children recursively
            for child in widget.children():
                # isinstance(child, qt.QWidget) cannot be used, because it is False for subclasses of QWidget in PythonQt
                if hasattr(child, 'setLayoutDirection'):
                    self.applyRTLTextAlignment(child)

        except Exception as e:
            # Silently ignore any errors to prevent crashing the application
            pass

    def applyRTLToWidget(self, widget):
        """
        Recursively apply RTL to a widget and all its children
        """
        try:
            if widget is None:
                return

            # Skip widgets that are already processed
            # if hasattr(widget, '_rtl_processed'):
            #     return

            # Mark as processed
            # widget._rtl_processed = True

            # Set layout direction
            if hasattr(widget, 'layoutDirection'):
                widget.setLayoutDirection(qt.Qt.RightToLeft)

            # Special handling for C++ widgets
            widget_class = widget.metaObject().className()

            # Handle C++ widgets with specific class names
            if 'ctkPushButton' in widget_class or 'qMRMLNodeComboBox' in widget_class or 'qMRMLSliderWidget' in widget_class:
                # Apply RTL styles to C++ widgets
                current_style = widget.styleSheet() or ""
                widget.setStyleSheet(current_style + """
                    * {
                        text-align: right;
                        font-family: Arial;
                    }
                    QPushButton, QToolButton {
                        text-align: center;
                    }
                    QLabel, QLineEdit, QComboBox, QCheckBox, QRadioButton {
                        text-align: right;
                    }
                """)

                # Force update
                widget.update()
                widget.updateGeometry()

            # Apply to all children
            for child in widget.children():
                if isinstance(child, qt.QWidget):
                    self.applyRTLToWidget(child)

        except Exception as e:
            # Silently ignore any errors to prevent crashing the application
            pass
