from PyQt6.QtWidgets import (
    QWidget, QHBoxLayout, QVBoxLayout, QLabel, QLineEdit,
    QPushButton, QFrame, QMessageBox, QStackedWidget, QCheckBox
)
from PyQt6.QtCore import Qt, pyqtSignal

AUTH_STYLESHEET = """
QWidget {
    font-family: 'Segoe UI', -apple-system, Arial, sans-serif;
    color: #1c2420;
}
#LeftPanel {
    background-color: #e6ede8;
}
#RightPanel {
    background-color: #ffffff;
}
#LogoIcon {
    background-color: #235c42;
    color: #ffffff;
    border-radius: 7px;
    font-size: 14px;
    font-weight: 800;
}
#FocusCard {
    background-color: #f7faf8;
    border-radius: 14px;
    border: 1px solid #d5e0d9;
}
QLineEdit {
    background-color: #ffffff;
    border: 1px solid #d0d7d3;
    border-radius: 8px;
    padding: 10px 12px;
    font-size: 13px;
    color: #1c2420;
}
QLineEdit:focus {
    border: 1.5px solid #235c42;
}
#PasswordBox {
    background-color: #ffffff;
    border: 1px solid #d0d7d3;
    border-radius: 8px;
}
#PasswordBox QLineEdit {
    border: none;
    background: transparent;
}
QPushButton#ShowBtn {
    background: transparent;
    border: none;
    color: #235c42;
    font-size: 12px;
    font-weight: 600;
    padding-right: 12px;
}
QPushButton#ShowBtn:hover {
    color: #163b2a;
}
QPushButton#PrimaryGreenBtn {
    background-color: #235c42;
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 12px;
    font-size: 14px;
    font-weight: 600;
}
QPushButton#PrimaryGreenBtn:hover {
    background-color: #1b4934;
}
QPushButton#LinkBtn {
    background: transparent;
    border: none;
    color: #235c42;
    font-weight: 700;
    font-size: 13px;
}
QPushButton#LinkBtn:hover {
    text-decoration: underline;
}
QPushButton#SmallLinkBtn {
    background: transparent;
    border: none;
    color: #235c42;
    font-weight: 600;
    font-size: 12px;
}
QPushButton#SmallLinkBtn:hover {
    text-decoration: underline;
}
QPushButton#FooterLinkBtn {
    background: transparent;
    border: none;
    color: #8c9691;
    font-size: 11px;
    padding: 0px 4px;
}
QPushButton#FooterLinkBtn:hover {
    color: #235c42;
}
QCheckBox {
    color: #52615a;
    font-size: 12px;
    spacing: 6px;
}
"""


