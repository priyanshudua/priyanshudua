"""Interpret simulated workstation checks without contacting a network."""
from ipaddress import IPv4Address
import unittest

# Asset, IPv4 address, gateway reachable, known service reachable by IP, name resolves
CHECKS = [
    ("PC-01", "169.254.8.1", False, False, False),
    ("PC-02", "192.168.1.22", False, False, False),
    ("PC-03", "192.168.1.23", True, False, True),
    ("PC-04", "192.168.1.24", True, True, False),
    ("PC-05", "192.168.1.25", True, True, True),
]


def next_check(address, gateway, service, dns):
    ip = IPv4Address(address)
    if ip.is_link_local:
        return "Link-local address: check adapter connection and DHCP lease"
    if not service:
        if not gateway:
            return "Check subnet and gateway settings, then compare with a working PC"
        return "Check upstream routing and service status"
    if not dns:
        return "Check configured DNS resolver and compare hostname lookup results"
    return "Service IP and DNS passed. Check application sign-in and status"


class TestChecks(unittest.TestCase):
    def test_link_local(self):
        self.assertIn("DHCP", next_check(*CHECKS[0][1:]))

    def test_dns(self):
        self.assertIn("resolver", next_check(*CHECKS[3][1:]))

    def test_gateway_can_ignore_ping(self):
        self.assertIn("passed", next_check("192.168.1.5", False, True, True))

    def test_invalid_ip(self):
        with self.assertRaises(ValueError):
            next_check("192.168.300.1", True, True, False)


if __name__ == "__main__":
    for device, *checks in CHECKS:
        print(device, "|", next_check(*checks))
