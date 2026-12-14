from flask import Flask, render_template, request, session, redirect, url_for

import models

app = Flask(__name__)
app.secret_key = "demo-only-not-a-real-secret"
models.init_db()  # import 時初始化（gunicorn/Render 用）；idempotent


@app.route("/login/<role>")
def login(role):
    session["role"] = role if role in ("officer", "guest") else "guest"
    return redirect(url_for("index"))


@app.route("/")
def index():
    category = request.args.get("category") or None
    sort = request.args.get("sort", "desc")
    page = max(1, int(request.args.get("page", 1)))
    rows, total = models.query_appointments(category=category, sort=sort, page=page)
    pages = max(1, (total + 4) // 5)
    return render_template(
        "index.html",
        rows=rows,
        categories=models.CATEGORIES,
        category=category,
        sort=sort,
        page=page,
        pages=pages,
        role=session.get("role", "guest"),
    )


# REQ-01（Issue#1）・待於 Qoder IDE 以 Comet 五階段實現：/export CSV 導出＋權限校驗。


if __name__ == "__main__":
    models.init_db()
    app.run(debug=True, port=5000)