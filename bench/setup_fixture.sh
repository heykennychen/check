#!/bin/sh
# Rebuild bench/fixture, the small git repo the Codex tasks run in, from bench/fixture_src.
# Fixed author, dates and message make the commit id match bench/FIXTURE_COMMIT on any machine.
set -e
cd "$(dirname "$0")"
if [ -e fixture ]; then
    echo "bench/fixture already exists; remove it first to rebuild." >&2
    exit 1
fi
cp -R fixture_src fixture
cd fixture
git init -q
git add -A
GIT_AUTHOR_NAME=bench GIT_AUTHOR_EMAIL=bench@localhost GIT_AUTHOR_DATE="1797465600 +0000" \
GIT_COMMITTER_NAME=bench GIT_COMMITTER_EMAIL=bench@localhost GIT_COMMITTER_DATE="1797465600 +0000" \
    git -c commit.gpgsign=false commit -q -m "Benchmark fixture"
got=$(git rev-parse HEAD)
want=$(cat ../FIXTURE_COMMIT)
if [ "$got" != "$want" ]; then
    echo "Fixture commit is $got, expected $want." >&2
    exit 1
fi
echo "bench/fixture ready at $got"
