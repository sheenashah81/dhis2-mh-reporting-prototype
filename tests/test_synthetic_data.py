"""Offline tests of the SYNTHETIC data. No server needed.

Run:  python3 -m unittest discover -s tests -v
"""
import datetime
import hashlib
import json
import os
import subprocess
import sys
import tempfile
import unittest
from collections import Counter, defaultdict

ROOT = os.path.join(os.path.dirname(__file__), "..")
GEN = os.path.join(ROOT, "scripts", "generate_synthetic_fhir.py")
COMMITTED = os.path.join(ROOT, "data", "synthetic")
TAG_CODE = "synthetic"


def load(path):
    with open(path) as f:
        return json.load(f)


def sha(path):
    with open(path, "rb") as f:
        return hashlib.sha256(f.read()).hexdigest()


class SyntheticData(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bundle = load(os.path.join(COMMITTED, "bundle.json"))
        cls.expected = load(os.path.join(COMMITTED, "expected_counts.json"))["counts"]
        cls.res = [e["resource"] for e in cls.bundle["entry"]]
        cls.by_type = defaultdict(list)
        for r in cls.res:
            cls.by_type[r["resourceType"]].append(r)

    def test_generator_is_repeatable_and_matches_committed_files(self):
        """Two runs give identical files, identical to the ones in the repository."""
        hashes = []
        for _ in range(2):
            with tempfile.TemporaryDirectory() as d:
                subprocess.run([sys.executable, GEN], env={**os.environ, "SYNTHETIC_OUT": d},
                               check=True, capture_output=True)
                hashes.append(tuple(sha(os.path.join(d, n)) for n in ("bundle.json", "expected_counts.json")))
        self.assertEqual(hashes[0], hashes[1])
        committed = tuple(sha(os.path.join(COMMITTED, n)) for n in ("bundle.json", "expected_counts.json"))
        self.assertEqual(hashes[0], committed, "committed synthetic files are out of date: re-run the generator")

    def test_every_resource_is_tagged_synthetic(self):
        untagged = [r["id"] for r in self.res
                    if not any(t.get("code") == TAG_CODE for t in r.get("meta", {}).get("tag", []))]
        self.assertEqual(untagged, [])

    def test_identifiers_cannot_be_mistaken_for_real_ones(self):
        for p in self.by_type["Patient"]:
            self.assertTrue(p["identifier"][0]["value"].startswith("TEST-PHN-"), p["id"])
        for o in self.by_type["Organization"]:
            self.assertTrue(o["identifier"][0]["value"].startswith("TESTFAC-"), o["id"])
        for pr in self.by_type["Practitioner"]:
            self.assertTrue(pr["identifier"][0]["value"].startswith("TESTPRV-"), pr["id"])
        for r in self.res:
            for i in r.get("identifier", []):
                self.assertIn("example.org/illustrative", i["system"])

    def test_every_adolescent_is_aged_10_to_19_at_the_visit(self):
        pats = {p["id"]: p for p in self.by_type["Patient"]}
        for e in self.by_type["Encounter"]:
            bd = datetime.date.fromisoformat(pats[e["subject"]["reference"].split("/")[1]]["birthDate"])
            v = datetime.date.fromisoformat(e["period"]["start"])
            age = v.year - bd.year - ((v.month, v.day) < (bd.month, bd.day))
            self.assertTrue(10 <= age <= 19, f"{e['id']}: age {age}")

    def test_references_resolve(self):
        ids = {f"{r['resourceType']}/{r['id']}" for r in self.res}

        def refs(node):
            if isinstance(node, dict):
                for k, v in node.items():
                    if k == "reference" and isinstance(v, str):
                        yield v
                    else:
                        yield from refs(v)
            elif isinstance(node, list):
                for v in node:
                    yield from refs(v)
        missing = {x for r in self.res for x in refs(r) if x not in ids}
        self.assertEqual(missing, set())

    def test_referrals_only_follow_positive_screenings(self):
        obs = {f"Observation/{o['id']}": o for o in self.by_type["Observation"]}
        for sr in self.by_type["ServiceRequest"]:
            o = obs[sr["reasonReference"][0]["reference"]]
            self.assertEqual(o["valueCodeableConcept"]["coding"][0]["code"], "positive")

    def test_expected_counts_match_an_independent_count_of_the_bundle(self):
        """Count the records in the bundle directly and compare with the stated expected counts."""
        orgs = {f"Organization/{o['id']}": o["identifier"][0]["value"] for o in self.by_type["Organization"]}
        obs = {o["encounter"]["reference"]: o for o in self.by_type["Observation"]}
        refs = {r["encounter"]["reference"] for r in self.by_type["ServiceRequest"]}
        got = defaultdict(Counter)
        for e in self.by_type["Encounter"]:
            k = f"{orgs[e['serviceProvider']['reference']]}|{e['period']['start'][:7].replace('-', '')}"
            got[k]["AMH_VISITS"] += 1
            o = obs.get(f"Encounter/{e['id']}")
            if o:
                got[k]["AMH_SCREENED"] += 1
                if o["valueCodeableConcept"]["coding"][0]["code"] == "positive":
                    got[k]["AMH_POSITIVE"] += 1
                    if f"Encounter/{e['id']}" in refs:
                        got[k]["AMH_REFERRED"] += 1
        names = ("AMH_VISITS", "AMH_SCREENED", "AMH_POSITIVE", "AMH_REFERRED")
        self.assertEqual({k: {n: v[n] for n in names} for k, v in got.items()}, self.expected)

    def test_the_three_validation_rules_hold_on_the_expected_counts(self):
        for k, c in self.expected.items():
            self.assertLessEqual(c["AMH_SCREENED"], c["AMH_VISITS"], k)
            self.assertLessEqual(c["AMH_POSITIVE"], c["AMH_SCREENED"], k)
            self.assertLessEqual(c["AMH_REFERRED"], c["AMH_POSITIVE"], k)

    def test_the_data_includes_a_zero_count(self):
        """Zero must be a valid, stored count (it is why the data elements store zero values)."""
        zeros = [(k, n) for k, c in self.expected.items() for n, v in c.items() if v == 0]
        self.assertTrue(zeros, "expected at least one zero count in the synthetic data")


if __name__ == "__main__":
    unittest.main()
