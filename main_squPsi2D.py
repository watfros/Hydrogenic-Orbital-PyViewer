import sys
import os  # Library for interacting with the operating system
os.environ['ETS_TOOLKIT'] = 'qt4'
#添加代码,不显示warnings
import warnings
warnings.filterwarnings('ignore')
#代码结束
from wsgiref.validate import validator
import matplotlib.pyplot as plts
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
        icon.addPixmap(QtGui.QPixmap(":/新前缀/ico.png"), QtGui.QIcon.Normal, QtGui.QIcon.Off)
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
        self.horizontalLayoutWidget_4 = QtWidgets.QWidget(self.centralwidget)
        self.horizontalLayoutWidget_4.setObjectName("horizontalLayoutWidget_4")
        self.horizontalLayout_4 = QtWidgets.QHBoxLayout(self.horizontalLayoutWidget_4)
        self.horizontalLayout_4.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_4.setObjectName("horizontalLayout_4")
        self.label_5 = QtWidgets.QLabel(self.horizontalLayoutWidget_4)
        self.label_5.setObjectName("label_5")
        self.horizontalLayout_4.addWidget(self.label_5)
        self.lineEdit_3 = QtWidgets.QLineEdit(self.horizontalLayoutWidget_4)
        self.lineEdit_3.setMaximumSize(QtCore.QSize(243, 16777215))
        self.lineEdit_3.setObjectName("lineEdit_3")
        self.horizontalLayout_4.addWidget(self.lineEdit_3)
        self.pushButton = QtWidgets.QPushButton(self.centralwidget)
        self.pushButton.setObjectName("pushButton")
        self.horizontalLayoutWidget_5 = QtWidgets.QWidget(self.centralwidget)
        self.horizontalLayoutWidget_5.setObjectName("horizontalLayoutWidget_5")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout(self.horizontalLayoutWidget_5)
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.label_6 = QtWidgets.QLabel(self.horizontalLayoutWidget_5)
        self.label_6.setMinimumSize(QtCore.QSize(30, 30))
        self.label_6.setMaximumSize(QtCore.QSize(90, 30))
        self.label_6.setObjectName("label_6")
        self.horizontalLayout_5.addWidget(self.label_6)
        self.comboBox_2 = QtWidgets.QComboBox(self.horizontalLayoutWidget_5)
        self.comboBox_2.setObjectName("comboBox_2")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.comboBox_2.addItem("")
        self.horizontalLayout_5.addWidget(self.comboBox_2)
        self.gridLayoutWidget = QtWidgets.QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.gridLayout = QtWidgets.QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")
        self.widget = QtWidgets.QWidget(self.centralwidget)
        self.widget.setObjectName("widget")
        MainWindow.setCentralWidget(self.centralwidget)
        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "2D plot of Y"))
        self.label_3.setText(_translate("MainWindow", "(n)："))
        self.label_4.setText(_translate("MainWindow", "(l)："))
        self.label_5.setText(_translate("MainWindow", "(m)："))
        self.pushButton.setText(_translate("MainWindow", "Calculate"))
        self.label_6.setText(_translate("MainWindow", "Select Plot: "))
        self.comboBox_2.setItemText(0, _translate("MainWindow", "Z=0"))
        self.comboBox_2.setItemText(1, _translate("MainWindow", "X=0"))
        self.comboBox_2.setItemText(2, _translate("MainWindow", "Y=0"))
        self.comboBox_2.setItemText(3, _translate("MainWindow", "All"))


