from decimal import Decimal

from rides import services


def test_view_returns_all_fields(client):
    data = client.get("/fare/?km=3&minutes=10").json()
    assert set(data) == {"km", "minutes", "surge", "fare"}


def test_short_trip_pays_minimum():
    assert services.fare_quote(Decimal("1"), Decimal("2")) == Decimal("800")


def test_view_charges_for_minutes(client):
    # 300 + 10 x 120 + 20 x 25
    assert client.get("/fare/?km=10&minutes=20").json()["fare"] == "2000"
