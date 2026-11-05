import subprocess
from pathlib import Path


INCLUDE_REMOTE_BRANCHES = True


def git(*args):
    result = subprocess.run(
        ["git", *args],
        capture_output=True,
        text=True,
        check=True,
    )
    return result.stdout.strip()


def get_branches():
    branches = []

    # Local branches
    output = git(
        "for-each-ref",
        "--format=%(refname:short)",
        "refs/heads/",
    )

    if output:
        branches.extend(output.splitlines())

    # Remote branches
    if INCLUDE_REMOTE_BRANCHES:
        output = git(
            "for-each-ref",
            "--format=%(refname:short)",
            "refs/remotes/origin/",
        )

        if output:
            for branch in output.splitlines():
                if branch != "origin/HEAD":
                    branches.append(branch)

    return sorted(set(branches))


def get_branch_size(branch):
    output = git(
        "ls-tree",
        "-r",
        "-l",
        "--full-tree",
        branch,
    )

    files = 0
    total_bytes = 0

    for line in output.splitlines():
        parts = line.split(maxsplit=4)

        if len(parts) == 5:
            size = int(parts[3])

            files += 1
            total_bytes += size

    return files, total_bytes


def main():
    # Verify this is a Git repository
    try:
        root = git("rev-parse", "--show-toplevel")
    except subprocess.CalledProcessError:
        print("Error: This is not a Git repository.")
        return

    branches = get_branches()

    if not branches:
        print("No branches found.")
        return

    results = []

    print(f"Repository: {Path(root)}")
    print(f"Branches:   {len(branches)}")
    print("\nAnalyzing branches...\n")

    for branch in branches:
        try:
            files, total_bytes = get_branch_size(branch)

            results.append({
                "branch": branch,
                "files": files,
                "mb": total_bytes / (1024 * 1024),
            })

        except subprocess.CalledProcessError:
            print(f"Skipping: {branch}")

    # Largest first
    results.sort(key=lambda x: x["mb"], reverse=True)

    print("\nGit Branch Size")
    print("=" * 65)
    print(f"{'Branch':<40} {'Files':>10} {'Size (MB)':>12}")
    print("-" * 65)

    for result in results:
        print(
            f"{result['branch']:<40} "
            f"{result['files']:>10,} "
            f"{result['mb']:>12.2f}"
        )

    print("=" * 65)


if __name__ == "__main__":
    main()