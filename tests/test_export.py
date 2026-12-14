import pytest

import app as appmod
import models


@pytest.fixture(autouse=True)
def _db(tmp_path, monkeypatch):
    monkeypatch.setattr(models, "DB", str(tmp_path / "test.db"))
    models.init_db()


@pytest.fixture
def client():
    appmod.app.config["TESTING"] = True
    return appmod.app.test_client()


def _login(client, role):
    client.get(f"/login/{role}")


def test_guest_export_forbidden(client):
    _login(client, "guest")
    r = client.get("/export")
    assert r.status_code == 403


def test_officer_export_csv_bom_header(client):
    _login(client, "officer")
    r = client.get("/export")
    assert r.status_code == 200
    assert r.mimetype == "text/csv"
    body = r.get_data(as_text=True)
    assert body.startswith("﻿")
    assert "id,category,title,date,status" in body


def test_officer_export_respects_filter(client):
    _login(client, "officer")
    r = client.get("/export?category=就業登記")
    body = r.get_data(as_text=True)
    assert "JOB-" in body
    assert "TRN-" not in body


def test_export_button_visibility(client):
    _login(client, "officer")
    assert "導出" in client.get("/").get_data(as_text=True)
    _login(client, "guest")
    assert "導出" not in client.get("/").get_data(as_text=True)