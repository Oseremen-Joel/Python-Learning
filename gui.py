# tutorial: https://www.pythonguis.com/



# Only needed for access to command line arguments
import sys
import random
import time
# You need one (and only one) QApplication instance per application.
# Pass in sys.argv to allow command line arguments for your app.
# If you know you won't use command line arguments QApplication([]) works too.

"""
sets text to be:
label.setAlignment(Qt.AlignVcenter) # vertically center
label.setAlignment(Qt.AlignRight) # Horizontally right
label.setAlignment(Qt.AlignHCenter) # Horizontally center
label.setAlignment(Qt.AlignLeft) # Horizontally left
label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # Center & Top
label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # Center & Bottom
label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) # Center & Center
label.setAlignment(Qt.AlignHCenter | Qt.AlignCenter) # Center & Center
"""

"""
self.setWindowIcon(QIcon("bug.png")) #creates a window item with the image bug.png
        label = QLabel("Hello",self) # creates a label that says hello
        label.setFont(QFont("Consolas",15)) #sets the label font to consolas size 15
        label.setGeometry(1300,900,500,100) # sets the x-pos,y-pos, width and height of the label
        label.setStyleSheet("color: rgb(255,0,0); " #sets the text color to red
                            "background-color: rgb(0,0,255); " #sets the text background colour to blue
                            "font-weight: bold;" #sets font weight to bold
                            "font-style: itallic;" #makes font itallic
                            "text-decoration: underline;"# adds an underline to the text
                            )
label = QLabel(self)
        pixmap = QPixmap("bug.png") # registers the image on a pixel map
        label.setPixmap(pixmap) # loads the image on the label
        label.setScaledContents(True) # scales the image so all of it fits in the label
        label.setGeometry((self.width() - label.width())//2,(self.height() - label.height())//2,
        label.width(),label.height()) # Finds the midpoint of the length and height to place the image in the middle of the screen

    self.initUI()

    def initUI(self): # a function to create a widget, add layout managers to customsize it, and add that widget to the main window
        central_widget = QWidget() #creates a widget
        self.setCentralWidget(central_widget)

        label1 = QLabel("#1") # creates a label on the central widget and gives it the text "#1"
        label2 = QLabel("#2")
        label3 = QLabel("#3")
        label4 = QLabel("#4")
        label5 = QLabel("#5")

        label1.setStyleSheet("background-color: red;") # sets the background color to the label of "label1" to red
        label2.setStyleSheet("background-color: blue;")
        label3.setStyleSheet("background-color: grey;")
        label4.setStyleSheet("background-color: black;")
        label5.setStyleSheet("background-color: green;")

        vbox = QVBoxLayout() # creates a vertical box layout, this aligns each label vertically in their own boxes

        vbox.addWidget(label1) # adds this box layout to "label1"
        vbox.addWidget(label2)
        vbox.addWidget(label3)
        vbox.addWidget(label4)
        vbox.addWidget(label5)

        central_widget.setLayout(vbox)

        self.label = QLabel("Hello",self)
        self.initUI()
    def initUI(self):
        self.button = QPushButton("Click me!",self) # creates a button with text "click me!""
        self.button.setGeometry(150,200,200,100) # sets the x-pos,y-pos, width and height of the button
        self.button.setStyleSheet("font-size: 30px;") # sets the font size to 30
        self.button.clicked.connect(self.on_click) # connects the function to the click signal, so it performs the function when the signal is fired
        
        self.label.setGeometry(150,300,200,100)
        self.label.setStyleSheet("font-size: 50px;")

    def on_click(self): # the function to be connected to the signal
        print("click")
        self.button.setText("You clicked!")
        ------------------------------------------------
        self.checkbox = QCheckBox("Do you like food?",self) # creates a checkbox
        self.initUI()
        def initUI(self):
        self.checkbox.setGeometry(0,0,500,100)
        self.checkbox.setStyleSheet("font-size: 30px"
                                    "font-family: Consolas;")
        self.checkbox.setChecked(False) # sets the checkbox to not checked
        self.checkbox.stateChanged.connect(self.checkbox_changed) # connects the function to the signal when the "state" of the checkbox changes

    def checkbox_changed(self,state): # creates a function that prints an output when the box is checked
        if state == Qt.Checked:
            print("Does this work?")
        else:
            print("I don't think it does")
    --------------------------------------------
    self.radio1 = QRadioButton("Visa",self) # creates a radio button gui widget and sets the parent to the mainwindow
        self.radio2 = QRadioButton("Mastercard",self)
        self.radio3 = QRadioButton("Gift-card",self)
        self.button_group1 = QButtonGroup(self) # creating button groups, this allows you to put multiple buttons in each group where you can only select one button at a time per group
        self.button_group2 = QButtonGroup(self)
        self.initUI()
        
        
    def initUI(self):
        self.radio1.setGeometry(0,0,300,50)
        self.radio2.setGeometry(0,50,300,50)
        self.radio3.setGeometry(0,100,300,50)

        self.button_group1.addButton(self.radio1) # adding the qradiobuttons to the button groups
        self.button_group1.addButton(self.radio2)
        self.button_group2.addButton(self.radio3)

        self.setStyleSheet("QRadioButton{"
                "font-size: 30px;"
                "font-family: Consolas;"    
                "padding: 10px;"       
         "}" ) # This css designer applies to all radio buttons
        self.radio1.toggled.connect(self.radio_button_changed) # connects the radio button toggled event to the radio button toggled function
        self.radio2.toggled.connect(self.radio_button_changed)
        self.radio3.toggled.connect(self.radio_button_changed)
    def radio_button_changed(self): # this functions runs when the radio button is toggled on, it prints the name of the radio button
        radio_signal = self.sender() # gets the radio button that recieved the signal
        if radio_signal.isChecked(): # checks if the radio button is toggled on
            print(f"{radio_signal.text()} is selected") # prints the text on the radio button
    ---------------------------------------------------------------------
    self.line_edit = QLineEdit(self) # creates a text box
        self.button = QPushButton("Enter",self) # creates a button
        self.initUI()

    def initUI(self):
        self.line_edit.setGeometry(10,10,200,40)
        self.button.setGeometry(210,10,100,40)
        self.line_edit.setStyleSheet("font-size: 25px;" 
                                  "font-family: Consolas;"        
                                  )
        self.button.setStyleSheet("font-size: 25px;"
                                "font-family: Consolas;"        
                                  )
        self.line_edit.setPlaceholderText("Type in your name") # sets the paceholder text
        self.button.clicked.connect(self.submit) # conect the button clicked even to the function

    def submit(self): # this function prints "hello" then the text present in the text box
        text = self.line_edit.text() # gets the text present in the  text box
        print(f"Hello {text}")
    --------------------------------------------------------
     self.button1 = QPushButton("#1")
        self.button2 = QPushButton("#2")
        self.button3 = QPushButton("#3")
        self.initUI()

    def initUI(self):
        central_widget = QWidget()
        self.setCentralWidget(central_widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)

        central_widget.setLayout(hbox)
        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")

        self.setStyleSheet(
        QPushButton{
        font-size: 4opx;
        font-family: Consolas;
        padding: 15px 75px;
        margin: 25px;
        border: 4px soild;
        border-radius: 15px;

        }
        QPushButton#button1{
            background-color: red;
        }
        QPushButton#button2{
            background-color: green;
        }
         QPushButton#button3{
            background-color: blue;
        }
         QPushButton#button1:hover{
            background-color: blue;
        }
        QPushButton#button2:hover{
            background-color: red;
        }
         QPushButton#button3:hover{
            background-color: green;
        }

        )
"""

