import sys
import os
os.environ['ETS_TOOLKIT'] = 'qt4'
import warnings
warnings.filterwarnings('ignore')

from mayavi import mlab
from traits.api import HasTraits, Instance, on_trait_change
from traitsui.api import View, Item
from mayavi.core.ui.api import MayaviScene, SceneEditor, MlabSceneModel
from PyQt5.QtWidgets import QSizePolicy, QMainWindow, QApplication, QWidget, QVBoxLayout, QGridLayout, QMessageBox
from PyQt5.QtCore import Qt, QRect, QThread, pyqtSignal
from PyQt5.QtGui import QIcon, QPixmap, QResizeEvent
from PyQt5 import QtCore, QtGui, QtWidgets
from pyface.qt import QtGui, QtCore
from math import factorial
import numpy as np
from calculate_psi import *
from datetime import datetime

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        MainWindow.setObjectName("MainWindow")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName("centralwidget")
        MainWindow.setCentralWidget(self.centralwidget)

        # 创建所有控件，不设置固定位置
        self.line = QtWidgets.QFrame(self.centralwidget)
        self.line.setFrameShape(QtWidgets.QFrame.VLine)
        self.line.setFrameShadow(QtWidgets.QFrame.Sunken)
        self.line.setObjectName("line")

        self.horizontalLayoutWidget_2 = QWidget(self.centralwidget)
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

        self.horizontalLayoutWidget_3 = QWidget(self.centralwidget)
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

        self.horizontalLayoutWidget_4 = QWidget(self.centralwidget)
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

        self.horizontalLayoutWidget_5 = QWidget(self.centralwidget)
        self.horizontalLayoutWidget_5.setObjectName("horizontalLayoutWidget_5")
        self.horizontalLayout_5 = QtWidgets.QHBoxLayout(self.horizontalLayoutWidget_5)
        self.horizontalLayout_5.setContentsMargins(0, 0, 0, 0)
        self.horizontalLayout_5.setObjectName("horizontalLayout_5")
        self.label_6 = QtWidgets.QLabel(self.horizontalLayoutWidget_5)
        self.label_6.setMinimumSize(QtCore.QSize(30, 30))
        self.label_6.setMaximumSize(QtCore.QSize(90, 30))
        self.label_6.setObjectName("label_6")
        self.horizontalLayout_5.addWidget(self.label_6)

        # 画布容器
        self.gridLayoutWidget = QWidget(self.centralwidget)
        self.gridLayoutWidget.setObjectName("gridLayoutWidget")
        self.gridLayout = QGridLayout(self.gridLayoutWidget)
        self.gridLayout.setContentsMargins(0, 0, 0, 0)
        self.gridLayout.setObjectName("gridLayout")

        self.retranslateUi(MainWindow)
        QtCore.QMetaObject.connectSlotsByName(MainWindow)

    def retranslateUi(self, MainWindow):
        _translate = QtCore.QCoreApplication.translate
        MainWindow.setWindowTitle(_translate("MainWindow", "Probability Density Cloud, Electron Cloud"))
        self.label_3.setText(_translate("MainWindow", "(n)："))
        self.label_4.setText(_translate("MainWindow", "(l)："))
        self.label_5.setText(_translate("MainWindow", "(m)："))
        self.pushButton.setText(_translate("MainWindow", "Calculate"))


class RunThread(QThread):
    msg = pyqtSignal(str)

    def __init__(self, n, l, m):
        super(RunThread, self).__init__()
        self.n = n
        self.l = l
        self.m = m
        self.pi = np.pi

    def run(self):
        mlab.clf(figure=None)
        Rmax = a0 * (5 * self.n ** R_EXP)
        x, y, z = np.mgrid[-Rmax:Rmax:GRID_3D*1j, -Rmax:Rmax:GRID_3D*1j, -Rmax:Rmax:GRID_3D*1j]
        r, Theta, Phi = cart2sph(x, y, z)
        scalars = calc_psi(r, Theta, Phi, self.n, self.l, self.m)

        if self.n != 1:
            mlab.contour3d(x, y, z, scalars, contours=[0], opacity=0.2, transparent=True, color=(0.5, 0.5, 0.0))
        sca_aver = np.average(abs(scalars))
        sca_aver = 500 * sca_aver ** 2

        #随机位移点，看起来更真实。
        shift = a0 * 3
        x += (np.random.rand(GRID_3D, GRID_3D, GRID_3D) - 0.5) * shift
        y += (np.random.rand(GRID_3D, GRID_3D, GRID_3D) - 0.5) * shift
        z += (np.random.rand(GRID_3D, GRID_3D, GRID_3D) - 0.5) * shift

        time1 = datetime.now()
        print(f"Start time: {time1.strftime('%H:%M:%S')}")

        rand_sca = np.random.rand(GRID_3D, GRID_3D, GRID_3D)
        arr = np.square(scalars) > sca_aver * rand_sca

        time2 = datetime.now()
        print(f"End time: {time2.strftime('%H:%M:%S')}")
        print(f"Running time: {time2 - time1}")

        scalars = scalars[arr]
        x = x[arr]
        y = y[arr]
        z = z[arr]
        scalars = np.sign(scalars)

        mlab.points3d(x, y, z, scalars, mode='point')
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
        self.setMinimumSize(800, 600)


