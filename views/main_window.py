import unicodedata
from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, QLabel,
    QPushButton, QFrame, QScrollArea, QMessageBox, QDialog,
    QLineEdit, QTextEdit, QComboBox, QStackedWidget, QCalendarWidget,
    QGridLayout
)
from PyQt6.QtCore import Qt, pyqtSignal, QDate
from PyQt6.QtGui import QPainter, QPen, QColor, QTextCharFormat, QBrush


class TaskFlowLogoMark(QWidget):
    """Logo geometric modern cu 3 bare de progres."""
    def __init__(self, size: int = 32, dark_bg: bool = True, parent=None):
        super().__init__(parent)
        self.setFixedSize(size, size)
        self.dark_bg = dark_bg

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)

        bg_color = QColor("#156b7c") if self.dark_bg else QColor("#0b4956")
        painter.setBrush(bg_color)
        painter.setPen(QPen(QColor("#3ea3b8"), 1))
        painter.drawRoundedRect(1, 1, self.width() - 2, self.height() - 2, 9, 9)

        painter.setPen(Qt.PenStyle.NoPen)
        w = self.width()
        h = self.height()
        bar_h = max(2, int(h * 0.11))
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


MAIN_STYLESHEET = """
QMainWindow, QWidget#WorkspaceBody {
    background-color: #eef5f7;
    font-family: 'Bahnschrift', 'Trebuchet MS', 'Segoe UI', sans-serif;
    font-size: 15px;
    color: #0e2a31;
}
#TopNavHeader {
    background: qlineargradient(
        x1: 0, y1: 0, x2: 1, y2: 0,
        stop: 0 #06232a,
        stop: 0.55 #0a3c47,
        stop: 1 #115868
    );
    border-bottom: 1px solid #04181d;
}
QPushButton#NavTab {
    background-color: rgba(255, 255, 255, 0.08);
    color: #cbe7ee;
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 9px;
    padding: 8px 18px;
    font-size: 14px;
    font-weight: 600;
}
QPushButton#NavTab:hover {
    background-color: rgba(255, 255, 255, 0.18);
    color: #ffffff;
}
QPushButton#NavTab[active="true"] {
    background-color: #ffffff;
    color: #083b46;
    border: none;
    font-weight: 700;
}
QPushButton#PrimaryTealBtn {
    background-color: #0d5c6d;
    color: #ffffff;
    border: none;
    border-radius: 10px;
    padding: 10px 20px;
    font-size: 14px;
    font-weight: 700;
}
QPushButton#PrimaryTealBtn:hover {
    background-color: #137388;
}
QPushButton#LogoutBtn {
    background-color: rgba(255, 255, 255, 0.10);
    color: #e6f5f8;
    border: 1px solid rgba(255, 255, 255, 0.24);
    border-radius: 9px;
    padding: 7px 15px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#LogoutBtn:hover {
    background-color: #dc2626;
    border-color: #ef4444;
    color: #ffffff;
}
#KanbanColumn {
    background-color: #e1eef2;
    border: 1px solid #bfd7de;
    border-radius: 16px;
}
#TaskCard, #TeamMemberCard {
    background-color: #ffffff;
    border: 1px solid #c6dde3;
    border-radius: 14px;
}
#TaskCard:hover, #TeamMemberCard:hover {
    border: 1.5px solid #127084;
    background-color: #fcfeff;
}
QPushButton#CardActionBtn {
    background-color: #edf6f8;
    color: #0b4c5a;
    border: 1px solid #bfd7de;
    border-radius: 7px;
    padding: 5px 10px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#CardActionBtn:hover {
    background-color: #d5ebf0;
}
QPushButton#CardDeleteBtn {
    background-color: #fff1f2;
    color: #be123c;
    border: 1px solid #fecdd3;
    border-radius: 7px;
    padding: 5px 10px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#CardDeleteBtn:hover {
    background-color: #ffe4e6;
}
#CalendarCard {
    background-color: #ffffff;
    border: 1px solid #bfd7de;
    border-radius: 16px;
}
"""

STATUS_STAGES = [
    ("To Do", "#0d5c6d"),
    ("In Progress", "#c2610c"),
    ("Finish", "#0f766e"),
]

PRIORITY_STYLES = {
    "Low": ("#e0f2fe", "#0369a1"),
    "Medium": ("#ffedd5", "#c2410c"),
    "High": ("#ffe4e6", "#be123c"),
}

TEAM_DIRECTORY = [
    {
        "name": "Evghenia Roman",
        "role": "Administrator",
        "specialty": "Project Lead & Desktop Architecture",
        "email": "yevheniiaroman7@gmail.com",
    },
    {
        "name": "Alexandra Gradinaru",
        "role": "Team Member",
        "specialty": "Database & Backend Integration",
        "email": "alexandra.gradinaru@taskflow.team",
    },
    {
        "name": "Ivo Dubšík",
        "role": "Team Member",
        "specialty": "Mobile UI & API Sync",
        "email": "ivo.dubsik@taskflow.team",
    },
]


def normalize_status(raw_status: str) -> str:
    """Normalizează orice status vechi în cele 3 coloane oficiale."""
    if not raw_status:
        return "To Do"
    s = raw_status.strip().lower()
    if s in ("in progress", "progress", "doing", "active"):
        return "In Progress"
    if s in ("finish", "finished", "done", "completed"):
        return "Finish"
    return "To Do"