# Create a Qt widget, which will be our window.

from PyQt5.QtCore import ( # holds non gui classes
Qt,
QSize,
)
from PyQt5.QtGui import ( #imports the classes used to design gui
QColor,
QFont, # allows the user to work with fonts for text
QIcon, # allows the user to add images (icons)
QPixmap, #used for handling and displaying images
QPalette, 
)


from PyQt5.QtWidgets import (
    QAction, 
    QApplication,
    QCheckBox, #  allows you to use checkboxes
    QButtonGroup, # Groups buttons together
    QComboBox,
    QDateEdit,
    QDateTimeEdit,
    QDial,
    QDoubleSpinBox,
    QFontComboBox,
    QGridLayout, # this aligns each label in grid form in their own boxes, you can choose a segment on the grid by passing in arguments
    QHBoxLayout, # this aligns each label horizontally in their own boxes
    QLabel, # allows you to use and design labels
    QLCDNumber,
    QLineEdit, # allows you to use "text-boxes"
    QListWidget,
    QMainWindow,
    QProgressBar,
    QPushButton, # allows you to use and design buttons
    QRadioButton, # allows you to use and design "Multiple choice" buttond
    QSlider,
    QSpinBox,
    QStackedLayout,
    QStatusBar,
    QTabWidget,
    QTimeEdit,
    QToolBar, 
    QVBoxLayout, # this aligns each label vertically in their own boxes
    QWidget,
)

# Subclass QMainWindow to customize your application's main window


class MainWindow(QMainWindow): # this class is like a blueprint for making windows
    def __init__(self): # self is the reference to the main class (QMainwindow)
        super().__init__() #inherts the methods from QMainwindow
       
        
        
        
       
        
       


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
   
    
   
    sys.exit(app.exec_())
    
    

if __name__ == "__main__":
    main() 