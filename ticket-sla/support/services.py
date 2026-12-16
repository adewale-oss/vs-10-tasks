from datetime import timedelta

from support.models import Ticket

SLA_HOURS = {"high": 4, "medium": 24, "low": 72}


def open_tickets():
    return Ticket.objects.filter(status="open")


def sla_hours(ticket):
    return SLA_HOURS.get(ticket.priority, 72)


def is_breached(ticket, now):
    return now > ticket.created_at + timedelta(hours=sla_hours(ticket))


def sla_report(now):
    tickets = list(open_tickets())
    breached = [t for t in tickets if is_breached(t, now)]
    return {"open": len(tickets), "breached": len(breached), "breached_tickets": breached}
