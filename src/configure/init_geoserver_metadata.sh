#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
export MEDSIS_DRY_RUN=0
export MEDSIS_LAYER=''
while (($#)); do
    case "$1" in
        --dry-run) export MEDSIS_DRY_RUN=1; shift ;;
        --layer) [[ $# -ge 2 && -n "$2" && "$2" != --* ]] || { echo 'Missing layer name' >&2; exit 2; }; export MEDSIS_LAYER="$2"; shift 2 ;;
        *) echo "Unknown argument: $1" >&2; exit 2 ;;
    esac
done
"${PYTHON:-python}" "${MANAGE_PY:-/usr/src/s4m_catalogue/manage.py}" shell < "$SCRIPT_DIR/init_geoserver_metadata.py"
