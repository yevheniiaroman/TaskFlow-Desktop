from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QFrame, QStackedWidget, QMessageBox, QSizePolicy
)
from PyQt6.QtCore import Qt, pyqtSignal
from PyQt6.QtGui import QPainter, QPen, QColor


class TaskFlowLogoMark(QWidget):
    """Logo geometric modern cu 3 bare de progres."""
    def __init__(self, size: int = 48, dark_bg: bool = True, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.dark_bg = dark_bg

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        bg_color = QColor("#156b7c") if self.dark_bg else QColor("#0b4956")
        painter.setBrush(bg_color)
        painter.setPen(QPen(QColor("#3ea3b8"), 1))
        painter.drawRoundedRect(1, 1, self.width() - 2, self.height() - 2, 12, 12)

        painter.setPen(Qt.PenStyle.NoPen)
        w = self.width()
        h = self.height()
        bar_h = max(3, int(h * 0.11))
        left_x = int(w * 0.24)

        bars = [
            (0.28, 0.52, "#ffffff"),
            (0.45, 0.38, "#7ce0f3"),
            (0.62, 0.52, "#ffffff"),
        ]
        for y_ratio, w_ratio, hex_col in bars:
            painter.setBrush(QColor(hex_col))
            painter.drawRoundedRect(
                left_x, int(h * y_ratio), int(w * w_ratio), bar_h, 2, 2
            )


class AuthWindow(QWidget):
    login_successful = pyqtSignal(dict)

    def __init__(self, supabase_service=None):
        super().__init__()
        self.service = supabase_service
        self.setWindowTitle("TaskFlow — Sign In")
        self.resize(1100, 680)
        self.setStyleSheet("""
            QWidget {
                background-color: #eef5f7;
                font-family: 'Segoe UI', 'Inter', 'Roboto', Arial, sans-serif;
                font-size: 14px;
                color: #102a33;
            }
        """)
        self._setup_ui()

    def _setup_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ================= STÂNGA: PANOU BRANDING MAI MARE =================
        left = QFrame()
        left.setMinimumWidth(520)
        left.setStyleSheet("""
            QFrame {
                background: qlineargradient(
                    x1: 0, y1: 0, x2: 0.4, y2: 1,
                    stop: 0 #06232a,
                    stop: 0.5 #0a3c47,
                    stop: 1 #115868
                );
                border: none;
            }
        """)
        l_lay = QVBoxLayout(left)
        l_lay.setContentsMargins(64, 58, 64, 52)
        l_lay.setSpacing(20)

        brand_row = QHBoxLayout()
        brand_row.setSpacing(14)
        logo = TaskFlowLogoMark(size=48, dark_bg=True)
        brand_lbl = QLabel("TaskFlow")
        brand_lbl.setStyleSheet(
            "font-size: 28px; font-weight: 700; color: #ffffff; "
            "letter-spacing: 0.4px; background: transparent;"
        )
        brand_row.addWidget(logo)
        brand_row.addWidget(brand_lbl)
        brand_row.addStretch()
        l_lay.addLayout(brand_row)

        l_lay.addSpacing(26)

        hero_title = QLabel("Organize work.\nDeliver faster.")
        hero_title.setStyleSheet(
            "font-size: 38px; font-weight: 700; color: #ffffff; "
            "line-height: 1.18; background: transparent;"
        )
        l_lay.addWidget(hero_title)

        hero_sub = QLabel(
            "A clean, focused workspace for your team to track tasks, "
            "plan deadlines on the calendar, and collaborate effortlessly."
        )
        hero_sub.setWordWrap(True)
        hero_sub.setMaximumWidth(480)
        hero_sub.setStyleSheet(
            "font-size: 16px; color: #bde0e8; line-height: 1.5; background: transparent;"
        )
        l_lay.addWidget(hero_sub)

        l_lay.addSpacing(18)

        for feat in [
            "✓   Visual 3-stage Kanban workflow",
            "✓   Interactive deadline calendar",
            "✓   Clear team directory & task ownership",
        ]:
            f_lbl = QLabel(feat)
            f_lbl.setStyleSheet(
                "font-size: 15.5px; color: #e2f4f8; font-weight: 600; background: transparent;"
            )
            l_lay.addWidget(f_lbl)

        l_lay.addStretch()

        foot_lbl = QLabel("TaskFlow Workspace  •  v2.0")
        foot_lbl.setStyleSheet("font-size: 13px; color: #8ab8c4; background: transparent;")
        l_lay.addWidget(foot_lbl)

        # Panoul din stânga ocupă mai mult spațiu (stretch = 11 vs 10)
        root.addWidget(left, 11)

        # ================= DREAPTA: CARD FORMULAR MAI MIC ȘI COMPACT =================
        right = QWidget()
        right.setStyleSheet("background-color: #eef5f7;")
        r_lay = QVBoxLayout(right)
        r_lay.setAlignment(Qt.AlignmentFlag.AlignCenter)
        r_lay.setContentsMargins(36, 30, 36, 30)

        card = QFrame()
        card.setFixedWidth(380)
        card.setSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Maximum)
        card.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border: 1px solid #c6dde3;
                border-radius: 16px;
            }
        """)

        card_lay = QVBoxLayout(card)
        card_lay.setContentsMargins(28, 26, 28, 26)
        card_lay.setSpacing(0)

        self.stack = QStackedWidget()
        self.stack.setStyleSheet("background: transparent; border: none;")
        self.stack.addWidget(self._build_login_form())
        self.stack.addWidget(self._build_register_form())
        card_lay.addWidget(self.stack)

        r_lay.addWidget(card)
        root.addWidget(right, 10)

    def _input_style(self) -> str:
        return """
            QLineEdit {
                background-color: #f6fbfc;
                border: 1px solid #b5d0d8;
                border-radius: 9px;
                padding: 8px 12px;
                font-size: 13.5px;
                color: #102a33;
            }
            QLineEdit:focus {
                border: 1.5px solid #0d5c6d;
                background-color: #ffffff;
            }
        """

    def _primary_btn_style(self) -> str:
        return """
            QPushButton {
                background-color: #0d5c6d;
                color: #ffffff;
                border: none;
                border-radius: 9px;
                padding: 9px 16px;
                font-size: 14px;
                font-weight: 700;
            }
            QPushButton:hover {
                background-color: #137388;
            }
            QPushButton:pressed {
                background-color: #083b46;
            }
        """

    def _switch_btn_style(self) -> str:
        return """
            QPushButton {
                background-color: transparent;
                color: #0d5c6d;
                border: none;
                font-size: 13px;
                font-weight: 700;
                padding: 2px 4px;
            }
            QPushButton:hover {
                text-decoration: underline;
                color: #083b46;
            }
        """

    def _build_login_form(self) -> QWidget:
        w = QWidget()
        w.setStyleSheet("background: transparent; border: none;")
        lay = QVBoxLayout(w)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)

        title = QLabel("Welcome back")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: #06232a;")
        sub = QLabel("Sign in to access your team workspace.")
        sub.setStyleSheet("font-size: 13px; color: #47626b; margin-bottom: 10px;")
        lay.addWidget(title)
        lay.addWidget(sub)

        lbl_email = QLabel("Email Address")
        lbl_email.setStyleSheet("font-size: 13px; font-weight: 600; color: #102a33;")
        self.log_email = QLineEdit()
        self.log_email.setPlaceholderText("name@example.com")
        self.log_email.setFixedHeight(38)
        self.log_email.setStyleSheet(self._input_style())
        lay.addWidget(lbl_email)
        lay.addWidget(self.log_email)

        lay.addSpacing(4)

        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("font-size: 13px; font-weight: 600; color: #102a33;")
        self.log_pass = QLineEdit()
        self.log_pass.setPlaceholderText("Enter your password")
        self.log_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.log_pass.setFixedHeight(38)
        self.log_pass.setStyleSheet(self._input_style())
        self.log_pass.returnPressed.connect(self.handle_login)
        lay.addWidget(lbl_pass)
        lay.addWidget(self.log_pass)

        lay.addSpacing(12)

        btn_signin = QPushButton("Sign in")
        btn_signin.setFixedHeight(40)
        btn_signin.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_signin.setStyleSheet(self._primary_btn_style())
        btn_signin.clicked.connect(self.handle_login)
        lay.addWidget(btn_signin)

        lay.addSpacing(8)

        switch_row = QHBoxLayout()
        switch_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hint = QLabel("Don't have an account?")
        hint.setStyleSheet("font-size: 13px; color: #47626b;")
        go_reg = QPushButton("Create account")
        go_reg.setCursor(Qt.CursorShape.PointingHandCursor)
        go_reg.setStyleSheet(self._switch_btn_style())
        go_reg.clicked.connect(self._go_to_register)
        switch_row.addWidget(hint)
        switch_row.addWidget(go_reg)
        lay.addLayout(switch_row)

        return w

    def _build_register_form(self) -> QWidget:
        w = QWidget()
        w.setStyleSheet("background: transparent; border: none;")
        lay = QVBoxLayout(w)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(6)

        title = QLabel("Create account")
        title.setStyleSheet("font-size: 22px; font-weight: 700; color: #06232a;")
        sub = QLabel("Join the workspace to manage your tasks.")
        sub.setStyleSheet("font-size: 13px; color: #47626b; margin-bottom: 8px;")
        lay.addWidget(title)
        lay.addWidget(sub)

        lbl_name = QLabel("Full Name")
        lbl_name.setStyleSheet("font-size: 13px; font-weight: 600; color: #102a33;")
        self.reg_name = QLineEdit()
        self.reg_name.setPlaceholderText("e.g., Alexandra Gradinaru")
        self.reg_name.setFixedHeight(38)
        self.reg_name.setStyleSheet(self._input_style())
        lay.addWidget(lbl_name)
        lay.addWidget(self.reg_name)

        lay.addSpacing(2)

        lbl_email = QLabel("Email Address")
        lbl_email.setStyleSheet("font-size: 13px; font-weight: 600; color: #102a33;")
        self.reg_email = QLineEdit()
        self.reg_email.setPlaceholderText("name@example.com")
        self.reg_email.setFixedHeight(38)
        self.reg_email.setStyleSheet(self._input_style())
        lay.addWidget(lbl_email)
        lay.addWidget(self.reg_email)

        lay.addSpacing(2)

        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("font-size: 13px; font-weight: 600; color: #102a33;")
        self.reg_pass = QLineEdit()
        self.reg_pass.setPlaceholderText("Minimum 6 characters")
        self.reg_pass.setEchoMode(QLineEdit.EchoMode.Password)
        self.reg_pass.setFixedHeight(38)
        self.reg_pass.setStyleSheet(self._input_style())
        self.reg_pass.returnPressed.connect(self.handle_register)
        lay.addWidget(lbl_pass)
        lay.addWidget(self.reg_pass)

        lay.addSpacing(12)

        btn_create = QPushButton("Create account")
        btn_create.setFixedHeight(40)
        btn_create.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_create.setStyleSheet(self._primary_btn_style())
        btn_create.clicked.connect(self.handle_register)
        lay.addWidget(btn_create)

        lay.addSpacing(8)

        switch_row = QHBoxLayout()
        switch_row.setAlignment(Qt.AlignmentFlag.AlignCenter)
        hint = QLabel("Already have an account?")
        hint.setStyleSheet("font-size: 13px; color: #47626b;")
        go_log = QPushButton("Sign in")
        go_log.setCursor(Qt.CursorShape.PointingHandCursor)
        go_log.setStyleSheet(self._switch_btn_style())
        go_log.clicked.connect(self._go_to_login)
        switch_row.addWidget(hint)
        switch_row.addWidget(go_log)
        lay.addLayout(switch_row)

        return w

    def _go_to_register(self):
        self.stack.setCurrentIndex(1)

    def _go_to_login(self):
        self.stack.setCurrentIndex(0)

    def handle_login(self):
        email = self.log_email.text().strip()
        password = self.log_pass.text().strip()

        if not email or not password:
            QMessageBox.warning(self, "Sign In", "Please enter both email and password.")
            return

        if email.lower() == "yevheniiaroman7@gmail.com" and password == "JeneaRoman6006":
            self.login_successful.emit({
                "email": "yevheniiaroman7@gmail.com",
                "name": "Evghenia Roman",
                "role": "admin"
            })
            return

        try:
            if self.service and hasattr(self.service, "login"):
                user = self.service.login(email, password)
                if user:
                    role = "admin" if email.lower() == "yevheniiaroman7@gmail.com" else "user"
                    name = user.get("name") or email.split("@")[0].replace(".", " ").title()
                    if email.lower() == "yevheniiaroman7@gmail.com":
                        name = "Evghenia Roman"
                    self.login_successful.emit({"email": email, "name": name, "role": role})
                    return
            elif self.service and hasattr(self.service, "client"):
                res = self.service.client.auth.sign_in_with_password({"email": email, "password": password})
                if res and res.user:
                    meta = res.user.user_metadata or {}
                    role = "admin" if email.lower() == "yevheniiaroman7@gmail.com" else "user"
                    name = meta.get("full_name") or meta.get("name") or email.split("@")[0].replace(".", " ").title()
                    if email.lower() == "yevheniiaroman7@gmail.com":
                        name = "Evghenia Roman"
                    self.login_successful.emit({"email": email, "name": name, "role": role})
                    return
        except Exception as e:
            QMessageBox.warning(self, "Sign In Failed", f"Invalid credentials or connection error:\n{e}")
            return

        QMessageBox.warning(self, "Sign In Failed", "Incorrect email or password.")

    def handle_register(self):
        name = self.reg_name.text().strip()
        email = self.reg_email.text().strip()
        password = self.reg_pass.text().strip()

        if not name or not email or not password:
            QMessageBox.warning(self, "Create Account", "Please fill in all fields.")
            return
        if len(password) < 6:
            QMessageBox.warning(self, "Create Account", "Password must be at least 6 characters.")
            return

        try:
            if self.service and hasattr(self.service, "register"):
                self.service.register(email, password, name)
            elif self.service and hasattr(self.service, "client"):
                self.service.client.auth.sign_up({
                    "email": email,
                    "password": password,
                    "options": {"data": {"full_name": name, "role": "user"}}
                })
        except Exception as e:
            QMessageBox.warning(self, "Registration Error", f"Could not create account:\n{e}")
            return

        QMessageBox.information(self, "Account Created", f"Account created for {name}! You can now sign in.")
        self.log_email.setText(email)
        self.log_pass.clear()
        self.stack.setCurrentIndex(0)