class TaskDialog(QDialog):
    """Fereastră modală pentru adăugarea / editarea unui task."""
    def __init__(self, user_data: dict, team_names: list, task: dict = None, default_date: str = None, parent=None):
        super().__init__(parent)
        self.user_data = user_data
        self.task = task
        self.is_admin = (user_data.get("role") == "admin")

        self.setWindowTitle("Edit Task" if task else "New Task")
        self.setFixedWidth(450)
        self.setStyleSheet("""
            QDialog { background-color: #ffffff; font-family: 'Bahnschrift', 'Trebuchet MS', 'Segoe UI', sans-serif; font-size: 14px; }
            QLabel { color: #0e2a31; font-weight: 600; }
            QLineEdit, QTextEdit, QComboBox {
                background-color: #f6fbfc; border: 1px solid #b5d0d8;
                border-radius: 9px; padding: 9px 11px; font-size: 14px; color: #0e2a31;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus { border: 1.5px solid #0d5c6d; background: #ffffff; }
        """)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(24, 22, 24, 22)
        lay.setSpacing(10)

        header = QLabel("Edit Task Details" if task else "Create New Task")
        header.setStyleSheet("font-size: 21px; font-weight: 700; color: #0b4c5a; margin-bottom: 4px;")
        lay.addWidget(header)

        lay.addWidget(QLabel("Title"))
        self.title_edit = QLineEdit(task.get("title", "") if task else "")
        self.title_edit.setPlaceholderText("e.g., Prepare sprint presentation")
        lay.addWidget(self.title_edit)

        lay.addWidget(QLabel("Description"))
        self.desc_edit = QTextEdit(task.get("description", "") if task else "")
        self.desc_edit.setPlaceholderText("Task details or notes...")
        self.desc_edit.setFixedHeight(75)
        lay.addWidget(self.desc_edit)

        row1 = QHBoxLayout()
        col_st = QVBoxLayout()
        col_st.addWidget(QLabel("Stage"))
        self.status_combo = QComboBox()
        self.status_combo.addItems(["To Do", "In Progress", "Finish"])
        if task:
            self.status_combo.setCurrentText(normalize_status(task.get("status")))
        col_st.addWidget(self.status_combo)

        col_pr = QVBoxLayout()
        col_pr.addWidget(QLabel("Priority"))
        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["Low", "Medium", "High"])
        if task and task.get("priority") in PRIORITY_STYLES:
            self.priority_combo.setCurrentText(task.get("priority"))
        else:
            self.priority_combo.setCurrentText("Medium")
        col_pr.addWidget(self.priority_combo)

        row1.addLayout(col_st)
        row1.addLayout(col_pr)
        lay.addLayout(row1)

        row2 = QHBoxLayout()
        col_as = QVBoxLayout()
        col_as.addWidget(QLabel("Assigned To"))
        self.assignee_combo = QComboBox()
        self.assignee_combo.setEditable(True)
        choices = list(dict.fromkeys(team_names + [user_data.get("name", "Evghenia Roman")]))
        self.assignee_combo.addItems(choices)

        target_assignee = task.get("assignee") if task else user_data.get("name", "Evghenia Roman")
        self.assignee_combo.setCurrentText(target_assignee)

        if not self.is_admin:
            self.assignee_combo.setEnabled(False)
            self.assignee_combo.setStyleSheet("background-color: #eaf2f5; color: #547078;")
        col_as.addWidget(self.assignee_combo)

        col_dt = QVBoxLayout()
        col_dt.addWidget(QLabel("Due Date (YYYY-MM-DD)"))
        self.date_edit = QLineEdit()
        init_date = (task.get("due_date") if task else None) or default_date or QDate.currentDate().toString("yyyy-MM-dd")
        self.date_edit.setText(init_date)
        col_dt.addWidget(self.date_edit)

        row2.addLayout(col_as)
        row2.addLayout(col_dt)
        lay.addLayout(row2)

        btns = QHBoxLayout()
        btns.setContentsMargins(0, 10, 0, 0)
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet(
            "background: #eaf2f5; color: #0e2a31; border: 1px solid #bfd7de; "
            "border-radius: 9px; padding: 9px 16px; font-weight: 600;"
        )
        cancel_btn.clicked.connect(self.reject)

        save_btn = QPushButton("Save Task")
        save_btn.setStyleSheet(
            "background: #0d5c6d; color: #ffffff; border: none; "
            "border-radius: 9px; padding: 9px 18px; font-weight: 700;"
        )
        save_btn.clicked.connect(self._validate_and_accept)

        btns.addStretch()
        btns.addWidget(cancel_btn)
        btns.addWidget(save_btn)
        lay.addLayout(btns)

    def _validate_and_accept(self):
        if not self.title_edit.text().strip():
            QMessageBox.warning(self, "Validation", "Task title is required.")
            return
        self.accept()

    def get_data(self) -> dict:
        return {
            "title": self.title_edit.text().strip(),
            "description": self.desc_edit.toPlainText().strip(),
            "status": self.status_combo.currentText(),
            "priority": self.priority_combo.currentText(),
            "assignee": self.assignee_combo.currentText().strip() or self.user_data.get("name", "Evghenia Roman"),
            "due_date": self.date_edit.text().strip() or QDate.currentDate().toString("yyyy-MM-dd"),
        }


