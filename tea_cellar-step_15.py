# === Stage 15: Смена статуса ===
# Project: TeaCellar
status_transitions = {
    "draft": {"reviewed", "cancelled"},
    "reviewed": {"approved", "rejected"},
    "approved": {"served", "cancelled"},
    "served": {"cancelled"},
    "cancelled": set(),
}

reason_map = {
    "reviewed": ["needs_changes"],
    "rejected": ["tea_rejected"],
    "approved": ["ready_for_service"],
    "served": ["consumed"],
    "cancelled": ["cancelled"],
}


def allow_transition(from_status, to_status):
    return to_status in status_transitions.get(from_status, set())


def valid_reasons(from_status, to_status):
    return reason_map.get(to_status, [])


def set_status(tea, new_status, reason):
    if tea["status"] not in status_transitions:
        raise ValueError(f"unknown current status: {tea['status']}")
    if not allow_transition(tea["status"], new_status):
        raise ValueError(
            f"cannot transition from {tea['status']} to {new_status}"
        )
    if reason not in valid_reasons(tea["status"], new_status):
        raise ValueError(
            f"invalid reason for transition from {tea['status']} "
            f"to {new_status}"
        )
    tea["status"] = new_status
    tea["reason"] = reason
    tea["changed_at"] = __import__("datetime").datetime.now().isoformat()
    return tea
