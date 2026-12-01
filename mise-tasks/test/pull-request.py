#!/usr/bin/env python3
#MISE description="Unpack ProseStyle.zip and PullRequestStyle.zip and run the pull request cases on hakkiri"
#MISE depends=["build"]
#MISE tools = { python = "3.15.2" }
"""Run the PullRequestStyle rule cases and unpack both zips into test/pull-request/package."""

import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

PACKAGE = Path("test/pull-request/package")


def main() -> int:
    rules = subprocess.run(["hakkiri", "test", "--coverage", "PullRequestStyle/styles"])
    if rules.returncode != 0:
        return rules.returncode
    shutil.rmtree(PACKAGE, ignore_errors=True)
    for archive_name in ("ProseStyle.zip", "PullRequestStyle.zip"):
        with zipfile.ZipFile(archive_name) as archive:
            archive.extractall(PACKAGE)
    return subprocess.run(["hakkiri", "test", "package.test.yml"], cwd="test/pull-request").returncode


if __name__ == "__main__":
    sys.exit(main())
