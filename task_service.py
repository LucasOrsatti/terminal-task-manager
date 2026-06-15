from database import get_connection
from task_model import Task


def create_task(title: str, description: str = None) -> int:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO tasks (title, description, status) VALUES (?, ?, ?)",
        (title, description, "pending")
    )
    conn.commit()
    task_id = cursor.lastrowid
    conn.close()
    return task_id


def get_all_tasks():
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, title, description, status, created_at, completed_at FROM tasks ORDER BY created_at DESC")
    rows = cursor.fetchall()
    conn.close()
    return [Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        status=row["status"],
        created_at=row["created_at"],
        completed_at=row["completed_at"]
    ) for row in rows]


def get_task_by_id(task_id: int) -> Task | None:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, description, status, created_at, completed_at FROM tasks WHERE id = ?",
        (task_id,)
    )
    row = cursor.fetchone()
    conn.close()
    if row:
        return Task(
            id=row["id"],
            title=row["title"],
            description=row["description"],
            status=row["status"],
            created_at=row["created_at"],
            completed_at=row["completed_at"]
        )
    return None


def update_task(task_id: int, title: str = None, description: str = None, status: str = None, completed_at: str = None) -> bool:
    task = get_task_by_id(task_id)
    if not task:
        return False
    
    if title is None:
        title = task.title
    if description is None:
        description = task.description
    if status is None:
        status = task.status
    
    conn = get_connection()
    cursor = conn.cursor()
    if completed_at is not None:
        cursor.execute(
            "UPDATE tasks SET title = ?, description = ?, status = ?, completed_at = ? WHERE id = ?",
            (title, description, status, completed_at, task_id)
        )
    else:
        cursor.execute(
            "UPDATE tasks SET title = ?, description = ?, status = ? WHERE id = ?",
            (title, description, status, task_id)
        )
    conn.commit()
    conn.close()
    return True


def delete_task(task_id: int) -> bool:
    task = get_task_by_id(task_id)
    if not task:
        return False
    
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()
    return True


def toggle_status(task_id: int) -> bool:
    import datetime
    task = get_task_by_id(task_id)
    if not task:
        return False
    
    new_status = "completed" if task.status == "pending" else "pending"
    completed_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S") if new_status == "completed" else None
    return update_task(task_id, status=new_status, completed_at=completed_at)


def search_tasks(keyword: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, description, status, created_at, completed_at FROM tasks WHERE title LIKE ? ORDER BY created_at DESC",
        (f"%{keyword}%",)
    )
    rows = cursor.fetchall()
    conn.close()
    return [Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        status=row["status"],
        created_at=row["created_at"],
        completed_at=row["completed_at"]
    ) for row in rows]


def filter_by_status(status: str):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        "SELECT id, title, description, status, created_at, completed_at FROM tasks WHERE status = ? ORDER BY created_at DESC",
        (status,)
    )
    rows = cursor.fetchall()
    conn.close()
    return [Task(
        id=row["id"],
        title=row["title"],
        description=row["description"],
        status=row["status"],
        created_at=row["created_at"],
        completed_at=row["completed_at"]
    ) for row in rows]