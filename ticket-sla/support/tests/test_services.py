from datetime import datetime
from types import SimpleNamespace

import pytest

from support import services
from support.models import Ticket


@pytest.mark.django_db
def test_resolved_tickets_are_not_open():
    Ticket.objects.create(subject="x", status="Resolved", priority="low", created_at=datetime(2026, 12, 1))
    assert services.open_tickets().count() == 0


@pytest.mark.django_db
def test_open_status_ignores_case():
    Ticket.objects.create(subject="x", status="Open", priority="low", created_at=datetime(2026, 12, 1))
    assert services.open_tickets().count() == 1


def test_high_priority_sla_is_4_hours():
    assert services.sla_hours(SimpleNamespace(priority="HIGH")) == 4
