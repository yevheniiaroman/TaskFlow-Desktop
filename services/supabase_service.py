import os
import json
from datetime import datetime, timedelta
from dotenv import load_dotenv
from supabase import create_client, Client
from models.task import Task

load_dotenv()

LOCAL_DB_FILE = "local_data.json"


class SupabaseService:
    def __init__(self):
        url = os.getenv("SUPABASE_URL", "").strip()
        key = os.getenv("SUPABASE_KEY", "").strip()
        self._mock_tasks = []
        self._mock_users = []

        if url.startswith("http") and key:
            self.client: Client = create_client(url, key)
            self.is_connected = True
        else:
            self.client = None
            self.is_connected = False
            self._load_local_data()

    def _load_local_data(self):
        if os.path.exists(LOCAL_DB_FILE):
            try:
                with open(LOCAL_DB_FILE, "r", encoding="utf-8") as f:
                    data = json.load(f)
                self._mock_tasks = [Task.from_dict(t) for t in data.get("tasks", [])]
                self._mock_users = data.get("users", [])
                return
            except Exception:
                pass

        self._mock_tasks = [
            Task(id=1, title="Set up Git repositories for each project", description="Create GitHub repo for Desktop app", assignee="Evghenia Roman", priority="P1", status="In Progress", due_date="2026-11-23"),
        ]
        self._mock_users = [
            {"id": 1, "name": "Ivo Dubšík", "role": "Mobile Developer", "platform": "Mobile Application"},
            {"id": 2, "name": "Evghenia Roman", "role": "Desktop Admin Developer", "platform": "Desktop Application"},
            {"id": 3, "name": "Alexandra Gradinaru", "role": "Backend & Web Lead", "platform": "Web Application"},
        ]
        self._save_local_data()

    def _save_local_data(self):
        if self.is_connected:
            return
        tasks_data = []
        for t in self._mock_tasks:
            d = t.to_dict()
            d["id"] = t.id
            tasks_data.append(d)

        with open(LOCAL_DB_FILE, "w", encoding="utf-8") as f:
            json.dump({"tasks": tasks_data, "users": self._mock_users}, f, indent=2, ensure_ascii=False)

    def get_all_tasks(self) -> list[Task]:
        if self.is_connected:
            response = self.client.table("tasks").select("*").order("id").execute()
            return [Task.from_dict(item) for item in response.data]
        return self._mock_tasks

    def add_task(self, task: Task) -> Task:
        if self.is_connected:
            data = task.to_dict()
            data.pop("id", None)
            response = self.client.table("tasks").insert(data).execute()
            return Task.from_dict(response.data[0])

        new_id = max([t.id for t in self._mock_tasks], default=0) + 1
        task.id = new_id
        self._mock_tasks.append(task)
        self._save_local_data()
        return task

    def update_task(self, task: Task):
        if self.is_connected:
            data = task.to_dict()
            data.pop("id", None)
            self.client.table("tasks").update(data).eq("id", task.id).execute()
        else:
            for idx, t in enumerate(self._mock_tasks):
                if t.id == task.id:
                    self._mock_tasks[idx] = task
                    break
            self._save_local_data()

    def delete_task(self, task_id: int):
        if self.is_connected:
            self.client.table("tasks").delete().eq("id", task_id).execute()
        else:
            self._mock_tasks = [t for t in self._mock_tasks if t.id != task_id]
            self._save_local_data()

    def auto_reschedule_uncompleted(self) -> int:
        tasks = self.get_all_tasks()
        priority_map = {"P3": "P2", "P2": "P1", "P1": "P1", "Low": "Medium", "Medium": "High", "High": "High"}
        updated_count = 0

        for task in tasks:
            if task.status not in ("Done", "Completed"):
                task.priority = priority_map.get(task.priority, "P1")
                try:
                    dt = datetime.strptime(task.due_date, "%Y-%m-%d")
                    task.due_date = (dt + timedelta(days=1)).strftime("%Y-%m-%d")
                except (ValueError, TypeError):
                    pass
                self.update_task(task)
                updated_count += 1
        return updated_count

    def get_team_members(self) -> list[dict]:
        if self.is_connected:
            response = self.client.table("team_members").select("*").order("id").execute()
            return response.data
        return self._mock_users

    def add_team_member(self, name: str, role: str, platform: str):
        if self.is_connected:
            self.client.table("team_members").insert({"name": name, "role": role, "platform": platform}).execute()
            return
        new_id = max([u["id"] for u in self._mock_users], default=0) + 1
        self._mock_users.append({"id": new_id, "name": name, "role": role, "platform": platform})
        self._save_local_data()

    def update_team_member(self, user_id: int, name: str, role: str, platform: str):
        if self.is_connected:
            self.client.table("team_members").update({"name": name, "role": role, "platform": platform}).eq("id", user_id).execute()
            return
        for u in self._mock_users:
            if u["id"] == user_id:
                u["name"] = name
                u["role"] = role
                u["platform"] = platform
                break
        self._save_local_data()

    def delete_team_member(self, user_id: int):
        if self.is_connected:
            self.client.table("team_members").delete().eq("id", user_id).execute()
            return
        self._mock_users = [u for u in self._mock_users if u["id"] != user_id]
        self._save_local_data()