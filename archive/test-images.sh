set -u
base=/workspace/animation-skills/codex/skills
for n in low-poly vox anthropic dan-koe minimalistic-graphics kurzgesagt breakdown map-route minecraft ps2 roblox sims; do
  echo "Testing $n"
  timeout 90 python3 "$base/$n/build.py" "work/smoke/$n.json" --snap 2.6 > "work/$n.log" 2>&1 && echo "$n OK" || { echo "$n FAILED"; tail -c 550 "work/$n.log"; }
done
