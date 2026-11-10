"""Tests of the whole pipeline against the LOCAL servers (synthetic data only).

Needs: the FHIR server (fhir/docker-compose.yml) on :8090 and, for the DHIS2 tests, the local
DHIS2 on :8080 holding the Sri Lanka build. Tests are skipped, with the reason shown, when a
server is not reachable. Run:  python3 -m unittest discover -s tests -v
"""
import base64
import json
import os
import subprocess
import sys
import unittest
import urllib.request

ROOT = os.path.join(os.path.dirname(__file__), "..")
S = lambda name: os.path.join(ROOT, "scripts", name)
FHIR = os.environ.get("FHIR_BASE", "http://localhost:8090/fhir")
DHIS2 = os.environ.get("DHIS2_URL", "http://localhost:8080")
AUTH = "Basic " + base64.b64encode(
    f"{os.environ.get('DHIS2_USER', 'admin')}:{os.environ.get('DHIS2_PASSWORD', 'district')}".encode()).decode()


def up(url, headers=None):
    try:
        urllib.request.urlopen(urllib.request.Request(url, headers=headers or {}), timeout=5)
        return True
    except Exception:
        return False


def run(script, *args):
    p = subprocess.run([sys.executable, S(script), *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def dhis2_has_build():
    if not up(DHIS2 + "/api/system/ping"):
        return False
    try:
        req = urllib.request.Request(DHIS2 + "/api/dataSets?filter=code:eq:AMH_MONTHLY&fields=id", headers={"Authorization": AUTH})
        return bool(json.load(urllib.request.urlopen(req, timeout=10))["dataSets"])
    except Exception:
        return False


FHIR_UP = up(FHIR + "/metadata")
DHIS2_UP = dhis2_has_build()


@unittest.skipUnless(FHIR_UP, "FHIR server not running on :8090 (docker compose -f fhir/docker-compose.yml up -d)")
class FhirSide(unittest.TestCase):
    def test_1_load_into_fhir_server_and_verify(self):
        code, out = run("load_fhir.py")
        self.assertEqual(code, 0, out)

    def test_2_derived_counts_equal_expected_counts_and_rules_hold(self):
        code, out = run("derive_counts.py")
        self.assertEqual(code, 0, out)

    def test_3_loader_refuses_a_non_local_server(self):
        p = subprocess.run([sys.executable, S("load_fhir.py")], capture_output=True, text=True,
                           env={**os.environ, "FHIR_BASE": "https://hapi.fhir.org/baseR4"})
        self.assertNotEqual(p.returncode, 0)
        self.assertIn("Refusing", p.stdout + p.stderr)


@unittest.skipUnless(FHIR_UP and DHIS2_UP, "needs the FHIR server and a local DHIS2 holding the Sri Lanka build (AMH_MONTHLY)")
class FhirToDhis2(unittest.TestCase):
    def test_1_counts_from_fhir_are_in_dhis2_and_equal(self):
        self.assertEqual(run("load_fhir.py")[0], 0)
        self.assertEqual(run("derive_counts.py")[0], 0)
        code, out = run("import_counts_dhis2.py")
        self.assertEqual(code, 0, out)

    def test_2_no_validation_violations_on_clean_data(self):
        code, out = run("run_dhis2_validation.py")
        self.assertEqual(code, 0, out)

    def test_3_validation_catches_planted_errors_then_data_is_restored(self):
        planted = {"dataValues": [
            {"dataElement": "AMH_REFERRED", "orgUnit": "TESTFAC-A", "period": "202510", "value": "9"},
            {"dataElement": "AMH_SCREENED", "orgUnit": "TESTFAC-A", "period": "202510", "value": "12"}]}
        req = urllib.request.Request(DHIS2 + "/api/dataValueSets?dataElementIdScheme=CODE&orgUnitIdScheme=CODE",
                                     data=json.dumps(planted).encode(), method="POST",
                                     headers={"Authorization": AUTH, "Content-Type": "application/json"})
        try:
            urllib.request.urlopen(req, timeout=60).read()
            code, out = run("run_dhis2_validation.py", "--expect", "2")   # rule 1 and rule 3 only
            self.assertEqual(code, 0, out)
        finally:
            restore = run("import_counts_dhis2.py")
        self.assertEqual(restore[0], 0, restore[1])
        self.assertEqual(run("run_dhis2_validation.py")[0], 0)

    def test_4_the_dhis2_build_matches_the_documented_design(self):
        code, out = run("verify_dhis2.py")
        self.assertEqual(code, 0, out[-600:])


if __name__ == "__main__":
    unittest.main()