class AuthWindow(QWidget):
    login_successful = pyqtSignal(dict)

    def __init__(self, supabase_service):
        super().__init__()
        self.service = supabase_service
        self.setWindowTitle("TaskFlow — Welcome")
        self.resize(1100, 680)
        self.setStyleSheet(AUTH_STYLESHEET)
        self._setup_ui()

    def _setup_ui(self):
        root = QHBoxLayout(self)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ================= PANOU STÂNGA =================
        left = QFrame()
        left.setObjectName("LeftPanel")
        l_lay = QVBoxLayout(left)
        l_lay.setContentsMargins(48, 36, 48, 36)

        logo_row = QHBoxLayout()
        logo_row.setSpacing(10)
        logo_box = QLabel("✓")
        logo_box.setObjectName("LogoIcon")
        logo_box.setFixedSize(26, 26)
        logo_box.setAlignment(Qt.AlignmentFlag.AlignCenter)

        logo_txt = QLabel("TaskFlow")
        logo_txt.setStyleSheet("font-size: 18px; font-weight: 700; color: #1c2420;")
        logo_row.addWidget(logo_box)
        logo_row.addWidget(logo_txt)
        logo_row.addStretch()
        l_lay.addLayout(logo_row)

        l_lay.addStretch(1)

        kicker = QLabel("LESS BUSYWORK. MORE PROGRESS.")
        kicker.setStyleSheet("font-size: 10px; font-weight: 700; color: #235c42; letter-spacing: 0.8px;")
        l_lay.addWidget(kicker)

        self.hero_lbl = QLabel("Your tasks,\na little clearer.")
        self.hero_lbl.setStyleSheet("font-size: 34px; font-weight: 800; color: #16211c; margin-top: 6px;")
        l_lay.addWidget(self.hero_lbl)

        sub = QLabel("One place to plan your work, stay in sync,\nand move the important things forward.")
        sub.setStyleSheet("font-size: 14px; color: #52615a; margin-top: 8px; margin-bottom: 24px;")
        l_lay.addWidget(sub)

        # Cardul TODAY'S FOCUS
        card = QFrame()
        card.setObjectName("FocusCard")
        c_lay = QVBoxLayout(card)
        c_lay.setContentsMargins(20, 18, 20, 18)
        c_lay.setSpacing(10)

        c_top = QLabel("TODAY'S FOCUS")
        c_top.setStyleSheet("font-size: 10px; font-weight: 700; color: #6c7a73;")
        c_title = QLabel("Small steps. Real progress.")
        c_title.setStyleSheet("font-size: 16px; font-weight: 700;")
        c_lay.addWidget(c_top)
        c_lay.addWidget(c_title)

        for text, done in [
            ("Plan the week", True),
            ("Move your project forward", False),
            ("Make room for what's next", False),
        ]:
            row = QHBoxLayout()
            row.setSpacing(10)
            chk = QLabel("✓" if done else "")
            chk.setFixedSize(16, 16)
            chk.setAlignment(Qt.AlignmentFlag.AlignCenter)
            if done:
                chk.setStyleSheet("background-color: #235c42; color: white; border-radius: 4px; font-size: 11px; font-weight: bold;")
            else:
                chk.setStyleSheet("background-color: white; border: 1px solid #c5d1ca; border-radius: 4px;")

            lbl = QLabel(text)
            lbl.setStyleSheet("color: #235c42; font-weight: 600;" if done else "color: #4a5751;")
            row.addWidget(chk)
            row.addWidget(lbl)
            row.addStretch()
            if done:
                done_lbl = QLabel("Done")
                done_lbl.setStyleSheet("color: #235c42; font-size: 11px; font-weight: 700;")
                row.addWidget(done_lbl)
            c_lay.addLayout(row)

        l_lay.addWidget(card)
        l_lay.addStretch(2)

        footer_l = QLabel("Clarity for you. Momentum for your team.")
        footer_l.setStyleSheet("font-size: 11px; font-weight: 600; color: #235c42;")
        l_lay.addWidget(footer_l)

        # ================= PANOU DREAPTA =================
        right = QFrame()
        right.setObjectName("RightPanel")
        r_lay = QVBoxLayout(right)
        r_lay.setContentsMargins(64, 32, 64, 32)

        top_switch = QHBoxLayout()
        top_switch.addStretch()
        self.switch_hint = QLabel("New to TaskFlow?")
        self.switch_hint.setStyleSheet("color: #6c7a73; font-size: 13px;")
        self.switch_btn = QPushButton("Sign up")
        self.switch_btn.setObjectName("LinkBtn")
        self.switch_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.switch_btn.clicked.connect(self.toggle_mode)
        top_switch.addWidget(self.switch_hint)
        top_switch.addWidget(self.switch_btn)
        r_lay.addLayout(top_switch)

        r_lay.addStretch()

        # Index 0 = Log in (Welcome back), Index 1 = Sign up (Create your account)
        self.stack = QStackedWidget()
        self.stack.setMaximumWidth(390)
        self.stack.addWidget(self._build_login_form())
        self.stack.addWidget(self._build_signup_form())

        center_box = QHBoxLayout()
        center_box.addStretch()
        center_box.addWidget(self.stack)
        center_box.addStretch()
        r_lay.addLayout(center_box)

        r_lay.addStretch()

        bottom_row = QHBoxLayout()
        copy_lbl = QLabel("© 2026 TaskFlow")
        copy_lbl.setStyleSheet("color: #8c9691; font-size: 11px;")
        bottom_row.addWidget(copy_lbl)
        bottom_row.addStretch()

        btn_privacy = QPushButton("Privacy")
        btn_privacy.setObjectName("FooterLinkBtn")
        btn_privacy.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_privacy.clicked.connect(lambda: QMessageBox.information(self, "Privacy Policy", "TaskFlow stores your workspace data securely on Supabase."))

        dot_lbl = QLabel("·")
        dot_lbl.setStyleSheet("color: #8c9691; font-size: 11px;")

        btn_terms = QPushButton("Terms")
        btn_terms.setObjectName("FooterLinkBtn")
        btn_terms.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_terms.clicked.connect(lambda: QMessageBox.information(self, "Terms of Service", "TaskFlow 2026-2027 Software Engineering Project."))

        bottom_row.addWidget(btn_privacy)
        bottom_row.addWidget(dot_lbl)
        bottom_row.addWidget(btn_terms)
        r_lay.addLayout(bottom_row)

        root.addWidget(left, 4)
        root.addWidget(right, 6)

    def _create_password_field(self, placeholder: str):
        box = QFrame()
        box.setObjectName("PasswordBox")
        lay = QHBoxLayout(box)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(0)

        edit = QLineEdit()
        edit.setEchoMode(QLineEdit.EchoMode.Password)
        edit.setPlaceholderText(placeholder)

        toggle_btn = QPushButton("Show")
        toggle_btn.setObjectName("ShowBtn")
        toggle_btn.setCursor(Qt.CursorShape.PointingHandCursor)

        def toggle_visibility():
            if edit.echoMode() == QLineEdit.EchoMode.Password:
                edit.setEchoMode(QLineEdit.EchoMode.Normal)
                toggle_btn.setText("Hide")
            else:
                edit.setEchoMode(QLineEdit.EchoMode.Password)
                toggle_btn.setText("Show")

        toggle_btn.clicked.connect(toggle_visibility)
        lay.addWidget(edit)
        lay.addWidget(toggle_btn)
        return box, edit

    def _build_login_form(self) -> QWidget:
        w = QWidget()
        lay = QVBoxLayout(w)
        lay.setSpacing(6)

        title = QLabel("Welcome back")
        title.setStyleSheet("font-size: 26px; font-weight: 800;")
        sub = QLabel("Log in to pick up where you left off.")
        sub.setStyleSheet("color: #6c7a73; margin-bottom: 12px;")
        lay.addWidget(title)
        lay.addWidget(sub)

        lbl_email = QLabel("Email address")
        lbl_email.setStyleSheet("font-weight: 600; font-size: 12px;")
        lay.addWidget(lbl_email)
        self.log_email = QLineEdit()
        self.log_email.setPlaceholderText("you@example.com")
        lay.addWidget(self.log_email)

        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("font-weight: 600; font-size: 12px; margin-top: 6px;")
        lay.addWidget(lbl_pass)
        pass_box, self.log_pass = self._create_password_field("Enter your password")
        lay.addWidget(pass_box)

        # Rândul cu Remember me + Forgot password?
        opts_row = QHBoxLayout()
        opts_row.setContentsMargins(0, 6, 0, 8)
        self.remember_chk = QCheckBox("Remember me")
        forgot_btn = QPushButton("Forgot password?")
        forgot_btn.setObjectName("SmallLinkBtn")
        forgot_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        forgot_btn.clicked.connect(self.handle_forgot_password)
        opts_row.addWidget(self.remember_chk)
        opts_row.addStretch()
        opts_row.addWidget(forgot_btn)
        lay.addLayout(opts_row)

        btn = QPushButton("Log in")
        btn.setObjectName("PrimaryGreenBtn")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.clicked.connect(self.handle_login)
        lay.addWidget(btn)

        tagline = QLabel("A simpler way to get things done.")
        tagline.setAlignment(Qt.AlignmentFlag.AlignCenter)
        tagline.setStyleSheet("color: #8c9691; font-size: 11px; margin-top: 10px;")
        lay.addWidget(tagline)
        return w

    def _build_signup_form(self) -> QWidget:
        w = QWidget()
        lay = QVBoxLayout(w)
        lay.setSpacing(6)

        title = QLabel("Create your account")
        title.setStyleSheet("font-size: 26px; font-weight: 800;")
        sub = QLabel("Start organizing your day with TaskFlow.")
        sub.setStyleSheet("color: #6c7a73; margin-bottom: 12px;")
        lay.addWidget(title)
        lay.addWidget(sub)

        lbl_name = QLabel("Full name")
        lbl_name.setStyleSheet("font-weight: 600; font-size: 12px;")
        lay.addWidget(lbl_name)
        self.reg_name = QLineEdit()
        self.reg_name.setPlaceholderText("Your full name")
        lay.addWidget(self.reg_name)

        lbl_email = QLabel("Email address")
        lbl_email.setStyleSheet("font-weight: 600; font-size: 12px; margin-top: 6px;")
        lay.addWidget(lbl_email)
        self.reg_email = QLineEdit()
        self.reg_email.setPlaceholderText("you@example.com")
        lay.addWidget(self.reg_email)

        lbl_pass = QLabel("Password")
        lbl_pass.setStyleSheet("font-weight: 600; font-size: 12px; margin-top: 6px;")
        lay.addWidget(lbl_pass)
        pass_box, self.reg_pass = self._create_password_field("Create a password")
        lay.addWidget(pass_box)

        hint = QLabel("Use at least 8 characters.")
        hint.setStyleSheet("color: #6c7a73; font-size: 11px;")
        lay.addWidget(hint)

        terms_lbl = QLabel("By creating an account, you agree to our <b style='color:#235c42;'>Terms of service</b> and <b style='color:#235c42;'>Privacy policy</b>.")
        terms_lbl.setWordWrap(True)
        terms_lbl.setStyleSheet("color: #6c7a73; font-size: 11px; margin-top: 8px; margin-bottom: 8px;")
        lay.addWidget(terms_lbl)

        btn = QPushButton("Create account")
        btn.setObjectName("PrimaryGreenBtn")
        btn.setCursor(Qt.CursorShape.PointingHandCursor)
        btn.clicked.connect(self.handle_signup)
        lay.addWidget(btn)
        return w

    def toggle_mode(self):
        if self.stack.currentIndex() == 0:
            self.stack.setCurrentIndex(1)
            self.hero_lbl.setText("A little structure.\nA lot more focus.")
            self.switch_hint.setText("Already have an account?")
            self.switch_btn.setText("Log in")
        else:
            self.stack.setCurrentIndex(0)
            self.hero_lbl.setText("Your tasks,\na little clearer.")
            self.switch_hint.setText("New to TaskFlow?")
            self.switch_btn.setText("Sign up")

    def handle_forgot_password(self):
        email = self.log_email.text().strip()
        if not email:
            QMessageBox.information(self, "Reset Password", "Type your email address first, then click 'Forgot password?'.")
            return
        try:
            self.service.client.auth.reset_password_for_email(email)
            QMessageBox.information(self, "Email Sent", f"Password reset instructions sent to {email}.")
        except Exception as e:
            QMessageBox.warning(self, "Error", str(e))

    def handle_signup(self):
        name = self.reg_name.text().strip()
        email = self.reg_email.text().strip()
        password = self.reg_pass.text().strip()
        if not name or not email or len(password) < 8:
            QMessageBox.warning(self, "Validation Error", "Please fill all fields (password min. 8 characters).")
            return
        try:
            self.service.client.auth.sign_up({
                "email": email,
                "password": password,
                "options": {"data": {"full_name": name}}
            })
            QMessageBox.information(self, "Success", "Account created! You can now log in.")
            self.toggle_mode()
        except Exception as e:
            QMessageBox.warning(self, "Sign Up Failed", str(e))

    def handle_login(self):
        email = self.log_email.text().strip()
        password = self.log_pass.text().strip()
        if not email or not password:
            QMessageBox.warning(self, "Error", "Please enter email and password.")
            return
        try:
            res = self.service.client.auth.sign_in_with_password({"email": email, "password": password})
            user_meta = res.user.user_metadata or {}
            self.login_successful.emit({
                "email": res.user.email,
                "name": user_meta.get("full_name", res.user.email.split("@")[0])
            })
        except Exception as e:
            QMessageBox.warning(self, "Login Failed", str(e))