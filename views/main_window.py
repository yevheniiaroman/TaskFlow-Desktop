from PyQt6.QtWidgets import (
    QMainWindow, QWidget, QHBoxLayout, QVBoxLayout, QTableWidget,
    QTableWidgetItem, QPushButton, QLineEdit, QComboBox, QLabel,
    QHeaderView, QMessageBox, QFrame, QStackedWidget, QTextEdit,
    QScrollArea, QDialog, QFormLayout
)
from PyQt6.QtCore import Qt
from controllers.task_controller import TaskController
from models.task import Task

KANBAN_STYLESHEET = """
QMainWindow {
    background-color: #ffffff;
}
QWidget {
    font-family: 'Segoe UI', -apple-system, Arial, sans-serif;
    font-size: 13px;
    color: #1c2420;
}
/* Top Header Bar (TaskFlow Green Theme) */
#TopHeader {
    background-color: #e6ede8;
    border-bottom: 1px solid #d5e0d9;
}
#LogoIcon {
    background-color: #235c42;
    color: #ffffff;
    border-radius: 7px;
    font-size: 14px;
    font-weight: 800;
}
#ProjectTitle {
    font-size: 20px;
    font-weight: 800;
    color: #16211c;
}
QPushButton#TabBtn {
    background-color: transparent;
    border: none;
    border-bottom: 3px solid transparent;
    padding: 10px 16px;
    font-size: 13px;
    font-weight: 600;
    color: #52615a;
    border-radius: 0px;
}
QPushButton#TabBtn:hover {
    color: #16211c;
    background-color: #dbe5de;
}
QPushButton#TabBtn[active="true"] {
    color: #235c42;
    font-weight: 700;
    border-bottom: 3px solid #235c42;
    background-color: #ffffff;
    border-top-left-radius: 8px;
    border-top-right-radius: 8px;
}
/* Search Bar */
#FilterBar {
    background-color: #ffffff;
    border-bottom: 1px solid #d5e0d9;
}
QLineEdit#SearchBox {
    background-color: #f7faf8;
    border: 1px solid #d0d7d3;
    border-radius: 8px;
    padding: 8px 12px;
    font-size: 13px;
    color: #1c2420;
}
QLineEdit#SearchBox:focus {
    background-color: #ffffff;
    border: 1.5px solid #235c42;
}
/* Kanban Column */
#KanbanColumn {
    background-color: #f7faf8;
    border: 1px solid #d5e0d9;
    border-radius: 12px;
}
#ColumnTitle {
    font-size: 15px;
    font-weight: 700;
    color: #16211c;
}
#ColumnSubtitle {
    font-size: 10px;
    color: #6c7a73;
    margin-bottom: 2px;
}
#CountBadge {
    background-color: #e6ede8;
    color: #235c42;
    font-size: 11px;
    font-weight: 700;
    padding: 2px 8px;
    border-radius: 10px;
}
/* Task Card */
#TaskCard {
    background-color: #ffffff;
    border: 1px solid #d5e0d9;
    border-radius: 10px;
}
#TaskCard:hover {
    border: 1.5px solid #235c42;
}
#CardId {
    color: #6c7a73;
    font-size: 10px;
    font-weight: 600;
}
#CardTitle {
    color: #16211c;
    font-size: 14px;
    font-weight: 600;
    padding-top: 2px;
    padding-bottom: 4px;
}
#P1Badge {
    background-color: #fff1e5;
    color: #bc4c00;
    border: 1px solid #ffb77c;
    border-radius: 8px;
    padding: 1px 7px;
    font-size: 10px;
    font-weight: 700;
}
#P2Badge {
    background-color: #e6ede8;
    color: #235c42;
    border: 1px solid #b7cbbd;
    border-radius: 8px;
    padding: 1px 7px;
    font-size: 10px;
    font-weight: 700;
}
#P3Badge {
    background-color: #f7faf8;
    color: #52615a;
    border: 1px solid #d0d7d3;
    border-radius: 8px;
    padding: 1px 7px;
    font-size: 10px;
    font-weight: 600;
}
#SharedBadge {
    background-color: #f7faf8;
    color: #52615a;
    border: 1px solid #d5e0d9;
    border-radius: 8px;
    padding: 1px 8px;
    font-size: 10px;
    font-weight: 500;
}
/* Buttons */
QPushButton {
    background-color: #ffffff;
    border: 1px solid #d0d7d3;
    border-radius: 8px;
    padding: 6px 12px;
    font-size: 12px;
    font-weight: 600;
    color: #1c2420;
}
QPushButton:hover {
    background-color: #f7faf8;
    border-color: #235c42;
}
QPushButton#GreenBtn {
    background-color: #235c42;
    color: #ffffff;
    border: none;
    border-radius: 8px;
    padding: 7px 14px;
    font-size: 13px;
    font-weight: 600;
}
QPushButton#GreenBtn:hover {
    background-color: #1b4934;
}
QPushButton#CardActionBtn {
    background-color: #f7faf8;
    border: 1px solid #d5e0d9;
    border-radius: 5px;
    padding: 1px 6px;
    font-size: 10px;
    color: #235c42;
}
QPushButton#CardActionBtn:hover {
    background-color: #e6ede8;
}
QPushButton#DangerBtn {
    background-color: #cf222e;
    color: #ffffff;
    border: none;
    border-radius: 8px;
}
QPushButton#DangerBtn:hover {
    background-color: #a40e26;
}
/* Table in Team View */
QTableWidget {
    background-color: #ffffff;
    border: 1px solid #d5e0d9;
    border-radius: 10px;
    gridline-color: #e6ede8;
    font-size: 13px;
}
QHeaderView::section {
    background-color: #e6ede8;
    color: #16211c;
    font-size: 13px;
    font-weight: 700;
    padding: 9px;
    border: none;
    border-bottom: 1px solid #d5e0d9;
}
"""

