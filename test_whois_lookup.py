"""
Tests for WhoisLookup — unittest compatible.
Run: python -m unittest discover tests/
"""
import sys, os, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.whois_lookup import WhoisLookup, TLD_SERVERS

class TestWhoisLookup(unittest.TestCase):

    def test_com_tld(self):
        self.assertEqual(WhoisLookup("example.com")._get_whois_server(), "whois.verisign-grs.com")

    def test_net_tld(self):
        self.assertEqual(WhoisLookup("example.net")._get_whois_server(), "whois.verisign-grs.com")

    def test_org_tld(self):
        self.assertEqual(WhoisLookup("python.org")._get_whois_server(), "whois.pir.org")

    def test_io_tld(self):
        self.assertEqual(WhoisLookup("startup.io")._get_whois_server(), "whois.nic.io")

    def test_unknown_tld_fallback(self):
        self.assertEqual(WhoisLookup("example.xyz")._get_whois_server(), "whois.iana.org")

    def test_domain_normalised_lowercase(self):
        self.assertEqual(WhoisLookup("EXAMPLE.COM").domain, "example.com")

    def test_domain_stripped(self):
        self.assertEqual(WhoisLookup("  example.com  ").domain, "example.com")

    def test_referral_extracted(self):
        raw = "% IANA WHOIS\nwhois: whois.verisign-grs.com\n"
        ref = WhoisLookup("example.com")._follow_referral(raw)
        self.assertEqual(ref, "whois.verisign-grs.com")

    def test_referral_none_when_absent(self):
        self.assertIsNone(WhoisLookup("example.com")._follow_referral("No referral\n"))

    def test_extract_registrar(self):
        data = WhoisLookup("example.com")._extract("Registrar: Acme Registrar Inc.\n")
        self.assertEqual(data.get("Registrar"), "Acme Registrar Inc.")

    def test_extract_created_date(self):
        data = WhoisLookup("example.com")._extract("Creation Date: 2000-01-01T00:00:00Z\n")
        self.assertIn("2000-01-01", data.get("Created", ""))

    def test_extract_name_servers_list(self):
        raw = "Name Server: ns1.example.com\nName Server: ns2.example.com\n"
        data = WhoisLookup("example.com")._extract(raw)
        ns = data.get("Name Servers", [])
        self.assertIsInstance(ns, list)
        self.assertEqual(len(ns), 2)

    def test_extract_empty_raw(self):
        self.assertEqual(WhoisLookup("example.com")._extract(""), {})

    def test_extract_dnssec(self):
        data = WhoisLookup("example.com")._extract("DNSSEC: signedDelegation\n")
        self.assertEqual(data.get("DNSSEC"), "signedDelegation")

    def test_resolve_localhost(self):
        ip = WhoisLookup("localhost")._resolve_dns()
        self.assertIsNotNone(ip)

    def test_resolve_invalid_returns_none(self):
        ip = WhoisLookup("this.is.not.real.invalid")._resolve_dns()
        self.assertIsNone(ip)

    def test_tld_map_has_common_tlds(self):
        for tld in ["com","net","org","io","uk","de","ai","app","dev","pk"]:
            self.assertIn(tld, TLD_SERVERS, f"Missing TLD: {tld}")

    def test_save_creates_file(self):
        w = WhoisLookup("example.com")
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "whois.txt")
            w._save(out, "raw data", {"Registrar": "Test Registrar"}, "93.184.216.34")
            self.assertTrue(os.path.exists(out))
            content = open(out).read()
            self.assertIn("Test Registrar", content)
            self.assertIn("example.com", content)

if __name__ == "__main__":
    unittest.main()
