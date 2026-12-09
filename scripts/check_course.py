"""Check XML, XIncludes, references, image paths and finite-field tables.

Run from any directory: python scripts/check_course.py
This is not a formal verification of the mathematical proofs.
"""
from collections import Counter
from itertools import product
from pathlib import Path
import re

from lxml import etree

ROOT = Path(__file__).resolve().parents[1]
XML_ID = "{http://www.w3.org/XML/1998/namespace}id"


def polynomial(text):
    """Parse the nonnegative integer polynomials used in the small tables."""
    coefficients = {}
    for term in text.replace(" ", "").split("+"):
        match = re.fullmatch(r"(\d*)X(?:\^(\d+))?", term)
        if match:
            degree = int(match[2] or 1)
            coefficient = int(match[1] or 1)
        else:
            degree, coefficient = 0, int(term)
        coefficients[degree] = coefficients.get(degree, 0) + coefficient
    return tuple(coefficients.get(i, 0) for i in range(max(coefficients) + 1))


def main():
    for path in ROOT.rglob("*.ptx"):
        if "output" not in path.relative_to(ROOT).parts:
            etree.parse(str(path))
    document = etree.parse(str(ROOT / "source/main.ptx"))
    document.xinclude()
    ids = [e.get(XML_ID) for e in document.iter() if e.get(XML_ID)]
    duplicates = [name for name, count in Counter(ids).items() if count > 1]
    assert not duplicates, f"Duplicate IDs: {duplicates}"
    missing = [e.get("ref") for e in document.iter("xref") if e.get("ref") not in ids]
    assert not missing, f"Missing references: {missing}"
    publication = etree.parse(str(ROOT / "publication/publication.ptx"))
    external = publication.find("source/directories").get("external")
    for image in document.iter("image"):
        source = image.get("source")
        if source:
            assert (ROOT / "source" / external / source).is_file(), source
    tables = 0
    for table in document.iter("table"):
        match = re.fullmatch(r"tab-irred-f(\d+)-deg(\d+)", table.get(XML_ID, ""))
        if not match:
            continue
        prime, degree = map(int, match.groups())
        actual = [polynomial("".join(m.itertext())) for m in table.findall(".//cell/m")]
        assert len(actual) == len(set(actual)), f"Duplicate polynomial in {match[0]}"
        # In degrees 2 and 3, reducibility over a field is equivalent to a root.
        expected = {
            cs + (1,) for cs in product(range(prime), repeat=degree)
            if degree == 1 or all(
                sum(c * x**i for i, c in enumerate(cs + (1,))) % prime
                for x in range(prime)
            )
        }
        assert set(actual) == expected, f"Incorrect or incomplete table: {match[0]}"
        tables += 1
    assert tables == 8, f"Expected 8 tables, got {tables}"
    print(f"OK: XML and XIncludes; {len(ids)} unique IDs; all references and images; {tables} complete irreducibility tables.")


if __name__ == "__main__":
    main()
