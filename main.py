import sys
from PyQt6.QtWidgets import QApplication
from services.supabase_service import SupabaseService
from views.auth_window import AuthWindow
from views.main_window import MainWindow


def main():
    app = QApplication(sys.argv)

    controller = SupabaseService()
    auth_win = AuthWindow(controller)
    main_win = MainWindow(controller)

    def handle_login_success(user_data: dict):
        main_win.set_user(user_data)
        auth_win.hide()
        main_win.show()

    def handle_logout():
        main_win.hide()
        auth_win.log_pass.clear()
        auth_win.show()

    auth_win.login_successful.connect(handle_login_success)
    main_win.logout_requested.connect(handle_logout)

    auth_win.show()
    sys.exit(app.exec())


if __name__ == "__main__":
    main()