#!/usr/bin/env bash
# Local Git demo. No remote or real server involved.
set -eu
work=$(mktemp -d)
echo "Inspect the retained demo at $work"
cd "$work"
git init -q -b main
git config user.name "Lab operator"
git config user.email demo@example.invalid
echo cache=64 > desired
cp desired nodeA
cp desired nodeB
git add desired
git commit -qm "Set baseline"
git switch -qc change
echo cache=96 > desired
git diff
git commit -qam "Change simulated cache setting"
git switch -q main
git merge -q --ff-only change
compare(){
  for n in nodeA nodeB; do
    if cmp -s desired "$n"; then echo "$n matches"; else echo "$n differs"; fi
  done
}
echo "Partial deployment"
cp desired nodeA
compare
cmp -s desired nodeA && ! cmp -s desired nodeB || exit 1
echo "Reverted in Git only"
git revert --no-edit HEAD
compare
if cmp -s desired nodeA; then exit 1; fi
cmp desired nodeB
echo "Reapplied baseline"
cp desired nodeA
cp desired nodeB
compare
cmp desired nodeA
cmp desired nodeB
git log --oneline -3
