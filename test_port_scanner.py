"""
Tests for PortScanner — unittest compatible.
Run: python -m unittest discover tests/
"""
import sys, os, socket, threading, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.port_scanner import PortScanner, COMMON_PORTS, SERVICE_MAP

def make_scanner(target="localhost", port_range="80-82", use_common=False, timeout=1.0, threads=10):
    return PortScanner(target, port_range, use_common, timeout, threads)

class TestPortScannerParsing(unittest.TestCase):

    def test_parse_range(self):
        self.assertEqual(make_scanner(port_range="1-5")._parse_ports(), [1,2,3,4,5])

    def test_parse_csv(self):
        self.assertEqual(make_scanner(port_range="22,80,443")._parse_ports(), [22,80,443])

    def test_parse_common(self):
        ports = make_scanner(use_common=True)._parse_ports()
        self.assertIn(80, ports)
        self.assertIn(443, ports)
        self.assertEqual(len(ports), len(COMMON_PORTS))

    def test_single_port(self):
        self.assertEqual(make_scanner(port_range="443-443")._parse_ports(), [443])

    def test_service_map_http(self):
        self.assertEqual(SERVICE_MAP[80], "HTTP")

    def test_service_map_https(self):
        self.assertEqual(SERVICE_MAP[443], "HTTPS")

    def test_service_map_ssh(self):
        self.assertEqual(SERVICE_MAP[22], "SSH")

    def test_service_map_mysql(self):
        self.assertEqual(SERVICE_MAP[3306], "MySQL")

    def test_resolve_localhost(self):
        ip = make_scanner(target="localhost")._resolve_target()
        self.assertIn(ip, ("127.0.0.1", "::1"))

    def test_resolve_invalid_host(self):
        ip = make_scanner(target="this.host.does.not.exist.invalid")._resolve_target()
        self.assertIsNone(ip)

    def test_detects_open_port(self):
        server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        server.bind(("127.0.0.1", 0))
        port = server.getsockname()[1]
        server.listen(1)
        def _accept():
            try:
                conn, _ = server.accept(); conn.close()
            except Exception:
                pass
        threading.Thread(target=_accept, daemon=True).start()
        scanner = PortScanner("127.0.0.1", f"{port}-{port}", False, 1.0, 5)
        result = scanner._scan_port("127.0.0.1", port)
        server.close()
        self.assertIsNotNone(result)
        self.assertEqual(result["port"], port)

    def test_closed_port_returns_none(self):
        scanner = PortScanner("127.0.0.1", "1-1", False, 0.3, 5)
        result = scanner._scan_port("127.0.0.1", 1)
        self.assertIsNone(result)

    def test_save_creates_file(self):
        s = make_scanner()
        s.open_ports = [{"port": 80, "service": "HTTP", "banner": ""}]
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "scan.txt")
            s._save(out, "localhost", 1.23)
            self.assertTrue(os.path.exists(out))
            content = open(out).read()
            self.assertIn("80", content)
            self.assertIn("HTTP", content)

if __name__ == "__main__":
    unittest.main()
