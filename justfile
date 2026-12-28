set default-list := true

# Run all available repository checks.
check: check-diff scan-secrets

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
