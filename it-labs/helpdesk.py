"""Practice prioritizing a service desk queue using impact and urgency."""
import unittest

# Ticket, symptom, affected scope, work blocked, first action
QUEUE = [
    ("HD-101", "Printer offline", "individual", False, "Check queue and offer a nearby printer"),
    ("HD-102", "Portal unavailable", "site", True, "Confirm scope and notify incident lead"),
    ("HD-103", "Account locked", "individual", True, "Verify identity under the reset policy"),
    ("HD-104", "Shared drive slow", "team", False, "Compare access from two workstations"),
]


def priority(scope, blocked):
    """Apply the fictional desk's priority matrix. Lower numbers come first."""
    if scope not in ("individual", "team", "site") or type(blocked) is not bool:
        raise ValueError("Check impact and blocked status before assigning priority")
    if blocked:
        return 1 if scope == "site" else 2
    return 4 if scope == "individual" else 3


def triage(queue):
    # Stable sort preserves arrival order for ties.
    return sorted(queue, key=lambda row: priority(row[2], row[3]))


class TestQueue(unittest.TestCase):
    def test_order(self):
        self.assertEqual([r[0] for r in triage(QUEUE)], ["HD-102", "HD-103", "HD-104", "HD-101"])

    def test_ties(self):
        second = ("HD-105", "No display", "team", True, "Check display input")
        self.assertEqual(triage([QUEUE[2], second]), [QUEUE[2], second])

    def test_missing_scope(self):
        with self.assertRaises(ValueError):
            priority("", True)


if __name__ == "__main__":
    for ticket, issue, scope, blocked, action in triage(QUEUE):
        print(f"P{priority(scope, blocked)} | {ticket} | {issue} | {action}")
