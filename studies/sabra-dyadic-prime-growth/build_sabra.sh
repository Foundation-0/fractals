#!/usr/bin/env bash
set -euo pipefail

abc_repo="$(cd "${1:?usage: bash build_sabra.sh <abc-lean checkout>}" && pwd)"
here="$(cd "$(dirname "$0")" && pwd)"
abc_commit=6b1a33c1a32933e35fb9584b09ac00f74f4eea16
companion_commit=d9c06cf0ed2b203d11c71588fc41b3b15f3ef622

if [[ "$(git -C "$abc_repo" rev-parse HEAD)" != "$abc_commit" ]]; then
    echo "Expected abc-lean at $abc_commit" >&2
    exit 1
fi

build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
for module in AbcSharp70 Erdos977OrderClass; do
    gh api "repos/Foundation-0/math0/contents/studies/abc-curvature-rigidity/lean/$module.lean?ref=$companion_commit" \
        --jq .content | base64 --decode > "$build/$module.lean"
done

# The generic order lemmas precede the specializations. Import the sharper
# abc module in their place to avoid conflicting copies of WittVanishing.
sed -e 's/^import Theorems.Abc$/import AbcSharp70/' \
    -e '/Specializations to the compiled rational abc theorem/,$ d' \
    "$build/Erdos977OrderClass.lean" > "$build/OrderPrefix.lean"
printf '\nend\nend Erdos977\n' >> "$build/OrderPrefix.lean"
cp "$here/SabraPrime.lean" "$build/"

cd "$abc_repo"
flock "${SABRA_LEAN_LOCK:-/tmp/sabra-prime-lean.lock}" lake env bash -ec '
    export LEAN_PATH="$1:$LEAN_PATH"
    lean --version
    for module in AbcSharp70 OrderPrefix SabraPrime; do
        lean --root="$1" -o "$1/$module.olean" "$1/$module.lean"
    done
' bash "$build"