STATUS_COLUMNS = [
    ("Backlog", "#6c7a73", "This item hasn't been started"),
    ("Ready", "#2e7d5b", "This is ready to be picked up"),
    ("In Progress", "#bf8700", "This is actively being worked on"),
    ("In Review", "#5e6ad2", "This item is in review"),
    ("Done", "#235c42", "This has been completed"),
]


class TaskDialog(QDialog):
    """Fereastră popup curată pentru crearea sau editarea unui Task."""
    def __init__(self, parent, users: list[dict], task: Task = None, default_status: str = "Backlog"):
        super().__init__(parent)
        self.task = task
        self.setWindowTitle(f"Edit TaskFlow #{task.id}" if task else "Create New Task")
        self.setFixedWidth(420)
        self.setStyleSheet("""
            QDialog { background-color: #ffffff; }
            QLineEdit, QTextEdit, QComboBox {
                border: 1px solid #d0d7d3;
                border-radius: 8px;
                padding: 7px 10px;
                background-color: #ffffff;
            }
            QLineEdit:focus, QTextEdit:focus, QComboBox:focus {
                border: 1.5px solid #235c42;
            }
        """)
        layout = QVBoxLayout(self)
        form = QFormLayout()

        self.title_input = QLineEdit(task.title if task else "")
        self.title_input.setPlaceholderText("e.g., Implement Supabase sync...")

        self.desc_input = QTextEdit(task.description if task else "")
        self.desc_input.setMaximumHeight(70)
        self.desc_input.setPlaceholderText("Details or subtasks...")

        self.assignee_combo = QComboBox()
        self.assignee_combo.setEditable(True)
        for u in users:
            self.assignee_combo.addItem(u["name"])
        self.assignee_combo.addItem("Shared")
        if task:
            self.assignee_combo.setCurrentText(task.assignee)

        self.priority_combo = QComboBox()
        self.priority_combo.addItems(["P1", "P2", "P3"])
        if task and task.priority in ["P1", "P2", "P3"]:
            self.priority_combo.setCurrentText(task.priority)

        self.status_combo = QComboBox()
        self.status_combo.addItems([c[0] for c in STATUS_COLUMNS])
        self.status_combo.setCurrentText(task.status if task else default_status)

        self.date_input = QLineEdit(task.due_date if task else "2026-11-30")

        form.addRow("Title:", self.title_input)
        form.addRow("Notes:", self.desc_input)
        form.addRow("Assignee:", self.assignee_combo)
        form.addRow("Priority:", self.priority_combo)
        form.addRow("Column:", self.status_combo)
        form.addRow("Due Date:", self.date_input)
        layout.addLayout(form)

        btns = QHBoxLayout()
        if task:
            self.delete_btn = QPushButton("Delete")
            self.delete_btn.setObjectName("DangerBtn")
            self.delete_btn.clicked.connect(self._on_delete)
            btns.addWidget(self.delete_btn)

        btns.addStretch()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.clicked.connect(self.reject)
        save_btn = QPushButton("Save Task")
        save_btn.setObjectName("GreenBtn")
        save_btn.clicked.connect(self.accept)

        btns.addWidget(cancel_btn)
        btns.addWidget(save_btn)
        layout.addLayout(btns)
        self.deleted = False

    def _on_delete(self):
        self.deleted = True
        self.accept()


