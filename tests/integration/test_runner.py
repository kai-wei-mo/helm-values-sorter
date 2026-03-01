from pathlib import Path
from shutil import copytree

from click.testing import CliRunner

from helm_values_sorter.cli import main
from helm_values_sorter.yaml_loader import load_yaml

BASE = Path(__file__).parent


def test_changes_not_required(tmp_path: Path, monkeypatch):
    fixture_dir = BASE / "test_changes_not_required"
    copytree(fixture_dir, tmp_path, dirs_exist_ok=True)

    monkeypatch.chdir(tmp_path)

    runner = CliRunner()
    result = runner.invoke(main, [], catch_exceptions=False)

    assert result.exit_code == 0
    assert "No changes needed." in result.output

    generated = list(tmp_path.glob("values-*.yaml"))
    assert generated == []


def test_changes_required(tmp_path: Path, monkeypatch):
    fixture_dir = BASE / "test_changes_required"
    copytree(fixture_dir, tmp_path, dirs_exist_ok=True)

    monkeypatch.chdir(tmp_path)

    runner = CliRunner()
    result = runner.invoke(main, [], catch_exceptions=False)

    assert result.exit_code == 0

    generated = list(tmp_path.glob("values-*.yaml"))
    assert len(generated) == 1

    generated_yaml = load_yaml(generated[0])
    expected_yaml = load_yaml(tmp_path / "expected.yaml")

    assert generated_yaml == expected_yaml


def test_default_file_missing(tmp_path: Path, monkeypatch):
    fixture_dir = BASE / "test_default_file_missing"
    copytree(fixture_dir, tmp_path, dirs_exist_ok=True)

    monkeypatch.chdir(tmp_path)

    runner = CliRunner()
    result = runner.invoke(main, [], catch_exceptions=False)

    assert result.exit_code == 1
    assert "Error:" in result.output
    assert result.output.strip().endswith("default.yaml does not exist")


def test_values_file_missing(tmp_path: Path, monkeypatch):
    fixture_dir = BASE / "test_values_file_missing"
    copytree(fixture_dir, tmp_path, dirs_exist_ok=True)

    monkeypatch.chdir(tmp_path)

    runner = CliRunner()
    result = runner.invoke(main, [], catch_exceptions=False)

    assert result.exit_code == 1
    assert "Error:" in result.output
    assert result.output.strip().endswith("values.yaml does not exist")
