"""Every part has its 3D model."""
import csv
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def rows(name):
    with open(os.path.join(ROOT, name), encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def test_every_part_has_a_model():
    assert [r["mpn"] for r in rows("selection.csv") if r["model_present"] != "yes"] == []


def test_a_listed_model_is_a_file():
    for r in rows("selection.csv"):
        assert os.path.isfile(os.path.join(ROOT, r["model_path"])), r["mpn"]
