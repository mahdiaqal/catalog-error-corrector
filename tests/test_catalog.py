import hashlib
import json
import re
import sys
from itertools import combinations, product
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "fixtures/catalog.json").read_bytes()
PATH = "mahdiaqal/catalog-error-corrector/" + "a" * 40 + "/fixtures/catalog.json"
DIGEST = hashlib.sha256(SOURCE).hexdigest()
SIGNATURES = {"EMBER": "0000", "TIDE": "1111", "FERN": "2222"}


@pytest.fixture
def catalog(direct_deploy):
    contract = direct_deploy(str(ROOT / "contracts/CatalogErrorCorrector.py"), PATH, DIGEST)
    return contract, sys.modules[type(contract._instance).__module__]


def mock(vm, signatures=SIGNATURES, *, tampered=False):
    vm.clear_mocks()
    vm.mock_web(re.escape("https://raw.githubusercontent.com/" + PATH) + "$", {
        "method": "GET", "response": {"status": 200, "headers": {},
                                     "body": SOURCE + (b" " if tampered else b"")},
    })
    vm.mock_llm(".*CATALOG SIGNATURE EXTRACTION.*", json.dumps({"signatures": signatures}))


def test_exact_source_and_correction(catalog, direct_vm):
    contract, _ = catalog
    mock(direct_vm)
    assert contract.compile() == DIGEST
    assert direct_vm.run_validator()
    record = contract.get_catalog()
    assert record["source"].encode() == SOURCE
    assert record["minimum_distance"] == 4
    assert record["closest_pair"] == ["EMBER", "FERN"]
    assert contract.decode("10?0") == {"status": "CORRECTED", "entry": "EMBER",
                                      "nearest": ["EMBER"], "errors": 1, "erasures": 1}
    assert contract.decode("0011")["status"] == "TIED"
    assert contract.decode("10??")["status"] == "TIED"
    assert contract.decode("0120")["status"] == "OUTSIDE_BOUND"
    with direct_vm.expect_revert("Expected one symbol per field"):
        contract.decode("0030")


def test_validator_checks_changes_to_any_signature_or_evidence(catalog, direct_vm):
    contract, _ = catalog
    mock(direct_vm)
    contract.compile()
    mock(direct_vm, dict(reversed(list(SIGNATURES.items()))))
    assert direct_vm.run_validator()
    mock(direct_vm, {**SIGNATURES, "FERN": "2220"})
    assert not direct_vm.run_validator()
    mock(direct_vm, tampered=True)
    assert not direct_vm.run_validator()


@pytest.mark.parametrize(("value", "status"), [(None, "UNRESOLVED"), ("0000", "COLLISION")])
def test_catalogs_without_unique_signatures_withhold_recovery(catalog, direct_vm, value, status):
    contract, _ = catalog
    mock(direct_vm, {**SIGNATURES, "FERN": value})
    contract.compile()
    assert contract.decode("0000") == {"status": status}


def test_distance_bound_matches_all_small_error_and_erasure_balls(catalog):
    _, module = catalog
    words = ["".join(word) for word in product("01", repeat=3)]
    readings = ["".join(word) for word in product("01?", repeat=3)]
    for left, right in combinations(words, 2):
        signatures = {"LEFT": left, "RIGHT": right}
        minimum, _, _ = module.separation(signatures)
        for reading in readings:
            known = [i for i, value in enumerate(reading) if value != "?"]
            allowed = [name for name, word in signatures.items() if
                       2 * sum(word[i] != reading[i] for i in known) + 3 - len(known) < minimum]
            assert len(allowed) <= 1
            assert module.decode_signatures(signatures, minimum, reading)["entry"] == next(iter(allowed), None)