class MainWindow(QMainWindow, Ui_MainWindow):
    def __init__(self, parent=None):
        super(MainWindow, self).__init__(parent)
        self.setupUi(self)

        # 初始窗口大小
        self.resize(1600, 900)

        # 初始化布局
        self.update_layout()

        # 占位文本
        self.lineEdit.setPlaceholderText("Positive integer")
        self.lineEdit_2.setPlaceholderText("Non-negative integer")
        self.lineEdit_3.setPlaceholderText("Integer")

        # 创建 Mayavi 画布并放入 gridLayout
        self.cavas = MayaviQWidget()
        self.gridLayout.addWidget(self.cavas)

        # 按钮事件
        self.pushButton.clicked.connect(self.start_counting)

    def resizeEvent(self, event: QResizeEvent):
        """窗口大小变化时重新布局"""
        super().resizeEvent(event)
        self.update_layout()

    def update_layout(self):
        """根据当前窗口尺寸计算并设置所有控件位置"""
        width = self.width()
        height = self.height()

        margin = 10
        # 右侧面板宽度（与原始一致）
        panel_width = 221
        # 右侧面板起始 X，比原来向右偏移 10（即 +10）
        panel_x = width - panel_width - margin - 10   # 原来计算方式：panel_x = width - panel_width - margin，现加偏右10

        # 画布区域：左侧 margin，右侧留出右侧面板宽度 + 间距
        canvas_left = margin
        canvas_top = margin
        canvas_width = panel_x - margin - 20          # 留出与右侧面板的间距
        canvas_height = height - margin * 2

        # 确保画布最小尺寸
        if canvas_width < 400:
            canvas_width = 400
        if canvas_height < 400:
            canvas_height = 400

        # 1. 画布容器
        self.gridLayoutWidget.setGeometry(QRect(canvas_left, canvas_top, canvas_width, canvas_height))
        # 让其内部布局拉伸
        self.gridLayoutWidget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.gridLayout.setColumnStretch(0, 1)
        self.gridLayout.setRowStretch(0, 1)

        # 2. 竖线（垂直分隔线），放在画布右侧与面板之间
        line_x = panel_x - 30
        self.line.setGeometry(QRect(line_x, canvas_top, 31, canvas_height))

        # 3. 右侧输入控件（位置相对 panel_x，垂直坐标保持原偏移）
        # 保证控件不超出窗口底部
        control_top = 180
        self.horizontalLayoutWidget_2.setGeometry(QRect(panel_x, control_top, panel_width, 31))
        self.horizontalLayoutWidget_3.setGeometry(QRect(panel_x, control_top + 60, panel_width, 31))
        self.horizontalLayoutWidget_4.setGeometry(QRect(panel_x, control_top + 120, panel_width, 31))
        self.horizontalLayoutWidget_5.setGeometry(QRect(panel_x, control_top + 180, panel_width, 32))
        self.pushButton.setGeometry(QRect(panel_x, control_top + 260, panel_width, 41))

    def start_counting(self):
        self.validationNLM()

    def validationNLM(self):
        n = l = m = 0
        ok = True
        try:
            n = int(self.lineEdit.text())
        except:
            self.msg('Prompt: (n) must be an integer')
            ok = False
        if ok:
            try:
                l = int(self.lineEdit_2.text())
            except:
                self.msg('Prompt: (l) must be an integer')
                ok = False
        if ok:
            try:
                m = int(self.lineEdit_3.text())
            except:
                self.msg('Prompt: (m) must be an integer')
                ok = False
        if ok:
            if n <= 0:
                self.msg('Prompt: (n) must be greater than 0')
            elif l < 0 or l >= n:
                self.msg('Prompt: (l) must >= 0 and < n')
            elif m > l or m < -l:
                self.msg('Prompt: (m) must be in range [-l, l]')
            else:
                run = RunThread(n, l, m)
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