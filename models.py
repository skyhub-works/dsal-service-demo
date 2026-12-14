import os
import sqlite3

DB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data.db")

SEED = [
    ("就業登記", "申請 JOB-001", "2026-01-05", "待處理"),
    ("就業登記", "申請 JOB-002", "2026-01-12", "已預約"),
    ("職業培訓", "報名 TRN-001", "2026-01-08", "待處理"),
    ("職業培訓", "報名 TRN-002", "2026-01-20", "已預約"),
    ("勞動諮詢", "諮詢 CON-001", "2026-01-03", "已完成"),
    ("勞動諮詢", "諮詢 CON-002", "2026-01-15", "待處理"),
    ("就業登記", "申請 JOB-003", "2026-01-25", "已預約"),
    ("職業培訓", "報名 TRN-003", "2026-01-28", "待處理"),
]

CATEGORIES = ["就業登記", "職業培訓", "勞動諮詢"]


def _conn():
    return sqlite3.connect(DB)


def init_db():
    with _conn() as c:
        c.execute(
            "CREATE TABLE IF NOT EXISTS appointments ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, category TEXT, title TEXT, date TEXT, status TEXT)"
        )
        n = c.execute("SELECT COUNT(*) FROM appointments").fetchone()[0]
        if n == 0:
            c.executemany(
                "INSERT INTO appointments (category,title,date,status) VALUES (?,?,?,?)", SEED
            )


def query_appointments(category=None, sort="desc", page=1, per_page=5):
    # BUG-01（種子缺陷）：ascending 被忽略，恒返回 descending。live hotfix 修復。
    order = "DESC"
    sql = "SELECT id,category,title,date,status FROM appointments"
    args = []
    if category:
        sql += " WHERE category=?"
        args.append(category)
    sql += f" ORDER BY date {order}, id {order} LIMIT ? OFFSET ?"
    args += [per_page, (page - 1) * per_page]
    with _conn() as c:
        rows = c.execute(sql, args).fetchall()
        cnt_sql = "SELECT COUNT(*) FROM appointments"
        cnt_args = []
        if category:
            cnt_sql += " WHERE category=?"
            cnt_args.append(category)
        total = c.execute(cnt_sql, cnt_args).fetchone()[0]
    return rows, total


def is_officer(session):
    return session.get("role") == "officer"