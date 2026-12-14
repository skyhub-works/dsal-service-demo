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


def test_index_renders(client):
    r = client.get("/")
    assert r.status_code == 200
    assert "公共服務" in r.get_data(as_text=True)


def test_filter_category(client):
    r = client.get("/?category=就業登記")
    text = r.get_data(as_text=True)
    assert "JOB-" in text
    assert "TRN-" not in text


def test_pagination(client):
    p1 = client.get("/?page=1").get_data(as_text=True)
    p2 = client.get("/?page=2").get_data(as_text=True)
    assert p1 != p2


def test_desc_sort(client):
    rows, _ = models.query_appointments(sort="desc")
    dates = [r[3] for r in rows]
    assert dates == sorted(dates, reverse=True)


# 註：ascending 排序與 /export 尚未有測試（種子缺陷未覆蓋、功能未實現）。
# live 閉環時先補紅測試再修復／實現（TDD）。