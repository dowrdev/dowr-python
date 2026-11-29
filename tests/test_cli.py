import pytest

import dowr
from dowr.cli import main


def test_version_constant() -> None:
    assert dowr.__version__ == "0.0.1"


def test_main_prints_version_and_homepage(capsys: pytest.CaptureFixture[str]) -> None:
    assert main([]) == 0
    out = capsys.readouterr().out
    assert "dowr 0.0.1" in out
    assert "https://dowr.dev" in out


def test_version_flag(capsys: pytest.CaptureFixture[str]) -> None:
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert capsys.readouterr().out.strip() == "dowr 0.0.1"
