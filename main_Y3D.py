import sys
import os  # Library for interacting with the operating system
os.environ['ETS_TOOLKIT'] = 'qt4'
#Add code to suppress warnings
import warnings
warnings.filterwarnings('ignore')
#End of code
from wsgiref.validate import validator
from mayavi import mlab
from traits.api import HasTraits, Instance, Range, on_trait_change
from traitsui.api import View, Item, Group
from mayavi.core.ui.api import MayaviScene, SceneEditor, MlabSceneModel
from mayavi.core.api import PipelineBase
from PyQt5.QtWidgets import QSizePolicy
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.backends.backend_qt5 import NavigationToolbar2QT as NavigationToolbar
from matplotlib.figure import Figure
from math import factorial
import numpy as np
from calculate_psi import *
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.QtWidgets import QMainWindow, QApplication
from PyQt5 import QtCore, QtGui, QtWidgets
from matplotlib import rcParams
from traits.api import HasTraits, Instance, on_trait_change
from traitsui.api import View, Item
from mayavi.core.ui.api import MayaviScene, MlabSceneModel, \
    SceneEditor
from pyface.qt import QtGui, QtCore
#Add code to suppress warnings
import warnings
warnings.filterwarnings('ignore')
#End of code
config = {
    "font.family": 'serif',
    "mathtext.fontset": 'stix',
    "font.serif": ['SimSun'],
}
rcParams.update(config)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("../r2 (2)/ico.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
        MainWindow.setWindowIcon(icon)
        self.centralwidget = QtWidgets.QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        self.line = QtWidgets.QFrame(self.centralwidget)
        self.line.setFrameShape(QtWidgets.QFrame.VLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")
        self.horizontalLayoutWidget_2 = QtWidgets.QWidget(self.centralwidget)
        self.horizontalLayoutWidget_2.setObjectName("horizontalLayoutWidget_2")
        self.horizontalLayout_2 = QtWidgets.QHBoxLayout(self.horizontalLayoutWidget_2)
        self.horizontalLayout_2.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_2.setObjectName("horizontalLayout_2")
        self.label_3 = QtWidgets.QLabel(self.horizontalLayoutWidget_2)
        self.label_3.setObjectName("label_3")
        self.horizontalLayout_2.addWidget(self.label_3)
        self.lineEdit = QtWidgets.QLineEdit(self.horizontalLayoutWidget_2)
        self.lineEdit.setMaximumSize(QtCore.QSize(243, 16777215))
        self.lineEdit.setObjectName("lineEdit")
        self.horizontalLayout_2.addWidget(self.lineEdit)
        self.horizontalLayoutWidget_3 = QtWidgets.QWidget(self.centralwidget)
        self.horizontalLayoutWidget_3.setObjectName("horizontalLayoutWidget_3")
        self.horizontalLayout_3 = QtWidgets.QHBoxLayout(self.horizontalLayoutWidget_3)
        self.horizontalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_3.setObjectName("horizontalLayout_3")
        self.label_4 = QtWidgets.QLabel(self.horizontalLayoutWidget_3)
        self.label_4.setObjectName("label_4")
        self.horizontalLayout_3.addWidget(self.label_4)
        self.lineEdit_2 = QtWidgets.QLineEdit(self.horizontalLayoutWidget_3)
        self.lineEdit_2.setMaximumSize(QtCore.QSize(243, 16777215))
        self.lineEdit_2.setObjectName("lineEdit_2")
        self.horizontalLayout_3.addWidget(self.lineEdit_2)
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setObjectName("pushButton")
        self.gridLayoutWidget = QtWidgets.QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")
        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)
    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Angular Part of Wave Function / Spherical Harmonic Function Y"))
        self.label_3.setText(_translate("MainWindow", "(l)："))
        self.label_4.setText(_translate("MainWindow", "(m)："))
        self.pushButton.setText(_translate("MainWindow", "Calculate"))

class RunThread(QThread):
    msg = pyqtSignal(str)
    def __init__(self, m, l, ):
        super(RunThread, self).__init__()
        self.l = l
        self.m = m
    def run(self):
        self.sph_harm()
    def sph_harm(self):
        mlab.clf(figure=None)
        phi, theta = np.mgrid[0:2 * np.pi:GRID_3D*1j, 0:np.pi:GRID_3D*1j]
        s=calc_Y(theta,phi,self.l, self.m)
        x, y, z = sph2cart(abs(s), theta, phi)
        if self.l == 0:
            arr = np.ones((GRID_3D, GRID_3D), dtype=float)
            s = arr * s
        mlab.mesh(x, y, z, scalars=s / abs(s))
        mlab.show()

class Visualization(HasTraits):
    scene = Instance(MlabSceneModel, ())
    @on_trait_change('scene.activated')
    def update_plot(self):
        pass
    view = View(Item('scene', editor=SceneEditor(scene_class=MayaviScene),
                     height=200, width=300, show_label=False),
                resizable=True)

class MayaviQWidget(QtGui.QWidget):
    def __init__(self, parent=None):
        QtGui.QWidget.__init__(self, parent)
        layout = QtGui.QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)
        self.visualization = Visualization()
        self.visualization.scene.scene.anti_aliasing_frames = 8
        self.ui = self.visualization.edit_traits(parent=self, kind='subpanel').control
        layout.addWidget(self.ui)
        self.ui.setParent(self)
        self.setMinimumSize(700, 400)