def calc_and_draw(n, l, m, planexyz, plt):
    pi = np.pi
    A = np.sqrt(
        ((2 * l + 1) * factorial(l - abs(m))) / (4 * pi * factorial(l + abs(m))))
    r = np.linspace(0.0, a0 * (5 * n ** R_EXP), GRID_2D)
    plt.fig.clear()

    if planexyz == 0:
        ax1 = plt.fig.add_subplot(1, 1, 1, aspect='equal')
        plotax1 = True
        r_loc = np.linspace(0.0, a0 * (5 * n ** R_EXP), GRID_2D)
        theta = pi / 2
        phi = np.linspace(0, 2 * pi, GRID_2D)
        Theta = theta
        R, Phi = np.meshgrid(r_loc, phi)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        # ==========add epsilon, more rubust==========
        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp, 1e-12)

        if plotax1 == False :
            f=0.0*f
        ax1.contour(x, y, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax1.set_xlabel("X_axis")
        ax1.set_ylabel("Y_axis")
        ax1.set_xticks([])
        ax1.set_yticks([])
        ax1.set_title('profile of Psi_xy Squared', fontsize=14, fontweight='bold')

    if planexyz == 1:
        ax2 = plt.fig.add_subplot(1, 1, 1, aspect='equal')
        plotax2 = True
        phi = pi / 2
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi   #
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        if plotax2 == False :
            f=0.0*f
        ax2.contour(y, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])

        phi = pi * 3 / 2
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi  #
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        if plotax2 == False :
            f=0.0*f
        ax2.contour(y, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax2.set_xlabel("Y_axis")
        ax2.set_ylabel("Z_axis")
        ax2.set_xticks([])
        ax2.set_yticks([])
        ax2.set_title('profile of Psi_yz Squared', fontsize=14, fontweight='bold')

    if planexyz == 2:
        ax3 = plt.fig.add_subplot(1, 1, 1, aspect='equal')
        plotax3 = True
        phi = 0
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi #
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        if plotax3 == False :
            f=0.0*f
        ax3.contour(x, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])

        phi = pi
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi #
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R, Theta, Phi, n, l, m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        if plotax3 == False :
            f=0.0*f
        ax3.contour(x, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax3.set_xlabel("X_axis")
        ax3.set_ylabel("Z_axis")
        ax3.set_xticks([])
        ax3.set_yticks([])
        ax3.set_title('profile of Psi_xz Squared', fontsize=14, fontweight='bold')

    if planexyz == 3:
        ax1 = plt.fig.add_subplot(2, 3, 1, aspect='equal')
        ax2 = plt.fig.add_subplot(2, 3, 2, aspect='equal')
        ax3 = plt.fig.add_subplot(2, 3, 3, aspect='equal')
        r_loc = np.linspace(0.0, a0 * (5 * n ** R_EXP), GRID_2D)
        theta = pi / 2
        phi = np.linspace(0, 2 * pi, GRID_2D)
        Theta = theta
        R, Phi = np.meshgrid(r_loc, phi)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        ax1.contour(x, y, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax1.set_xlabel("X_axis")
        ax1.set_ylabel("Y_axis")
        ax1.set_xticks([])
        ax1.set_yticks([])
        ax1.set_title('profile of Psi_xy Squared', fontsize=14, fontweight='bold')

        phi = pi / 2
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        ax2.contour(y, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])

        phi = pi * 3 / 2
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        ax2.contour(y, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax2.set_xlabel("Y_axis")
        ax2.set_ylabel("Z_axis")
        ax2.set_xticks([])
        ax2.set_yticks([])
        ax2.set_title('profile of Psi_yz Squared', fontsize=14, fontweight='bold')

        phi = -1.0E-9
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R,Theta,Phi,n,l,m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        ax3.contour(x, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])

        phi = pi
        theta = np.linspace(0, pi, GRID_2D)
        Phi = phi
        R, Theta = np.meshgrid(r, theta)
        f = calc_psi_prof(R, Theta, Phi, n, l, m)
        x, y, z = sph2cart(abs(R), Theta, Phi)

        maxpsi = np.max(f)
        minpsi = np.min(f)
        amp = max(abs(maxpsi), abs(minpsi))
        limpsi = max(amp,1e-12)

        ax3.contour(x, z, f, levels=[-0.1 * limpsi, 0.1 * limpsi], colors=['red', 'blue'])
        ax3.set_xlabel("X_axis")
        ax3.set_ylabel("Z_axis")
        ax3.set_xticks([])
        ax3.set_yticks([])
        ax3.set_title('profile of Psi_xz Squared', fontsize=14, fontweight='bold')

        plt.axes.set_xticks([])
        plt.axes.set_yticks([])
        plt.axes.spines['right'].set_visible(False)
        plt.axes.spines['left'].set_visible(False)
        plt.axes.spines['top'].set_visible(False)
        plt.axes.spines['bottom'].set_visible(False)
    plt.draw()



class Mydemo(FigureCanvas):
    def __init__(self, parent=None, width=10, height=3, dpi=600):
        self.fig = Figure(figsize=(width, height), dpi=dpi)
        self.axes = self.fig.add_subplot(1, 1, 1)
        FigureCanvas.__init__(self, self.fig)
        self.setParent(parent)
        FigureCanvas.setSizePolicy(self, QSizePolicy.Expanding, QSizePolicy.Expanding)
        FigureCanvas.updateGeometry(self)
        self.fig.tight_layout()


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)
        self.resize(1600, 900)
        self.update_layout()
        self.lineEdit.setPlaceholderText("Positive integer")
        self.lineEdit_2.setPlaceholderText("Non‑negative integer")
        self.lineEdit_3.setPlaceholderText("Integer")
        self.cavas = Mydemo(width=6, height=4, dpi=100)
        self.cavas.axes.set_yticks([])
        self.cavas.axes.set_xticks([])
        self.widget_toolbar = NavigationToolbar(self.cavas, self.widget)
        self.gridLayout.addWidget(self.widget_toolbar)
        self.gridLayout.addWidget(self.cavas)
        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setRowStretch(0, 1)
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
        if canvas_height < 400:
            canvas_height = 400
        self.gridLayoutWidget.setGeometry(QtCore.QRect(canvas_left, canvas_top, canvas_width, canvas_height))
        self.gridLayoutWidget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        line_x = panel_x - 30
        self.line.setGeometry(QtCore.QRect(line_x, canvas_top, 31, canvas_height))
        control_top = 180
        self.horizontalLayoutWidget_2.setGeometry(QtCore.QRect(panel_x, control_top, panel_width, 31))
        self.horizontalLayoutWidget_3.setGeometry(QtCore.QRect(panel_x, control_top + 60, panel_width, 31))
        self.horizontalLayoutWidget_4.setGeometry(QtCore.QRect(panel_x, control_top + 120, panel_width, 31))
        self.horizontalLayoutWidget_5.setGeometry(QtCore.QRect(panel_x, control_top + 180, panel_width, 32))
        self.pushButton.setGeometry(QtCore.QRect(panel_x, control_top + 260, panel_width, 41))

    def start_counting(self):
        self.validationNLM()

    def validationNLM(self):
        n = 0
        l = 0
        m = 0
        s = True
        try:
            n = int(self.lineEdit.text())
        except:
            self.msg('Prompt: (n) must be an integer')
            s = False
        if s == True:
            if (n <= 0):
                self.msg('Prompt: (n) must be greater than 0')
                s = False
        if s == True:
            try:
                l = int(self.lineEdit_2.text())
            except:
                self.msg('Prompt: (l) must be an integer')
                s = False
        if s == True:
            if (l >= n) or (l < 0):
                self.msg('Prompt: (l) must < n and >= 0')
                s = False
        if s == True:
            try:
                m = int(self.lineEdit_3.text())
            except:
                self.msg('Prompt: (m) must be an integer')
                s = False
        if s == True:
            if (m > l) or (m < -l):
                self.msg('Prompt: m should be in the range [-l, l]')
                s = False
        if s == True:
            try:
                planexyz = int(self.comboBox_2.currentIndex())
            except:
                self.msg('Prompt: (planexyz) must be an integer')
                s = False
        if s == True:
            print("n =", n)
            print("l =", l)
            print("m =", m)
            calc_and_draw(n, l, m, planexyz, self.cavas)

    def msg(self, msg):
        QMessageBox.about(self, "error", msg)


def start():
    app = QApplication.instance()
    if app is None:
        app = QApplication(sys.argv)
    ex = MainWindow()
    ex.show()
    app.exec_()


if __name__ == "__main__":
    start()
