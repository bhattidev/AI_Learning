import sys
from PyQt5 import uic, QtWidgets
from PyQt5.QtGui import QPixmap

class MyWindow(QtWidgets.QMainWindow):
    def __init__(self):
        super(MyWindow, self).__init__()
        uic.loadUi('multi.ui', self)
        self.show()

        self.about_lbl.mousePressEvent = self.show_about_page
        self.home_lbl.mousePressEvent = self.show_home_page
        self.services_lbl.mousePressEvent = self.show_services_page
        self.contact_lbl.mousePressEvent = self.show_contact_page
        self.sign_lbl.mousePressEvent = self.show_sign_page




    def show_home_page(self,event):
        new_pixmap = QPixmap("C:/Users/TECHNORON/Desktop/PyQT/Window_Page/images/1.png")
        self.background.setPixmap(new_pixmap)

    def show_about_page(self,event):
        new_pixmap = QPixmap("C:/Users/TECHNORON/Desktop/PyQT/Window_Page/images/2.png")
        self.background.setPixmap(new_pixmap)

    def show_services_page(self,event):
        new_pixmap = QPixmap("C:/Users/TECHNORON/Desktop/PyQT/Window_Page/images/7.png")
        self.background.setPixmap(new_pixmap)

    def show_contact_page(self,event):
        new_pixmap = QPixmap("C:/Users/TECHNORON/Desktop/PyQT/Window_Page/images/9.png")
        self.background.setPixmap(new_pixmap)

    def show_sign_page(self,event):
        new_pixmap = QPixmap("C:/Users/TECHNORON/Desktop/PyQT/Window_Page/images/sign_in_page.png")
        self.background.setPixmap(new_pixmap)

if __name__ == '__main__':
    app = QtWidgets.QApplication(sys.argv)
    window = MyWindow()
    sys.exit(app.exec_())