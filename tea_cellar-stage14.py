# === Stage 14: Статусы записей ===
# Project: TeaCellar
TEA_LIFECYCLE = ("новый", "готов", "запечатан", "открыт", "выпит", "отбракован")

VALID_TRANSITIONS = {
    "новый": {"готов", "отбракован"},
    "готов": {"запечатан", "отбракован"},
    "запечатан": {"открыт"},
    "открыт": {"выпит", "отбракован"},
    "выпит": set(),
    "отбракован": set(),
}

from enum import Enum


class TeaStatus(Enum):
    NEW = "новый"
    READY = "готов"
    SEALED = "запечатан"
    OPENED = "открыт"
    DRANK = "выпит"
    DISCARDED = "отбракован"


LIFECYCLE_STATES = list(TeaStatus)

TRANSITIONS = {
    TeaStatus.NEW: {TeaStatus.READY, TeaStatus.DISCARDED},
    TeaStatus.READY: {TeaStatus.SEALED, TeaStatus.DISCARDED},
    TeaStatus.SEALED: {TeaStatus.OPENED},
    TeaStatus.OPENED: {TeaStatus.DRANK, TeaStatus.DISCARDED},
    TeaStatus.DRANK: set(),
    TeaStatus.DISCARDED: set(),
}


def can_transition(from_status, to_status):
    allowed = TRANSITIONS.get(from_status, set())
    return to_status in allowed


def transition_status(tea_status, to_status):
    if not can_transition(tea_status, to_status):
        raise ValueError(
            f"Переход из '{tea_status.value}' в "
            f"'{to_status.value}' не допустим"
        )
    return to_status


def cycle_path():
    path = [TeaStatus.NEW]
    current = TeaStatus.NEW
    while current not in (TeaStatus.DRANK, TeaStatus.DISCARDED):
        for candidate in sorted(TRANSITIONS[current], key=lambda s: s.value):
            path.append(candidate)
            current = candidate
            break
    return path
