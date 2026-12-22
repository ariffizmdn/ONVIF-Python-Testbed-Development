from importlib.metadata import version

import testbed


def test_package_version_matches_project_metadata():
    assert testbed.__version__ == version("modular-python-testbed")
