"""Builds a small library with the shared build files of this repository.

Run with: uvx --python 3.14 --with-requirements tools/verify.py pytest -n auto tools
"""

import os
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).parents[1]
SHARED_FILES = [
    "global.json",
    "nuget.config",
    "Directory.Build.props",
    "Directory.Packages.props",
]
PROJECT   = '<Project Sdk="Microsoft.NET.Sdk">{items}</Project>\n'
CODE = """namespace Small;

public static class Counter
{
    public static int Next(int value)
    {
        int unused = 1;
        return value + 1;
    }
}
"""


@pytest.fixture
def library(tmp_path):
    path = tmp_path / "repo"
    path.mkdir()
    for name in SHARED_FILES:
        shutil.copy(ROOT / name, path)
    (path / "Small.csproj").write_text(PROJECT.format(items=""), "utf-8")
    (path / "Counter.cs").write_text(CODE, "utf-8")
    return path


def dotnet(folder, *args):
    return subprocess.run(
        ["dotnet", *args],
        cwd=folder,
        env=os.environ | {"DOTNET_CLI_UI_LANGUAGE": "en"},
        capture_output=True,
        encoding="utf-8",
        check=False,
    )


def test_warning_fails_every_release_build(library):
    for _ in range(2):
        result = dotnet(library, "build", "-c", "Release")
        assert result.returncode != 0
        assert "error CS0219" in result.stdout


def test_warning_is_shown_by_a_debug_build(library):
    result = dotnet(library, "build")
    assert result.returncode == 0, result.stdout
    assert "warning CS0219" in result.stdout
    assert list(library.glob("bin/**/net11.0/Small.dll"))


def test_warning_that_is_not_from_the_compiler(library):
    # Warnings from the markup of views are of this kind.
    target = '<Target Name="Warn" AfterTargets="Build"><Warning Code="TEST1" Text="Look" /></Target>'
    (library / "Small.csproj").write_text(PROJECT.format(items=target), "utf-8")
    (library / "Counter.cs").unlink()
    release = dotnet(library, "build", "-c", "Release")
    assert release.returncode != 0
    assert "error TEST1" in release.stdout
    debug = dotnet(library, "build")
    assert debug.returncode == 0, debug.stdout
    assert "warning TEST1" in debug.stdout


def test_version_in_a_project_file_fails(library):
    package = '<ItemGroup><PackageReference Include="Some.Package" Version="1.0.0" /></ItemGroup>'
    (library / "Small.csproj").write_text(PROJECT.format(items=package), "utf-8")
    result = dotnet(library, "build")
    assert result.returncode != 0
    assert "NU1008" in result.stdout


def test_package_sources_of_the_user_are_ignored(library):
    (library.parent / "nuget.config").write_text(
        """<configuration>
  <packageSources>
    <add key="other" value="https://other.example/v3/index.json" />
  </packageSources>
  <disabledPackageSources>
    <add key="nuget.org" value="true" />
  </disabledPackageSources>
</configuration>
""",
        "utf-8",
    )
    result = dotnet(library, "nuget", "list", "source", "--format", "Short")
    assert result.stdout.split() == ["E", "https://api.nuget.org/v3/index.json"]
