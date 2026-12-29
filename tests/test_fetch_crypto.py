"""Offline regression checks for failed public data requests."""
import contextlib
import importlib.util
import io
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError

spec = importlib.util.spec_from_file_location(
    "fetch_crypto", Path(__file__).resolve().parents[1] / "scripts" / "fetch_crypto.py")
fetch_crypto = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fetch_crypto)


class FetchErrorTest(unittest.TestCase):
    def test_network_and_http_errors_are_reported_without_tracebacks(self):
        for error in (URLError("offline"), HTTPError("https://example.test", 503, "Unavailable", {}, None), TimeoutError("timed out")):
            with self.subTest(error=error), tempfile.TemporaryDirectory() as directory:
                output = io.StringIO()
                with patch.object(fetch_crypto.urllib.request, "urlopen", side_effect=error):
                    with contextlib.redirect_stderr(output):
                        code = fetch_crypto.main(["--out-dir", directory, "--symbols", "BTC"])
                self.assertNotEqual(code, 0)
                self.assertIn("data-api.binance.vision", output.getvalue())
                self.assertIn(str(error), output.getvalue())
                self.assertNotIn("Traceback", output.getvalue())
                self.assertEqual(list(Path(directory).iterdir()), [])
