#!/bin/sh
set -eu

root=$(CDPATH= cd "$(dirname "$0")/../.." && pwd)
cd "$root"

python=${PYTHON:-python3}
validator=skills/deep-research-circuit/scripts/validate_claims.py
manifest=examples/synthetic/claims.json
review=examples/synthetic/review.synthetic.json

printf '%s\n' 'Checking the fictional example:'
"$python" -B "$validator" check "$manifest" --review "$review"
printf '\n%s\n' 'Rendering the fictional report:'
"$python" -B "$validator" render "$manifest" --review "$review"
