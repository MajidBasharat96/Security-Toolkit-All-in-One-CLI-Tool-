"""
Tests for HashGenerator — unittest compatible.
Run: python -m unittest discover tests/
"""
import sys, os, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from modules.hash_generator import HashGenerator

class TestHashGenerator(unittest.TestCase):

    def test_sha256_known_value(self):
        gen = HashGenerator("sha256")
        digest = gen._compute("sha256", b"hello world")
        self.assertEqual(digest, "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9")

    def test_md5_known_value(self):
        gen = HashGenerator("md5")
        digest = gen._compute("md5", b"hello world")
        self.assertEqual(digest, "5eb63bbbe01eeed093cb22bb8f5acdc3")

    def test_sha1_known_value(self):
        gen = HashGenerator("sha1")
        digest = gen._compute("sha1", b"hello world")
        self.assertEqual(digest, "2aae6c35c94fcfb415dbe95f408b9ce91ee846ed")

    def test_sha512_length(self):
        gen = HashGenerator("sha512")
        self.assertEqual(len(gen._compute("sha512", b"test")), 128)

    def test_sha3_256_length(self):
        gen = HashGenerator("sha3_256")
        self.assertEqual(len(gen._compute("sha3_256", b"test")), 64)

    def test_blake2b_length(self):
        gen = HashGenerator("blake2b")
        self.assertEqual(len(gen._compute("blake2b", b"test")), 128)

    def test_empty_string(self):
        gen = HashGenerator("sha256")
        self.assertEqual(len(gen._compute("sha256", b"")), 64)

    def test_file_hashing(self):
        gen = HashGenerator("sha256")
        with tempfile.NamedTemporaryFile(delete=False, suffix=".txt") as f:
            f.write(b"hello world"); path = f.name
        try:
            digest = gen._compute_file("sha256", path)
            self.assertEqual(digest, "b94d27b9934d3e08a52e52d7da7dabfac484efe37a5380ee9088f7ace2efcde9")
        finally:
            os.unlink(path)

    def test_output_file(self):
        gen = HashGenerator("sha256")
        with tempfile.TemporaryDirectory() as d:
            out = os.path.join(d, "output.txt")
            gen.hash_string("hello", output_file=out)
            self.assertTrue(os.path.exists(out))
            self.assertIn("sha256", open(out).read().lower())

    def test_different_inputs_different_hashes(self):
        gen = HashGenerator("sha256")
        d1 = gen._compute("sha256", b"hello")
        d2 = gen._compute("sha256", b"world")
        self.assertNotEqual(d1, d2)

    def test_deterministic(self):
        gen = HashGenerator("sha256")
        d1 = gen._compute("sha256", b"same input")
        d2 = gen._compute("sha256", b"same input")
        self.assertEqual(d1, d2)

if __name__ == "__main__":
    unittest.main()