class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)
        self.resize(1400, 600)
        self.update_layout()
        self.lineEdit.setPlaceholderText("Non‑negative integer")
        self.lineEdit_2.setPlaceholderText("Integer")
        self.mayavi_widget = MayaviQWidget()
        self.gridLayout.addWidget(self.mayavi_widget)
        self.pushButton.clicked.connect(self.start_counting)

    def resizeEvent(self, event: QResizeEvent):
        super().resizeEvent(event)
        self.update_layout()

    def update_layout(self):
        width = self.width()
        height = self.height()
        margin = 10
        panel_width = 221
        panel_x = width - panel_width - margin - 10

        canvas_left = margin
        canvas_top = margin
        canvas_width = panel_x - margin - 20
        canvas_height = height - margin * 2
        if canvas_width < 400:
            canvas_width = 400
        if canvas_height < 300:
            canvas_height = 300

        self.gridLayoutWidget.setGeometry(QtCore.QRect(canvas_left, canvas_top, canvas_width, canvas_height))
        self.gridLayoutWidget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setRowStretch(0, 1)

        line_x = panel_x - 30
        self.line.setGeometry(QtCore.QRect(line_x, canvas_top, 31, canvas_height))

        control_top = 110
        self.horizontalLayoutWidget_2.setGeometry(QtCore.QRect(panel_x, control_top, panel_width, 31))
        self.horizontalLayoutWidget_3.setGeometry(QtCore.QRect(panel_x, control_top + 90, panel_width, 31))
        self.pushButton.setGeometry(QtCore.QRect(panel_x, control_top + 230, panel_width, 41))

    def start_counting(self):
        self.validationNLM()
    def validationNLM(self):
        l = 0
        m = 0
        s = True
        try:
            l = int(self.lineEdit.text())
        except:
            self.msg('Prompt: (l) must be an integer')
            s = False
        if s == True:
            if (l < 0):
                self.msg('Prompt: (l) must be greater than or equal to 0')
                s = False
        if s == True:
            try:
                m = int(self.lineEdit_2.text())
            except:
                self.msg('Prompt: (m) must be an integer')
                s = False
        if s == True:
            if (m > l) or (m < -l):
                self.msg('Prompt: m should be in the range [-l, l]')
                s = False
        if s == True:
            print("l =", l)
            print("m =", m)
            run = RunThread(m, l)
            run.run()
    def msg(self, msg):
        QMessageBox.about(self, "Error", msg)

def start():
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    ex = MainWindow()
    ex.show()
    app.exec_()
    mlab.close(all=True)

if __name__ == "__main__":
    start()
