import sys

from PyQt5.QtCore import QUrl
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QToolBar, QAction,
    QLineEdit, QStatusBar
)

class Window(QMainWindow):
    def __init__(self):
        super().__init__()

        # Browser
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.google.com"))
        self.browser.urlChanged.connect(self.update_AddressBar)
        self.setCentralWidget(self.browser)

        # Status bar
        self.status_bar = QStatusBar()
        self.setStatusBar(self.status_bar)

        # Navigation toolbar
        self.navigation_bar = QToolBar("Navigation Toolbar")
        self.addToolBar(self.navigation_bar)

        # Back
        back_button = QAction("Back", self)
        back_button.triggered.connect(self.browser.back)
        self.navigation_bar.addAction(back_button)

        # Refresh
        refresh_button = QAction("Refresh", self)
        refresh_button.triggered.connect(self.browser.reload)
        self.navigation_bar.addAction(refresh_button)

        # Forward
        next_button = QAction("Next", self)
        next_button.triggered.connect(self.browser.forward)
        self.navigation_bar.addAction(next_button)

        # Home
        home_button = QAction("Home", self)
        home_button.triggered.connect(self.go_to_home)
        self.navigation_bar.addAction(home_button)

        self.navigation_bar.addSeparator()

        # URL Bar
        self.URLBar = QLineEdit()
        self.URLBar.returnPressed.connect(
            lambda: self.go_to_URL(QUrl(self.URLBar.text()))
        )
        self.navigation_bar.addWidget(self.URLBar)

        # Bookmarks toolbar
        bookmarks_toolbar = QToolBar("Bookmarks")
        self.addToolBar(bookmarks_toolbar)

        bookmarks = {
            "PythonGeeks": "https://pythongeeks.org",
            "Facebook": "https://www.facebook.com",
            "LinkedIn": "https://in.linkedin.com",
            "Instagram": "https://www.instagram.com",
            "Twitter": "https://www.twitter.com"
        }

        for name, url in bookmarks.items():
            action = QAction(name, self)
            action.triggered.connect(
                lambda checked, u=url: self.go_to_URL(QUrl(u))
            )
            bookmarks_toolbar.addAction(action)

        self.show()

    def go_to_home(self):
        self.browser.setUrl(QUrl("https://www.google.com"))

    def go_to_URL(self, url: QUrl):
        if url.scheme() == "":
            url.setScheme("https")
        self.browser.setUrl(url)

    def update_AddressBar(self, url):
        self.URLBar.setText(url.toString())
        self.URLBar.setCursorPosition(0)


# Application
app = QApplication(sys.argv)
app.setApplicationName("PythonGeeks Web Browser")

window = Window()
app.exec_()
