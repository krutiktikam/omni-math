import subprocess
from pathlib import Path


def test_no_localhost_urls_in_tracked_python_files():
    repo_root = Path(__file__).resolve().parent.parent
    this_file = Path(__file__).resolve()

    result = subprocess.run(
        ["git", "ls-files", "*.py"],
        cwd=repo_root,
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"git ls-files failed: {result.stderr.strip()}"

    offenders = []
    for rel_path in result.stdout.splitlines():
        if not rel_path:
            continue
        file_path = (repo_root / rel_path).resolve()
        if file_path == this_file or not file_path.is_file():
            continue
        content = file_path.read_text(encoding="utf-8", errors="replace")
        for line_no, line in enumerate(content.splitlines(), start=1):
            if "://localhost" in line:
                offenders.append(f"{rel_path}:{line_no}")

    assert not offenders, "Found ://localhost URLs:\n" + "\n".join(offenders)