class MainWindow(QMainWindow):
    logout_requested = pyqtSignal()

    def __init__(self, supabase_service, user_data: dict = None):
        super().__init__()
        self.service = supabase_service
        self.user_data = user_data or {"name": "Evghenia Roman", "email": "", "role": "user"}
        self.is_admin = (self.user_data.get("role") == "admin")
        self.tasks = []

        self.setWindowTitle("TaskFlow — Team Workspace")
        self.resize(1300, 800)
        self.setStyleSheet(MAIN_STYLESHEET)

        self._setup_ui()
        self.load_tasks()

    def set_user(self, user_data: dict):
        """Actualizează utilizatorul și rolul (Admin / User) după autentificare."""
        self.user_data = user_data or {"name": "Evghenia Roman", "email": "", "role": "user"}
        self.is_admin = (self.user_data.get("role") == "admin")
        display_name = self.user_data.get("name") or self._resolve_member_name()
        role_text = "ADMIN" if self.is_admin else "USER"
        role_bg = "#156b7c" if self.is_admin else "rgba(255,255,255,0.14)"
        self.user_pill.setText(f"{display_name}  •  {role_text}")
        self.user_pill.setStyleSheet(
            f"background-color: {role_bg}; color: #ffffff; border: 1px solid rgba(255,255,255,0.28); "
            "border-radius: 14px; padding: 4px 15px; font-size: 13px; font-weight: 700;"
        )
        self.load_tasks()

    def _setup_ui(self):
        central = QWidget()
        central.setObjectName("WorkspaceBody")
        self.setCentralWidget(central)

        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # ================= TOP HEADER =================
        header = QFrame()
        header.setObjectName("TopNavHeader")
        header.setFixedHeight(68)
        h_lay = QHBoxLayout(header)
        h_lay.setContentsMargins(28, 0, 28, 0)
        h_lay.setSpacing(12)

        logo_box = TaskFlowLogoMark(size=32, dark_bg=True)
        brand = QLabel("TaskFlow")
        brand.setStyleSheet("font-size: 22px; font-weight: 700; color: #ffffff; letter-spacing: 0.4px;")

        h_lay.addWidget(logo_box)
        h_lay.addWidget(brand)
        h_lay.addSpacing(20)

        self.btn_tab_board = QPushButton("Kanban Board")
        self.btn_tab_board.setObjectName("NavTab")
        self.btn_tab_board.setProperty("active", "true")
        self.btn_tab_board.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_tab_board.clicked.connect(lambda: self.switch_tab(0))

        self.btn_tab_cal = QPushButton("Calendar")
        self.btn_tab_cal.setObjectName("NavTab")
        self.btn_tab_cal.setProperty("active", "false")
        self.btn_tab_cal.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_tab_cal.clicked.connect(lambda: self.switch_tab(1))

        self.btn_tab_team = QPushButton("Team")
        self.btn_tab_team.setObjectName("NavTab")
        self.btn_tab_team.setProperty("active", "false")
        self.btn_tab_team.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_tab_team.clicked.connect(lambda: self.switch_tab(2))

        h_lay.addWidget(self.btn_tab_board)
        h_lay.addWidget(self.btn_tab_cal)
        h_lay.addWidget(self.btn_tab_team)
        h_lay.addStretch()

        role_text = "ADMIN" if self.is_admin else "USER"
        role_bg = "#156b7c" if self.is_admin else "rgba(255,255,255,0.14)"
        self.user_pill = QLabel(f"{self.user_data.get('name', 'Evghenia Roman')}  •  {role_text}")
        self.user_pill.setFixedHeight(32)
        self.user_pill.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.user_pill.setStyleSheet(
            f"background-color: {role_bg}; color: #ffffff; border: 1px solid rgba(255,255,255,0.28); "
            "border-radius: 14px; padding: 4px 15px; font-size: 13px; font-weight: 700;"
        )
        h_lay.addWidget(self.user_pill)

        logout_btn = QPushButton("Sign out")
        logout_btn.setObjectName("LogoutBtn")
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.clicked.connect(self.logout_requested.emit)
        h_lay.addWidget(logout_btn)

        root.addWidget(header)

        # ================= TOOLBAR =================
        toolbar = QHBoxLayout()
        toolbar.setContentsMargins(28, 18, 28, 12)
        toolbar.setSpacing(12)

        self.view_title = QLabel("Project Board")
        self.view_title.setStyleSheet("font-size: 26px; font-weight: 700; color: #0a2d35;")
        toolbar.addWidget(self.view_title)

        toolbar.addStretch()

        self.search_input = QLineEdit()
        self.search_input.setPlaceholderText("Search tasks...")
        self.search_input.setFixedWidth(220)
        self.search_input.setStyleSheet(
            "background-color: #ffffff; border: 1px solid #b5d0d8; border-radius: 10px; padding: 9px 13px;"
        )
        self.search_input.textChanged.connect(self.refresh_views)
        toolbar.addWidget(self.search_input)

        self.member_filter = QComboBox()
        self.member_filter.addItem("All Members")
        for m in TEAM_DIRECTORY:
            self.member_filter.addItem(m["name"])
        self.member_filter.setStyleSheet(
            "background-color: #ffffff; border: 1px solid #b5d0d8; border-radius: 10px; padding: 9px 13px;"
        )
        self.member_filter.currentTextChanged.connect(self.refresh_views)
        toolbar.addWidget(self.member_filter)

        self.priority_filter = QComboBox()
        self.priority_filter.addItems(["All Priorities", "High", "Medium", "Low"])
        self.priority_filter.setStyleSheet(
            "background-color: #ffffff; border: 1px solid #b5d0d8; border-radius: 10px; padding: 9px 13px;"
        )
        self.priority_filter.currentTextChanged.connect(self.refresh_views)
        toolbar.addWidget(self.priority_filter)

        new_task_btn = QPushButton("+ New Task")
        new_task_btn.setObjectName("PrimaryTealBtn")
        new_task_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        new_task_btn.clicked.connect(lambda: self.open_task_dialog())
        toolbar.addWidget(new_task_btn)

        root.addLayout(toolbar)

        # ================= STACKED PAGES (BOARD, CALENDAR, TEAM) =================
        self.pages = QStackedWidget()
        self.pages.addWidget(self._build_kanban_page())
        self.pages.addWidget(self._build_calendar_page())
        self.pages.addWidget(self._build_team_page())
        root.addWidget(self.pages, 1)

    def _build_kanban_page(self) -> QWidget:
        page = QWidget()
        cols_lay = QHBoxLayout(page)
        cols_lay.setContentsMargins(28, 6, 28, 24)
        cols_lay.setSpacing(20)

        self.column_layouts = {}
        self.column_counts = {}

        for stage_name, accent_hex in STATUS_STAGES:
            col_frame = QFrame()
            col_frame.setObjectName("KanbanColumn")
            v_lay = QVBoxLayout(col_frame)
            v_lay.setContentsMargins(16, 16, 16, 16)
            v_lay.setSpacing(12)

            head = QHBoxLayout()
            dot_title = QLabel(f"●  {stage_name}")
            dot_title.setStyleSheet(f"color: {accent_hex}; font-size: 17px; font-weight: 700;")

            count_badge = QLabel("0")
            count_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
            count_badge.setFixedSize(30, 26)
            count_badge.setStyleSheet(
                f"background-color: #ffffff; color: {accent_hex}; border: 1px solid #b5d0d8; "
                "border-radius: 9px; font-size: 14px; font-weight: 700;"
            )
            self.column_counts[stage_name] = count_badge

            head.addWidget(dot_title)
            head.addStretch()
            head.addWidget(count_badge)
            v_lay.addLayout(head)

            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setFrameShape(QFrame.Shape.NoFrame)
            scroll.setStyleSheet("background: transparent;")

            container = QWidget()
            container.setStyleSheet("background: transparent;")
            cards_lay = QVBoxLayout(container)
            cards_lay.setContentsMargins(0, 2, 0, 2)
            cards_lay.setSpacing(12)
            cards_lay.addStretch()

            scroll.setWidget(container)
            v_lay.addWidget(scroll)

            self.column_layouts[stage_name] = cards_lay
            cols_lay.addWidget(col_frame, 1)

        return page

    def _build_calendar_page(self) -> QWidget:
        page = QWidget()
        lay = QHBoxLayout(page)
        lay.setContentsMargins(28, 6, 28, 24)
        lay.setSpacing(22)

        # ================= STÂNGA: CALENDAR MODERN =================
        cal_card = QFrame()
        cal_card.setObjectName("CalendarCard")
        c_lay = QVBoxLayout(cal_card)
        c_lay.setContentsMargins(24, 22, 24, 22)
        c_lay.setSpacing(14)

        cal_top = QHBoxLayout()
        cal_heading = QLabel("Monthly Overview")
        cal_heading.setStyleSheet("font-size: 19px; font-weight: 700; color: #0a2d35;")

        legend_pill = QLabel("● Highlighted = Scheduled Tasks")
        legend_pill.setStyleSheet(
            "background-color: #e2f3f7; color: #0b4c5a; border-radius: 8px; "
            "padding: 4px 10px; font-size: 12px; font-weight: 600;"
        )

        today_btn = QPushButton("Today")
        today_btn.setObjectName("CardActionBtn")
        today_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        today_btn.clicked.connect(lambda: self.calendar.setSelectedDate(QDate.currentDate()))

        cal_top.addWidget(cal_heading)
        cal_top.addStretch()
        cal_top.addWidget(legend_pill)
        cal_top.addWidget(today_btn)
        c_lay.addLayout(cal_top)

        self.calendar = QCalendarWidget()
        self.calendar.setGridVisible(False)
        self.calendar.setVerticalHeaderFormat(QCalendarWidget.VerticalHeaderFormat.NoVerticalHeader)
        self.calendar.setFirstDayOfWeek(Qt.DayOfWeek.Monday)
        self.calendar.setStyleSheet("""
            QCalendarWidget {
                background-color: #ffffff;
                border: none;
            }
            QCalendarWidget QWidget#qt_calendar_navigationbar {
                background: qlineargradient(
                    x1: 0, y1: 0, x2: 1, y2: 0,
                    stop: 0 #072c35, stop: 1 #115868
                );
                border-radius: 12px;
                padding: 8px 12px;
                margin-bottom: 8px;
            }
            QCalendarWidget QToolButton {
                color: #ffffff;
                font-weight: 700;
                font-size: 16px;
                background: transparent;
                border-radius: 8px;
                padding: 5px 12px;
            }
            QCalendarWidget QToolButton:hover {
                background-color: rgba(255, 255, 255, 0.16);
            }
            QCalendarWidget QToolButton::menu-indicator {
                image: none;
            }
            QCalendarWidget QSpinBox {
                color: #ffffff;
                background-color: rgba(255, 255, 255, 0.14);
                border-radius: 6px;
                padding: 3px 8px;
                font-weight: 700;
                font-size: 15px;
            }
            QCalendarWidget QMenu {
                background-color: #ffffff;
                color: #0e2a31;
                border: 1px solid #bfd7de;
            }
            QCalendarWidget QTableView {
                outline: 0;
                selection-background-color: #0d5c6d;
                selection-color: #ffffff;
                font-size: 15px;
                font-weight: 600;
                color: #0e2a31;
                background-color: #ffffff;
            }
            QCalendarWidget QAbstractItemView:disabled {
                color: #9cb3ba;
            }
        """)
        self.calendar.selectionChanged.connect(self._update_selected_date_tasks)
        c_lay.addWidget(self.calendar, 1)
        lay.addWidget(cal_card, 3)

        # ================= DREAPTA: AGENDA ZILEI SELECTATE =================
        agenda_card = QFrame()
        agenda_card.setObjectName("CalendarCard")
        a_lay = QVBoxLayout(agenda_card)
        a_lay.setContentsMargins(24, 22, 24, 22)
        a_lay.setSpacing(12)

        agenda_head = QHBoxLayout()
        title_box = QVBoxLayout()
        title_box.setSpacing(2)

        self.selected_date_lbl = QLabel("Selected Date")
        self.selected_date_lbl.setStyleSheet("font-size: 20px; font-weight: 700; color: #0a2d35;")

        self.selected_day_sub = QLabel("0 tasks scheduled")
        self.selected_day_sub.setStyleSheet("font-size: 13px; color: #547078; font-weight: 600;")

        title_box.addWidget(self.selected_date_lbl)
        title_box.addWidget(self.selected_day_sub)

        add_on_date_btn = QPushButton("+ Add Task")
        add_on_date_btn.setObjectName("PrimaryTealBtn")
        add_on_date_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        add_on_date_btn.clicked.connect(
            lambda: self.open_task_dialog(default_date=self.calendar.selectedDate().toString("yyyy-MM-dd"))
        )

        agenda_head.addLayout(title_box)
        agenda_head.addStretch()
        agenda_head.addWidget(add_on_date_btn)
        a_lay.addLayout(agenda_head)

        divider = QFrame()
        divider.setFrameShape(QFrame.Shape.HLine)
        divider.setStyleSheet("background-color: #dcebef; max-height: 1px;")
        a_lay.addWidget(divider)

        agenda_scroll = QScrollArea()
        agenda_scroll.setWidgetResizable(True)
        agenda_scroll.setFrameShape(QFrame.Shape.NoFrame)
        agenda_scroll.setStyleSheet("background: transparent;")

        agenda_container = QWidget()
        agenda_container.setStyleSheet("background: transparent;")
        self.agenda_cards_lay = QVBoxLayout(agenda_container)
        self.agenda_cards_lay.setContentsMargins(0, 4, 0, 4)
        self.agenda_cards_lay.setSpacing(10)
        self.agenda_cards_lay.addStretch()

        agenda_scroll.setWidget(agenda_container)
        a_lay.addWidget(agenda_scroll, 1)

        lay.addWidget(agenda_card, 2)
        return page

    def _build_team_page(self) -> QWidget:
        page = QWidget()
        outer = QVBoxLayout(page)
        outer.setContentsMargins(28, 6, 28, 24)

        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setFrameShape(QFrame.Shape.NoFrame)
        scroll.setStyleSheet("background: transparent;")

        container = QWidget()
        container.setStyleSheet("background: transparent;")
        self.team_grid = QGridLayout(container)
        self.team_grid.setContentsMargins(0, 4, 0, 4)
        self.team_grid.setSpacing(20)

        scroll.setWidget(container)
        outer.addWidget(scroll)
        return page

    def _refresh_team_page(self):
        while self.team_grid.count():
            item = self.team_grid.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        members_map = {m["name"].lower(): dict(m) for m in TEAM_DIRECTORY}
        for t in self.tasks:
            assignee = (t.get("assignee") or "").strip()
            if assignee and assignee.lower() not in members_map:
                members_map[assignee.lower()] = {
                    "name": assignee,
                    "role": "Team Member",
                    "specialty": "Project Contributor",
                    "email": f"{assignee.lower().replace(' ', '.')}@taskflow.team",
                }

        for idx, member in enumerate(members_map.values()):
            m_name = member["name"]
            m_tasks = [t for t in self.tasks if (t.get("assignee") or "").strip().lower() == m_name.lower()]
            c_todo = sum(1 for t in m_tasks if normalize_status(t.get("status")) == "To Do")
            c_prog = sum(1 for t in m_tasks if normalize_status(t.get("status")) == "In Progress")
            c_done = sum(1 for t in m_tasks if normalize_status(t.get("status")) == "Finish")

            card = QFrame()
            card.setObjectName("TeamMemberCard")
            c_lay = QVBoxLayout(card)
            c_lay.setContentsMargins(22, 20, 22, 20)
            c_lay.setSpacing(12)

            top = QHBoxLayout()
            initials = "".join([p[0].upper() for p in m_name.split()[:2]]) or "U"
            avatar = QLabel(initials)
            avatar.setFixedSize(46, 46)
            avatar.setAlignment(Qt.AlignmentFlag.AlignCenter)
            is_adm = (member["role"] == "Administrator")
            av_bg = "#0d5c6d" if is_adm else "#2b7a8c"
            avatar.setStyleSheet(
                f"background-color: {av_bg}; color: #ffffff; border-radius: 23px; "
                "font-size: 16px; font-weight: 700;"
            )

            info_col = QVBoxLayout()
            info_col.setSpacing(2)
            name_lbl = QLabel(m_name)
            name_lbl.setStyleSheet("font-size: 18px; font-weight: 700; color: #0a2d35;")
            spec_lbl = QLabel(member["specialty"])
            spec_lbl.setStyleSheet("font-size: 13px; color: #4a636a;")
            info_col.addWidget(name_lbl)
            info_col.addWidget(spec_lbl)

            role_badge = QLabel(member["role"].upper())
            role_badge.setFixedHeight(26)
            role_badge.setAlignment(Qt.AlignmentFlag.AlignCenter)
            if is_adm:
                role_badge.setStyleSheet(
                    "background-color: #d6eef4; color: #084856; border: 1px solid #9ccad6; "
                    "border-radius: 8px; padding: 2px 10px; font-size: 11px; font-weight: 700;"
                )
            else:
                role_badge.setStyleSheet(
                    "background-color: #eef5f7; color: #3d5a63; border: 1px solid #c5dce2; "
                    "border-radius: 8px; padding: 2px 10px; font-size: 11px; font-weight: 700;"
                )

            top.addWidget(avatar)
            top.addSpacing(8)
            top.addLayout(info_col)
            top.addStretch()
            top.addWidget(role_badge)
            c_lay.addLayout(top)

            email_lbl = QLabel(f"✉  {member['email']}")
            email_lbl.setStyleSheet("font-size: 13px; color: #547078;")
            c_lay.addWidget(email_lbl)

            stats_row = QHBoxLayout()
            stats_row.setSpacing(8)
            for lbl_txt, val, bg_c, fg_c in [
                ("To Do", c_todo, "#e6f3f6", "#0d5c6d"),
                ("In Progress", c_prog, "#fff3e6", "#c2610c"),
                ("Finish", c_done, "#e6f6f4", "#0f766e"),
            ]:
                stat_box = QLabel(f"{lbl_txt}: {val}")
                stat_box.setAlignment(Qt.AlignmentFlag.AlignCenter)
                stat_box.setStyleSheet(
                    f"background-color: {bg_c}; color: {fg_c}; border-radius: 8px; "
                    "padding: 6px 10px; font-size: 13px; font-weight: 700;"
                )
                stats_row.addWidget(stat_box)
            c_lay.addLayout(stats_row)

            view_btn = QPushButton(f"View {m_name.split()[0]}'s Tasks →")
            view_btn.setObjectName("CardActionBtn")
            view_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            view_btn.clicked.connect(lambda _, name=m_name: self._filter_board_by_member(name))
            c_lay.addWidget(view_btn)

            self.team_grid.addWidget(card, idx // 2, idx % 2)

    def _filter_board_by_member(self, member_name: str):
        self.member_filter.setCurrentText(member_name)
        self.switch_tab(0)

    def switch_tab(self, index: int):
        self.pages.setCurrentIndex(index)
        tabs = [self.btn_tab_board, self.btn_tab_cal, self.btn_tab_team]
        for i, btn in enumerate(tabs):
            btn.setProperty("active", "true" if i == index else "false")
            btn.style().unpolish(btn)
            btn.style().polish(btn)

        titles = ["Project Board", "Schedule & Calendar", "Team Directory"]
        self.view_title.setText(titles[index])

        if index == 1:
            self._highlight_calendar_dates()
            self._update_selected_date_tasks()
        elif index == 2:
            self._refresh_team_page()

    @staticmethod
    def _clean_text(val: str) -> str:
        """Elimină diacriticele, spațiile duble și face lowercase pentru potrivire sigură."""
        if not val:
            return ""
        nfkd = unicodedata.normalize("NFKD", str(val).strip().lower())
        return "".join(c for c in nfkd if not unicodedata.combining(c))

    def _resolve_member_name(self) -> str:
        """Potrivește utilizatorul logat cu numele complet din TEAM_DIRECTORY."""
        raw_name = self.user_data.get("name", "").strip()
        raw_email = self.user_data.get("email", "").strip().lower()
        clean_name = self._clean_text(raw_name)

        for m in TEAM_DIRECTORY:
            m_clean = self._clean_text(m["name"])
            if raw_email and raw_email == m["email"].lower():
                return m["name"]
            if clean_name and (clean_name == m_clean or clean_name in m_clean.split()):
                return m["name"]
            if raw_email and any(part in raw_email for part in m_clean.split() if len(part) >= 3):
                return m["name"]

        return raw_name or "User"

    def can_modify_task(self, task: dict) -> bool:
        if self.is_admin:
            return True

        resolved_user = self._clean_text(self._resolve_member_name())
        raw_user = self._clean_text(self.user_data.get("name", ""))
        user_email = self._clean_text(self.user_data.get("email", ""))
        task_owner = self._clean_text(task.get("assignee", ""))

        if not task_owner:
            return False

        if task_owner in (resolved_user, raw_user):
            return True

        owner_parts = set(task_owner.split())
        user_parts = set(resolved_user.split()) | set(raw_user.split())
        if owner_parts & user_parts:
            return True

        if user_email and any(part in user_email for part in owner_parts if len(part) >= 3):
            return True

        return False

    def load_tasks(self):
        try:
            if hasattr(self.service, "get_tasks"):
                self.tasks = self.service.get_tasks() or []
            else:
                res = self.service.client.table("tasks").select("*").execute()
                self.tasks = res.data or []
        except Exception:
            self.tasks = []

        if not self.tasks:
            self.tasks = [
                {
                    "id": 1,
                    "title": "Make topological architecture diagram",
                    "description": "Prepare system architecture & UML class diagrams",
                    "status": "To Do",
                    "priority": "Medium",
                    "assignee": "Evghenia Roman",
                    "due_date": "2026-11-24",
                },
                {
                    "id": 2,
                    "title": "Build Mobile UI task list screen",
                    "description": "Connect mobile app to Supabase API",
                    "status": "To Do",
                    "priority": "Medium",
                    "assignee": "Ivo Dubšík",
                    "due_date": "2026-11-26",
                },
                {
                    "id": 3,
                    "title": "Set up Git repositories for each project",
                    "description": "Create GitHub repo for Desktop app",
                    "status": "To Do",
                    "priority": "Medium",
                    "assignee": "Evghenia Roman",
                    "due_date": "2026-11-23",
                },
                {
                    "id": 4,
                    "title": "Set up database (Supabase PostgreSQL)",
                    "description": "Shared database schema for Web, Mobile, Desktop",
                    "status": "In Progress",
                    "priority": "Medium",
                    "assignee": "Alexandra Gradinaru",
                    "due_date": "2026-11-23",
                },
                {
                    "id": 5,
                    "title": "Initialize PyQt6 MVC project structure",
                    "description": "Setup models, views, controllers, services",
                    "status": "Finish",
                    "priority": "Medium",
                    "assignee": "Evghenia Roman",
                    "due_date": "2026-11-22",
                },
            ]

        for t in self.tasks:
            t["status"] = normalize_status(t.get("status"))
            if t.get("priority") not in PRIORITY_STYLES:
                t["priority"] = "Medium"

        self.refresh_views()

    def refresh_views(self):
        query = self.search_input.text().strip().lower()
        prio_filter = self.priority_filter.currentText()
        mem_filter = self.member_filter.currentText()

        for stage_name, lay in self.column_layouts.items():
            while lay.count() > 1:
                item = lay.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()
            self.column_counts[stage_name].setText("0")

        counts = {"To Do": 0, "In Progress": 0, "Finish": 0}

        for task in self.tasks:
            if query:
                haystack = f"{task.get('title', '')} {task.get('description', '')} {task.get('assignee', '')}".lower()
                if query not in haystack:
                    continue
            if mem_filter != "All Members" and (task.get("assignee") or "").strip().lower() != mem_filter.lower():
                continue
            if prio_filter != "All Priorities" and task.get("priority") != prio_filter:
                continue

            stage = normalize_status(task.get("status"))
            counts[stage] += 1
            card = self._create_task_card(task)
            target_lay = self.column_layouts[stage]
            target_lay.insertWidget(target_lay.count() - 1, card)

        for stage_name, cnt in counts.items():
            self.column_counts[stage_name].setText(str(cnt))

        self._highlight_calendar_dates()
        self._update_selected_date_tasks()
        self._refresh_team_page()

    def _create_task_card(self, task: dict) -> QFrame:
        card = QFrame()
        card.setObjectName("TaskCard")
        lay = QVBoxLayout(card)
        lay.setContentsMargins(15, 13, 15, 13)
        lay.setSpacing(8)

        top = QHBoxLayout()
        prio = task.get("priority", "Medium")
        bg_hex, fg_hex = PRIORITY_STYLES.get(prio, ("#e3f1f5", "#0b4956"))
        prio_lbl = QLabel(prio.upper())
        prio_lbl.setStyleSheet(
            f"background-color: {bg_hex}; color: {fg_hex}; border-radius: 6px; "
            "padding: 3px 9px; font-size: 11px; font-weight: 700;"
        )

        due_lbl = QLabel(f"📅 {task.get('due_date', 'No date')}")
        due_lbl.setStyleSheet("color: #547078; font-size: 12px; font-weight: 600;")

        top.addWidget(prio_lbl)
        top.addStretch()
        top.addWidget(due_lbl)
        lay.addLayout(top)

        title_lbl = QLabel(task.get("title", "Untitled"))
        title_lbl.setWordWrap(True)
        title_lbl.setStyleSheet("font-size: 16px; font-weight: 700; color: #0a2d35;")
        lay.addWidget(title_lbl)

        desc = task.get("description", "").strip()
        if desc:
            desc_lbl = QLabel(desc)
            desc_lbl.setWordWrap(True)
            desc_lbl.setStyleSheet("font-size: 13px; color: #4a636a;")
            lay.addWidget(desc_lbl)

        footer = QHBoxLayout()
        owner_lbl = QLabel(f"👤 {task.get('assignee', 'Unassigned')}")
        owner_lbl.setStyleSheet("font-size: 13px; font-weight: 600; color: #0d5c6d;")
        footer.addWidget(owner_lbl)
        footer.addStretch()

        if self.can_modify_task(task):
            stages = ["To Do", "In Progress", "Finish"]
            cur_idx = stages.index(normalize_status(task.get("status")))

            if cur_idx > 0:
                prev_btn = QPushButton("←")
                prev_btn.setObjectName("CardActionBtn")
                prev_btn.setToolTip(f"Move to {stages[cur_idx - 1]}")
                prev_btn.clicked.connect(lambda _, t=task, s=stages[cur_idx - 1]: self.move_task(t, s))
                footer.addWidget(prev_btn)

            if cur_idx < len(stages) - 1:
                next_btn = QPushButton("→")
                next_btn.setObjectName("CardActionBtn")
                next_btn.setToolTip(f"Move to {stages[cur_idx + 1]}")
                next_btn.clicked.connect(lambda _, t=task, s=stages[cur_idx + 1]: self.move_task(t, s))
                footer.addWidget(next_btn)

            edit_btn = QPushButton("Edit")
            edit_btn.setObjectName("CardActionBtn")
            edit_btn.clicked.connect(lambda _, t=task: self.open_task_dialog(t))
            footer.addWidget(edit_btn)

            del_btn = QPushButton("✕")
            del_btn.setObjectName("CardDeleteBtn")
            del_btn.clicked.connect(lambda _, t=task: self.delete_task(t))
            footer.addWidget(del_btn)
        else:
            lock_lbl = QLabel("🔒 View only")
            lock_lbl.setStyleSheet("font-size: 12px; color: #7a949c; font-weight: 600;")
            footer.addWidget(lock_lbl)

        lay.addLayout(footer)
        return card

    def open_task_dialog(self, task: dict = None, default_date: str = None):
        if task and not self.can_modify_task(task):
            QMessageBox.warning(self, "Permission Denied", "You can only edit tasks assigned to you.")
            return

        effective_user = dict(self.user_data)
        if not self.is_admin:
            effective_user["name"] = self._resolve_member_name()

        team_names = [m["name"] for m in TEAM_DIRECTORY]
        dlg = TaskDialog(effective_user, team_names=team_names, task=task, default_date=default_date, parent=self)
        if dlg.exec() == QDialog.DialogCode.Accepted:
            data = dlg.get_data()
            if task:
                task.update(data)
                self._sync_update(task)
            else:
                new_id = max([t.get("id", 0) for t in self.tasks if isinstance(t.get("id"), int)] + [0]) + 1
                new_task = {"id": new_id, **data}
                self.tasks.append(new_task)
                self._sync_create(new_task)
            self.refresh_views()

    def move_task(self, task: dict, new_status: str):
        if not self.can_modify_task(task):
            return
        task["status"] = new_status
        self._sync_update(task)
        self.refresh_views()

    def delete_task(self, task: dict):
        if not self.can_modify_task(task):
            return
        reply = QMessageBox.question(
            self, "Delete Task", f"Delete '{task.get('title')}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No
        )
        if reply == QMessageBox.StandardButton.Yes:
            self.tasks = [t for t in self.tasks if t is not task]
            self._sync_delete(task)
            self.refresh_views()

    def _sync_create(self, task: dict):
        try:
            payload = {k: v for k, v in task.items() if k != "id"}
            res = self.service.client.table("tasks").insert(payload).execute()
            if res.data:
                task["id"] = res.data[0].get("id", task["id"])
        except Exception:
            pass

    def _sync_update(self, task: dict):
        try:
            if task.get("id") is not None:
                payload = {k: v for k, v in task.items() if k != "id"}
                self.service.client.table("tasks").update(payload).eq("id", task["id"]).execute()
        except Exception:
            pass

    def _sync_delete(self, task: dict):
        try:
            if task.get("id") is not None:
                self.service.client.table("tasks").delete().eq("id", task["id"]).execute()
        except Exception:
            pass

    def _highlight_calendar_dates(self):
        self.calendar.setDateTextFormat(QDate(), QTextCharFormat())

        weekend_fmt = QTextCharFormat()
        weekend_fmt.setForeground(QBrush(QColor("#3c6e7a")))
        self.calendar.setWeekdayTextFormat(Qt.DayOfWeek.Saturday, weekend_fmt)
        self.calendar.setWeekdayTextFormat(Qt.DayOfWeek.Sunday, weekend_fmt)

        task_day_fmt = QTextCharFormat()
        task_day_fmt.setBackground(QBrush(QColor("#d2eef4")))
        task_day_fmt.setForeground(QBrush(QColor("#083e4a")))
        task_day_fmt.setFontWeight(700)

        for t in self.tasks:
            d = QDate.fromString(t.get("due_date", ""), "yyyy-MM-dd")
            if d.isValid():
                self.calendar.setDateTextFormat(d, task_day_fmt)

    def _update_selected_date_tasks(self):
        qdate = self.calendar.selectedDate()
        sel_str = qdate.toString("yyyy-MM-dd")
        pretty_date = qdate.toString("dddd, dd MMM yyyy")
        self.selected_date_lbl.setText(pretty_date)

        while self.agenda_cards_lay.count() > 1:
            item = self.agenda_cards_lay.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        matching = [t for t in self.tasks if t.get("due_date") == sel_str]
        count = len(matching)
        self.selected_day_sub.setText(
            f"{count} task{'s' if count != 1 else ''} scheduled for {sel_str}"
        )

        if not matching:
            empty_box = QFrame()
            empty_box.setStyleSheet(
                "background-color: #f4fafb; border: 1px dashed #b5d0d8; border-radius: 12px;"
            )
            e_lay = QVBoxLayout(empty_box)
            e_lay.setContentsMargins(20, 30, 20, 30)
            e_lbl = QLabel("No deadlines on this day.\nClick '+ Add Task' to schedule one.")
            e_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
            e_lbl.setStyleSheet("color: #648088; font-size: 14px; font-weight: 600;")
            e_lay.addWidget(e_lbl)
            self.agenda_cards_lay.insertWidget(0, empty_box)
            return

        stage_colors = {
            "To Do": ("#e2f3f7", "#0d5c6d"),
            "In Progress": ("#fff1e0", "#c2610c"),
            "Finish": ("#e0f5f2", "#0f766e"),
        }

        for t in matching:
            card = QFrame()
            card.setStyleSheet(
                "QFrame { background-color: #f7fbfc; border: 1px solid #c6dde3; border-radius: 12px; }"
                "QFrame:hover { border: 1.5px solid #127084; background-color: #ffffff; }"
            )
            c_lay = QVBoxLayout(card)
            c_lay.setContentsMargins(14, 12, 14, 12)
            c_lay.setSpacing(6)

            top_row = QHBoxLayout()
            st = normalize_status(t.get("status"))
            st_bg, st_fg = stage_colors.get(st, ("#e2f3f7", "#0d5c6d"))
            st_badge = QLabel(st.upper())
            st_badge.setStyleSheet(
                f"background-color: {st_bg}; color: {st_fg}; border: none; "
                "border-radius: 6px; padding: 2px 8px; font-size: 11px; font-weight: 700;"
            )

            prio = t.get("priority", "Medium")
            pr_bg, pr_fg = PRIORITY_STYLES.get(prio, ("#e3f1f5", "#0b4956"))
            pr_badge = QLabel(prio.upper())
            pr_badge.setStyleSheet(
                f"background-color: {pr_bg}; color: {pr_fg}; border: none; "
                "border-radius: 6px; padding: 2px 8px; font-size: 11px; font-weight: 700;"
            )

            top_row.addWidget(st_badge)
            top_row.addWidget(pr_badge)
            top_row.addStretch()

            if self.can_modify_task(t):
                edit_btn = QPushButton("Edit")
                edit_btn.setObjectName("CardActionBtn")
                edit_btn.setCursor(Qt.CursorShape.PointingHandCursor)
                edit_btn.clicked.connect(lambda _, task=t: self.open_task_dialog(task))
                top_row.addWidget(edit_btn)

            c_lay.addLayout(top_row)

            t_lbl = QLabel(t.get("title", "Untitled"))
            t_lbl.setWordWrap(True)
            t_lbl.setStyleSheet("font-size: 15px; font-weight: 700; color: #0a2d35; border: none;")
            c_lay.addWidget(t_lbl)

            owner_lbl = QLabel(f"👤 {t.get('assignee', 'Unassigned')}")
            owner_lbl.setStyleSheet("font-size: 12px; font-weight: 600; color: #0d5c6d; border: none;")
            c_lay.addWidget(owner_lbl)

            self.agenda_cards_lay.insertWidget(self.agenda_cards_lay.count() - 1, card)