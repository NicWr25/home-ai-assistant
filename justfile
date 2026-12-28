set default-list := true

# Run all available repository checks.
check: check-diff

# Check staged and unstaged changes for whitespace errors and conflict markers.
check-diff:
    git diff --cached --check
    git diff --check
