#!/usr/bin/env bash
# Generated files (state/, reports/, docs/) live on their own branch, never on main.
#
#   data_branch.sh restore DEST          replace DEST's generated folders with the branch's
#                                        copy; prints base=<commit>, or base=none on a first run
#   data_branch.sh prepare WORK SEED BASE  work tree to publish from. First run: a new branch
#                                        seeded from SEED's folders. Later: a clone, which must
#                                        still be at BASE, the commit the collect job read
#   data_branch.sh push WORK             commit and push. Never forced
#
# Env: DATA_BRANCH (data), DATA_REMOTE (this repository), GIT_TOKEN (optional), GITHUB_RUN_ID.
set -euo pipefail

BRANCH=${DATA_BRANCH:-data}
REMOTE=${DATA_REMOTE:-${GITHUB_SERVER_URL:-}/${GITHUB_REPOSITORY:-}.git}
FOLDERS=(state reports docs)

if [[ -n ${GIT_TOKEN:-} ]]; then
  # In the environment, so the token is neither in an argument list nor in .git/config
  auth=$(printf 'x-access-token:%s' "$GIT_TOKEN" | base64 -w0)
  export GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=http.extraheader GIT_CONFIG_VALUE_0="AUTHORIZATION: basic $auth"
fi

die() { echo "data_branch: $*" >&2; exit 1; }

# Commit at the tip, or "none". A network or access error is fatal: taking it for
# "no branch yet" would restart from old state.
tip() {
  local out
  out=$(git ls-remote --heads "$REMOTE" "refs/heads/$BRANCH") || die "cannot read the remote"
  [[ -n $out ]] && echo "${out%%[[:space:]]*}" || echo none
}

clone() { git clone -q --depth 1 --single-branch --branch "$BRANCH" "$REMOTE" "$1"; }

copy_folders() {
  local f
  for f in "${FOLDERS[@]}"; do
    rm -rf "${2:?}/$f"
    if [[ -d $1/$f ]]; then cp -R "$1/$f" "$2/$f"; fi
  done
}

restore() {
  local dest=$1 base tmp
  base=$(tip)
  if [[ $base != none ]]; then
    tmp=$(mktemp -d)
    clone "$tmp/data"
    base=$(git -C "$tmp/data" rev-parse HEAD)
    mkdir -p "$dest"
    copy_folders "$tmp/data" "$dest"
    rm -rf "$tmp"
  fi
  echo "base=$base"
}

prepare() {
  local work=$1 seed=$2 base=$3 now
  [[ $base == none || $base =~ ^[0-9a-f]{40}$ ]] || die "bad base commit"
  now=$(tip)
  if [[ $now == none ]]; then
    [[ $base == none ]] || die "the $BRANCH branch is gone; restore it before the next run"
    git init -q -b "$BRANCH" "$work"
    git -C "$work" remote add origin "$REMOTE"
    copy_folders "$seed" "$work"
    find "$work" -name .gitkeep -delete
  else
    clone "$work"
    now=$(git -C "$work" rev-parse HEAD)
    # A re-run of this run may find its own commit; anything else means newer data
    if [[ $now != "$base" && $(run_of "$work") != "${GITHUB_RUN_ID:?}" ]]; then
      die "$BRANCH moved since this run read it; start a new run instead of re-running this one"
    fi
  fi
  git -C "$work" config user.name  "github-actions[bot]"
  git -C "$work" config user.email "github-actions[bot]@users.noreply.github.com"
  echo "reports/changes.md" >> "$work/.git/info/exclude"  # only for the tracker comment
  printf "docs/cve/\ndocs/malware.json\n" >> "$work/.git/info/exclude"  # rebuilt every run; Pages takes them from WORK
  if [[ $now == none ]]; then
    git -C "$work" add -A
    git -C "$work" commit -q --allow-empty -m "data: start from the files on the default branch"
  fi
}

run_of() { git -C "$1" log -1 --format='%(trailers:key=Pulse-Run,valueonly,separator=)'; }

push() {
  git -C "$1" add -A
  if git -C "$1" diff --cached --quiet; then
    echo "No new files to commit"
  else
    git -C "$1" commit -q -m "pulse: add report $(date -u '+%Y-%m-%d %H:%M UTC')" -m "Pulse-Run: ${GITHUB_RUN_ID:?}"
  fi
  git -C "$1" push -q origin "HEAD:refs/heads/$BRANCH"
}

cmd=${1:-}; shift || true
case "$cmd/$#" in
  restore/1|prepare/3|push/1) "$cmd" "$@" ;;
  *) die "usage: restore DEST | prepare WORK SEED BASE | push WORK" ;;
esac
