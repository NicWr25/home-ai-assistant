set default-list := true

# Run all available repository checks.
check: check-diff scan-secrets check-docs test-ci

# Check staged and unstaged changes for whitespace errors and conflict markers.
check-diff:
    git diff --cached --check
    git diff --check

# Scan staged changes using the same hook as git commit.
scan-secrets:
    .githooks/pre-commit

# Scan the history reachable from all local Git refs.
scan-secrets-history:
    gitleaks git --log-opts="--all" --redact=100 --no-banner

# Verify the exact tool versions used in CI.
check-tools:
    test "$(just --version)" = "just 1.60.0"
    test "$(gitleaks version)" = "8.30.1"
    test "$(python3 --version)" = "Python 3.13.5"

# Print the checks selected by a pull request.
[positional-arguments]
changes base head="HEAD":
    @python3 scripts/changes.py "$1" "$2"

# Scan all PR commits and check the complete diff from the merge base.
[positional-arguments]
check-pr base head="HEAD":
    @base=$(git rev-parse --verify --end-of-options "$1^{commit}") && head=$(git rev-parse --verify --end-of-options "$2^{commit}") && gitleaks git --log-opts="$base..$head" --redact=100 --no-banner
    git diff --check --end-of-options "$1...$2" --

# Validate Markdown and repository links.
check-docs:
    python3 scripts/check_docs.py

# Test selective CI decisions and documentation checks.
test-ci:
    python3 -B -m unittest discover -s tests -p 'test_ci.py'
