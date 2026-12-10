#!/usr/bin/env bash
# Install the same verified mdPress build in CI, previews, Pages and releases.
set -euo pipefail

root=$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)
lock="$root/tools/mdpress.lock.json"
release="https://github.com/yeasy/mdPress/releases"
install_root="${RUNNER_TEMP:?RUNNER_TEMP is required}"
github_path="${GITHUB_PATH:?GITHUB_PATH is required}"
channel="${1:-locked}"

case "$(uname -s):$(uname -m)" in
    Linux:x86_64)  platform=linux_amd64 ;;
    Darwin:arm64) platform=darwin_arm64 ;;
    *) printf 'Unsupported mdPress installer platform: %s %s\n' "$(uname -s)" "$(uname -m)" >&2; exit 2 ;;
esac

curl_release() {
    curl --proto '=https' --proto-redir '=https' --fail --silent --show-error --location --retry 3 --max-time 120 "$@"
}

case "$channel" in
    locked)
        jq -e '
            (.version | type == "string" and test("^[0-9]+[.][0-9]+[.][0-9]+$")) and
            (.commit | type == "string" and test("^[a-f0-9]{40}$")) and
            (.sha256 | type == "object" and keys == ["darwin_arm64", "linux_amd64"] and
                       all(.[]; type == "string" and test("^[a-f0-9]{64}$")))
        ' "$lock" >/dev/null
        version=$(jq -r .version "$lock")
        commit=$(jq -r .commit "$lock")
        sha=$(jq -r --arg platform "$platform" '.sha256[$platform]' "$lock")
        ;;
    latest)
        # Only manually dispatched CI may opt in; never used by a publishing job.
        final=$(curl_release -o /dev/null -w '%{url_effective}' "$release/latest")
        if [[ ! "$final" =~ ^https://github[.]com/yeasy/[mM][dD][pP][rR][eE][sS][sS]/releases/tag/v([0-9]+[.][0-9]+[.][0-9]+)$ ]]; then
            printf 'Could not resolve the latest stable mdPress release.\n' >&2
            exit 1
        fi
        version="${BASH_REMATCH[1]}"
        commit=""
        ;;
    *) printf 'Usage: %s [locked|latest]\n' "$0" >&2; exit 2 ;;
esac

name="mdpress_${version}_${platform}.tar.gz"
work=$(mktemp -d "$install_root/mdpress.XXXXXX")
trap 'rm -rf -- "$work"' EXIT
base="$release/download/v$version"
if [[ "$channel" == latest ]]; then
    curl_release "$base/checksums.txt" -o "$work/checksums.txt"
    sha=$(awk -v name="$name" '$2 == name { print $1; n++ } END { if (n != 1) exit 1 }' "$work/checksums.txt")
    [[ "$sha" =~ ^[a-f0-9]{64}$ ]] || { printf 'Invalid mdPress archive checksum.\n' >&2; exit 1; }
fi
curl_release "$base/$name" -o "$work/$name"
(
    cd "$work"
    if command -v sha256sum >/dev/null; then
        printf '%s  %s\n' "$sha" "$name" | sha256sum -c -
    else
        printf '%s  %s\n' "$sha" "$name" | shasum -a 256 -c -
    fi
    tar -xzf "$name" mdpress
    ./mdpress version --json >info.json
    jq -e --arg version "$version" --arg commit "$commit" '
        .version == $version and ($commit == "" or .commit == $commit)
    ' info.json >/dev/null || { cat info.json >&2; exit 1; }
    install_dir="$install_root/mdpress-bin"
    mkdir -p "$install_dir"
    install -m 0755 mdpress "$install_dir/mdpress"
    printf '%s\n' "$install_dir" >> "$github_path"
    printf 'mdPress %s (%s %s)\n' "$version" "$channel" "$(jq -r .commit info.json)"
)
