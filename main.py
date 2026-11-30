import sys
from PyQt6.QtWidgets import QApplication
from controllers.task_controller import TaskController
from views.auth_window import AuthWindow
from views.main_window import MainWindow


def main():
    app = QApplication(sys.argv)
    controller = TaskController()

    auth_win = AuthWindow(controller.service)
    main_win = MainWindow(controller)

    def on_login(user_info: dict):
        auth_win.close()
        main_win.setWindowTitle(f"TaskFlow — Logged in as {user_info['name']}")
        main_win.show()

    auth_win.login_successful.connect(on_login)
    auth_win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()