class MainWindow(QMainWindow):
    def __init__(self, controller: TaskController):
        super().__init__()
        self.controller = controller
        self.selected_user_id = None
        self.setWindowTitle("TaskFlow — Desktop Project & Administration Board")
        self.resize(1340, 720)
        self.setStyleSheet(KANBAN_STYLESHEET)
        self._setup_ui()
        self.refresh_all()

    def _setup_ui(self):
        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(0, 0, 0, 0)
        root.setSpacing(0)

        # --- 1. TOP HEADER (TaskFlow Green Identity) ---
        header = QFrame()
        header.setObjectName("TopHeader")
        header_layout = QVBoxLayout(header)
        header_layout.setContentsMargins(20, 14, 20, 0)
        header_layout.setSpacing(10)

        title_row = QHBoxLayout()
        title_row.setSpacing(10)

        logo_box = QLabel("✓")
        logo_box.setObjectName("LogoIcon")
        logo_box.setFixedSize(28, 28)
        logo_box.setAlignment(Qt.AlignmentFlag.AlignCenter)

        proj_lbl = QLabel("TaskFlow")
        proj_lbl.setObjectName("ProjectTitle")

        title_row.addWidget(logo_box)
        title_row.addWidget(proj_lbl)
        title_row.addStretch()

        status_pill = QLabel(f"● {self.controller.get_connection_status()}")
        status_pill.setStyleSheet(
            "color: #235c42; background-color: #f7faf8; border: 1px solid #c5d1ca; "
            "padding: 5px 12px; border-radius: 12px; font-size: 11px; font-weight: 700;"
        )
        title_row.addWidget(status_pill)

        btn_reschedule = QPushButton("⏰ End-of-Day Reschedule (REQ04)")
        btn_reschedule.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_reschedule.clicked.connect(self.handle_auto_reschedule)
        title_row.addWidget(btn_reschedule)

        btn_new = QPushButton("＋ New Task")
        btn_new.setObjectName("GreenBtn")
        btn_new.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_new.clicked.connect(lambda: self.open_task_dialog())
        title_row.addWidget(btn_new)

        header_layout.addLayout(title_row)

        # Tab-uri de navigare
        tabs_row = QHBoxLayout()
        tabs_row.setSpacing(4)
        self.tab_board_btn = QPushButton("◫  Current sprint (Board)")
        self.tab_board_btn.setObjectName("TabBtn")
        self.tab_board_btn.setProperty("active", True)
        self.tab_board_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.tab_board_btn.clicked.connect(lambda: self.switch_tab(0))

        self.tab_team_btn = QPushButton("👥  Team && Roles Administration")
        self.tab_team_btn.setObjectName("TabBtn")
        self.tab_team_btn.setProperty("active", False)
        self.tab_team_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        self.tab_team_btn.clicked.connect(lambda: self.switch_tab(1))

        tabs_row.addWidget(self.tab_board_btn)
        tabs_row.addWidget(self.tab_team_btn)
        tabs_row.addStretch()
        header_layout.addLayout(tabs_row)

        root.addWidget(header)

        # --- 2. FILTER BAR ---
        filter_bar = QFrame()
        filter_bar.setObjectName("FilterBar")
        f_layout = QHBoxLayout(filter_bar)
        f_layout.setContentsMargins(20, 10, 20, 10)

        self.search_input = QLineEdit()
        self.search_input.setObjectName("SearchBox")
        self.search_input.setPlaceholderText("🔍  Filter by keyword or team member (e.g., Evghenia, Ivo, Alexandra)...")
        self.search_input.textChanged.connect(self.refresh_board)
        f_layout.addWidget(self.search_input)

        btn_refresh = QPushButton("↻ Refresh")
        btn_refresh.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_refresh.clicked.connect(self.refresh_all)
        f_layout.addWidget(btn_refresh)
        root.addWidget(filter_bar)

        # --- 3. STACKED PAGES ---
        self.pages = QStackedWidget()
        self.board_page = QWidget()
        self._setup_board_page()
        self.team_page = QWidget()
        self._setup_team_page()

        self.pages.addWidget(self.board_page)
        self.pages.addWidget(self.team_page)
        root.addWidget(self.pages)

    def switch_tab(self, index: int):
        self.pages.setCurrentIndex(index)
        self.tab_board_btn.setProperty("active", index == 0)
        self.tab_team_btn.setProperty("active", index == 1)
        for btn in (self.tab_board_btn, self.tab_team_btn):
            btn.style().unpolish(btn)
            btn.style().polish(btn)

    # --- PAGINA 1: KANBAN BOARD ---
    def _setup_board_page(self):
        layout = QHBoxLayout(self.board_page)
        layout.setContentsMargins(18, 16, 18, 16)
        layout.setSpacing(12)

        self.column_widgets = {}
        self.column_counts = {}

        for status_name, dot_color, desc_text in STATUS_COLUMNS:
            col_frame = QFrame()
            col_frame.setObjectName("KanbanColumn")
            col_layout = QVBoxLayout(col_frame)
            col_layout.setContentsMargins(12, 12, 12, 12)
            col_layout.setSpacing(6)

            top = QHBoxLayout()
            dot = QLabel("●")
            dot.setStyleSheet(f"color: {dot_color}; font-size: 14px;")
            lbl = QLabel(status_name)
            lbl.setObjectName("ColumnTitle")
            count_lbl = QLabel("0")
            count_lbl.setObjectName("CountBadge")

            add_col_btn = QPushButton("+")
            add_col_btn.setFixedSize(26, 26)
            add_col_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            add_col_btn.setStyleSheet("border: none; background: transparent; font-weight: bold; font-size: 16px; color: #235c42;")
            add_col_btn.clicked.connect(lambda _, s=status_name: self.open_task_dialog(default_status=s))

            top.addWidget(dot)
            top.addWidget(lbl)
            top.addWidget(count_lbl)
            top.addStretch()
            top.addWidget(add_col_btn)
            col_layout.addLayout(top)

            sub = QLabel(desc_text)
            sub.setObjectName("ColumnSubtitle")
            col_layout.addWidget(sub)

            scroll = QScrollArea()
            scroll.setWidgetResizable(True)
            scroll.setFrameShape(QFrame.Shape.NoFrame)
            scroll.setStyleSheet("background-color: transparent;")

            cards_container = QWidget()
            cards_container.setStyleSheet("background-color: transparent;")
            cards_layout = QVBoxLayout(cards_container)
            cards_layout.setContentsMargins(0, 4, 0, 4)
            cards_layout.setSpacing(10)
            cards_layout.addStretch()

            scroll.setWidget(cards_container)
            col_layout.addWidget(scroll)

            layout.addWidget(col_frame)
            self.column_widgets[status_name] = cards_layout
            self.column_counts[status_name] = count_lbl

    def _create_task_card(self, task: Task) -> QFrame:
        card = QFrame()
        card.setObjectName("TaskCard")
        c_layout = QVBoxLayout(card)
        c_layout.setContentsMargins(12, 10, 12, 10)
        c_layout.setSpacing(6)

        r1 = QHBoxLayout()
        id_lbl = QLabel(f"● TaskFlow #{task.id}")
        id_lbl.setStyleSheet("color: #235c42; font-size: 10px; font-weight: 700;")
        r1.addWidget(id_lbl)
        r1.addStretch()

        statuses = [c[0] for c in STATUS_COLUMNS]
        curr_idx = statuses.index(task.status) if task.status in statuses else 0

        if curr_idx > 0:
            btn_left = QPushButton("◀")
            btn_left.setObjectName("CardActionBtn")
            btn_left.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_left.setToolTip(f"Move to {statuses[curr_idx - 1]}")
            btn_left.clicked.connect(lambda _, t=task, s=statuses[curr_idx - 1]: self.move_task_status(t, s))
            r1.addWidget(btn_left)

        if curr_idx < len(statuses) - 1:
            btn_right = QPushButton("▶")
            btn_right.setObjectName("CardActionBtn")
            btn_right.setCursor(Qt.CursorShape.PointingHandCursor)
            btn_right.setToolTip(f"Move to {statuses[curr_idx + 1]}")
            btn_right.clicked.connect(lambda _, t=task, s=statuses[curr_idx + 1]: self.move_task_status(t, s))
            r1.addWidget(btn_right)

        btn_edit = QPushButton("✎")
        btn_edit.setObjectName("CardActionBtn")
        btn_edit.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_edit.setToolTip("Edit / Delete Task")
        btn_edit.clicked.connect(lambda _, t=task: self.open_task_dialog(task=t))
        r1.addWidget(btn_edit)

        c_layout.addLayout(r1)

        title_lbl = QLabel(task.title)
        title_lbl.setObjectName("CardTitle")
        title_lbl.setWordWrap(True)
        c_layout.addWidget(title_lbl)

        r3 = QHBoxLayout()
        r3.setSpacing(6)
        prio_lbl = QLabel(task.priority)
        if task.priority in ("P1", "High"):
            prio_lbl.setObjectName("P1Badge")
        elif task.priority in ("P2", "Medium"):
            prio_lbl.setObjectName("P2Badge")
        else:
            prio_lbl.setObjectName("P3Badge")

        assignee_lbl = QLabel(task.assignee)
        assignee_lbl.setObjectName("SharedBadge")

        r3.addWidget(prio_lbl)
        r3.addWidget(assignee_lbl)
        r3.addStretch()
        c_layout.addLayout(r3)

        return card

    def refresh_board(self):
        query = self.search_input.text()
        tasks = self.controller.load_tasks(query, "All")

        for status_name, col_layout in self.column_widgets.items():
            while col_layout.count() > 1:
                item = col_layout.takeAt(0)
                if item.widget():
                    item.widget().deleteLater()

        counts = {c[0]: 0 for c in STATUS_COLUMNS}
        for task in tasks:
            col_name = task.status if task.status in self.column_widgets else "Backlog"
            card = self._create_task_card(task)
            target_layout = self.column_widgets[col_name]
            target_layout.insertWidget(target_layout.count() - 1, card)
            counts[col_name] += 1

        for status_name, count in counts.items():
            self.column_counts[status_name].setText(str(count))

    def move_task_status(self, task: Task, new_status: str):
        self.controller.edit_task(
            task.id, task.title, task.description, task.assignee,
            task.priority, new_status, task.due_date
        )
        self.refresh_board()

    def open_task_dialog(self, task: Task = None, default_status: str = "Backlog"):
        dlg = TaskDialog(self, self.controller.get_users(), task, default_status)
        if dlg.exec():
            try:
                if task and dlg.deleted:
                    self.controller.remove_task(task.id)
                elif task:
                    self.controller.edit_task(
                        task.id,
                        dlg.title_input.text(),
                        dlg.desc_input.toPlainText(),
                        dlg.assignee_combo.currentText(),
                        dlg.priority_combo.currentText(),
                        dlg.status_combo.currentText(),
                        dlg.date_input.text()
                    )
                else:
                    self.controller.create_task(
                        dlg.title_input.text(),
                        dlg.desc_input.toPlainText(),
                        dlg.assignee_combo.currentText(),
                        dlg.priority_combo.currentText(),
                        dlg.status_combo.currentText(),
                        dlg.date_input.text()
                    )
                self.refresh_board()
            except ValueError as e:
                QMessageBox.warning(self, "Validation Error", str(e))

    def handle_auto_reschedule(self):
        count = self.controller.run_end_of_day_scheduler()
        self.refresh_board()
        QMessageBox.information(
            self,
            "End-of-Day Scheduler",
            f"Automated Rescheduling complete!\n{count} uncompleted task(s) moved to next day (+1) and priority escalated."
        )

    # --- PAGINA 2: TEAM & ROLES ---
    def _setup_team_page(self):
        layout = QHBoxLayout(self.team_page)
        layout.setContentsMargins(18, 18, 18, 18)
        layout.setSpacing(16)

        left_box = QVBoxLayout()
        self.users_table = QTableWidget(0, 4)
        self.users_table.setHorizontalHeaderLabels(["ID", "Member Name", "Role", "Assigned Platform"])
        self.users_table.verticalHeader().setVisible(False)
        self.users_table.verticalHeader().setDefaultSectionSize(40)
        self.users_table.setColumnWidth(0, 45)
        self.users_table.horizontalHeader().setSectionResizeMode(1, QHeaderView.ResizeMode.Stretch)
        self.users_table.horizontalHeader().setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        self.users_table.horizontalHeader().setSectionResizeMode(3, QHeaderView.ResizeMode.Stretch)
        self.users_table.setSelectionBehavior(QTableWidget.SelectionBehavior.SelectRows)
        self.users_table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.users_table.itemSelectionChanged.connect(self.on_user_selected)
        left_box.addWidget(self.users_table)

        btn_row = QHBoxLayout()
        btn_row.addStretch()
        btn_del = QPushButton("Remove Selected Member")
        btn_del.setObjectName("DangerBtn")
        btn_del.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_del.clicked.connect(self.handle_delete_user)
        btn_row.addWidget(btn_del)
        left_box.addLayout(btn_row)

        right_panel = QFrame()
        right_panel.setFixedWidth(320)
        right_panel.setStyleSheet("background-color: #f7faf8; border: 1px solid #d5e0d9; border-radius: 12px;")
        p_layout = QVBoxLayout(right_panel)
        p_layout.setContentsMargins(16, 16, 16, 16)
        p_layout.setSpacing(10)

        lbl = QLabel("Manage Team Member")
        lbl.setStyleSheet("font-size: 16px; font-weight: 700; color: #16211c; border: none;")
        p_layout.addWidget(lbl)

        p_layout.addWidget(QLabel("Full Name:"))
        self.user_name_input = QLineEdit()
        self.user_name_input.setStyleSheet("background-color: #ffffff; border: 1px solid #d0d7d3; border-radius: 8px; padding: 7px;")
        p_layout.addWidget(self.user_name_input)

        p_layout.addWidget(QLabel("Role:"))
        self.user_role_input = QLineEdit()
        self.user_role_input.setStyleSheet("background-color: #ffffff; border: 1px solid #d0d7d3; border-radius: 8px; padding: 7px;")
        p_layout.addWidget(self.user_role_input)

        p_layout.addWidget(QLabel("Platform:"))
        self.user_platform_combo = QComboBox()
        self.user_platform_combo.setStyleSheet("background-color: #ffffff; border: 1px solid #d0d7d3; border-radius: 8px; padding: 6px;")
        self.user_platform_combo.addItems(["Mobile Application", "Desktop Application", "Web Application", "Backend / Database"])
        p_layout.addWidget(self.user_platform_combo)

        self.btn_save_user = QPushButton("＋ Register Member")
        self.btn_save_user.setObjectName("GreenBtn")
        self.btn_save_user.setCursor(Qt.CursorShape.PointingHandCursor)
        self.btn_save_user.clicked.connect(self.handle_save_user)
        p_layout.addWidget(self.btn_save_user)

        btn_clear = QPushButton("Clear Selection")
        btn_clear.setCursor(Qt.CursorShape.PointingHandCursor)
        btn_clear.clicked.connect(self.clear_user_form)
        p_layout.addWidget(btn_clear)
        p_layout.addStretch()

        layout.addLayout(left_box, 3)
        layout.addWidget(right_panel, 1)

    def refresh_all(self):
        self.refresh_board()
        self.refresh_users_table()

    def refresh_users_table(self):
        users = self.controller.get_users()
        self._current_users = users
        self.users_table.setRowCount(len(users))
        for row, u in enumerate(users):
            self.users_table.setItem(row, 0, QTableWidgetItem(str(u["id"])))
            self.users_table.setItem(row, 1, QTableWidgetItem(u["name"]))
            self.users_table.setItem(row, 2, QTableWidgetItem(u["role"]))
            self.users_table.setItem(row, 3, QTableWidgetItem(u["platform"]))

    def on_user_selected(self):
        row = self.users_table.currentRow()
        if row < 0 or row >= len(self._current_users):
            return
        user = self._current_users[row]
        self.selected_user_id = user["id"]
        self.user_name_input.setText(user["name"])
        self.user_role_input.setText(user["role"])
        self.user_platform_combo.setCurrentText(user["platform"])
        self.btn_save_user.setText(f"Save Changes #{user['id']}")

    def clear_user_form(self):
        self.selected_user_id = None
        self.users_table.clearSelection()
        self.user_name_input.clear()
        self.user_role_input.clear()
        self.btn_save_user.setText("＋ Register Member")

    def handle_save_user(self):
        try:
            if self.selected_user_id is None:
                self.controller.create_user(
                    self.user_name_input.text(),
                    self.user_role_input.text(),
                    self.user_platform_combo.currentText()
                )
            else:
                self.controller.edit_user(
                    self.selected_user_id,
                    self.user_name_input.text(),
                    self.user_role_input.text(),
                    self.user_platform_combo.currentText()
                )
            self.clear_user_form()
            self.refresh_users_table()
        except ValueError as e:
            QMessageBox.warning(self, "Validation Error", str(e))

    def handle_delete_user(self):
        if self.selected_user_id is None:
            return
        self.controller.remove_user(self.selected_user_id)
        self.clear_user_form()
        self.refresh_users_table()