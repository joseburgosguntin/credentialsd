#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")/../.."
cd "$(git rev-parse --show-toplevel)"
version=0.4.0
out="${1:-$PWD/rpm-sources}"
mkdir -p "$out"
out="$(cd "$out" && pwd)"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git archive --format=tar.gz --prefix="credentialsd-local-$version/" HEAD \
  > "$out/credentialsd-local-$version.tar.gz"
tar -xzf "$out/credentialsd-local-$version.tar.gz" -C "$tmp"
cd "$tmp/credentialsd-local-$version"
cargo vendor --locked --versioned-dirs cargo-vendor > "$tmp/cargo-config.txt"
tar -czf "$out/credentialsd-cargo-vendor-$version.tar.gz" cargo-vendor
echo "RPM sources written to $out"
