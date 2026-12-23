#!/bin/bash
set -eu
export PYTHONPATH=".deps:${PYTHONPATH:-}"
python3 rebrand.py
python3 finish.py
python3 menu.py
python3 palette.py
python3 fonts.py
PYTHONPATH=.deps python3 assets.py
python3 navigation.py
python3 secondary.py
python3 polish.py
python3 service-art.py
python3 header.py
python3 rewards.py
python3 appearance.py
bash ui.sh
python3 launch.py
python3 launch-check.py
bash build.sh
python3 verify.py
bash review-images.sh
