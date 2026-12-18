#!/bin/sh
# Double-click in Finder or run from Terminal; no administrator access needed.
website_kit_dir=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd) || exit 1
/usr/bin/python3 "$website_kit_dir/scripts/install_website_agent.py" "$@"
website_install_result=$?
if [ -t 0 ]; then
  printf '\nZum Schließen Enter drücken ... '
  read -r website_install_reply
fi
exit "$website_install_result"
