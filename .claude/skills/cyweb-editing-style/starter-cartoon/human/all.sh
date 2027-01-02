cd "$(dirname "$0")/.."; for n in ${@:-owner neph yia cy}; do (timeout 115 /tmp/cyweb-venv/bin/python human/build.py assets/people $n 2>&1 | grep -v Warn | tail -6) & done; wait
