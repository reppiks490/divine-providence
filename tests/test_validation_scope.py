import json

import pytest

from divine_providence import validate


@pytest.fixture
def provenance(tmp_path, monkeypatch):
    directory = tmp_path / "provenance"
    directory.mkdir()
    monkeypatch.setattr(validate.registry, "repo_root", lambda: tmp_path)
    monkeypatch.setattr(validate.registry, "SYSTEMS", {"alpha": None, "beta": None})
    monkeypatch.setattr(validate.connections, "check_all", lambda: {"ok": True})
    monkeypatch.setattr(validate, "compile_check", lambda _: {"ok": True})
    def suite(_):
        return dict(passed=True, counts={"passed": 1}, seconds=0, timed_out=False,
                    returncode=0, cleanup_error=None, stdout_tail="", stderr_tail="")
    monkeypatch.setattr(validate.runner, "run_system_tests", suite)
    return directory


def test_subset_preserves_last_full_report(provenance):
    canonical = provenance / "validation_report.json"
    canonical.write_bytes(b"retained full validation")
    assert validate.main(["--systems", "beta"]) == 0
    assert canonical.read_bytes() == b"retained full validation"
    partial = json.loads((provenance / "validation_report.partial.json").read_text())
    assert partial["scope"] == {"full_build": False, "requested": ["beta"], "omitted": ["alpha"]}


@pytest.mark.parametrize("args", [[], ["--systems", "beta", "alpha"]])
def test_all_registered_systems_produce_full_evidence(provenance, args):
    assert validate.main(args) == 0
    report = json.loads((provenance / "validation_report.json").read_text())
    assert report["scope"] == {"full_build": True, "requested": ["alpha", "beta"], "omitted": []}
    assert set(report["systems"]) == {"alpha", "beta"}


@pytest.mark.parametrize("args", [["--systems"], ["--systems", "unknown"], ["--systems", "beta", "beta"]])
def test_invalid_selection_writes_no_receipt(provenance, args):
    with pytest.raises(SystemExit) as exc:
        validate.main(args)
    assert exc.value.code == 2
    assert list(provenance.iterdir()) == []
