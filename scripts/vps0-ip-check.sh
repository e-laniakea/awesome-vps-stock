#!/usr/bin/env bash
set -euo pipefail

# VPS0.cc IP / Domain / ASN Purity Checker (zero local dependencies beyond curl)
# Usage:
#   curl vps0.cc/ip                     # fastest: no bash required
#   bash <(curl -sL vps0.cc/ip.sh)      # check current exit IP
#   bash <(curl -sL vps0.cc/ip.sh) 1.1.1.1 --md

TARGET=""
FMT="text"
EXTRA=""

for arg in "$@"; do
  case "$arg" in
    --md|--markdown) FMT="md" ;;
    --json) FMT="json" ;;
    --plain|--no-color) EXTRA="&plain=1" ;;
    -h|--help)
      printf 'Usage: curl vps0.cc/ip[/IP|domain|ASN][?md=1|json=1|plain=1]\n'
      printf '   or: bash <(curl -sL vps0.cc/ip.sh) [IP|domain|ASN] [--md|--json|--plain]\n'
      exit 0
      ;;
    *)
      if [ -z "$TARGET" ]; then
        TARGET="$arg"
      fi
      ;;
  esac
done

if [ -n "$TARGET" ]; then
  URL="https://vps0.cc/ip/${TARGET}?format=${FMT}${EXTRA}"
else
  URL="https://vps0.cc/ip?format=${FMT}${EXTRA}"
fi

exec curl -fsSL -A "vps0-ip-cli/1.3" "$URL"
