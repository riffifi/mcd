#!/usr/bin/env bash
set -euo pipefail
: "${ANDROID_SERIAL:?Choose the test phone with ANDROID_SERIAL}"
adb -s "$ANDROID_SERIAL" shell dumpsys gfxinfo com.apegroup.mcdonaldsrussia |
  grep -E 'Total frames rendered:|Janky frames:|[0-9]+th percentile:|Number Missed Vsync:'
