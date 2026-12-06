#!/bin/sh
# Start JupyterLab in the background (it outlives this terminal), show its start-up log, wait until it answers, then
# print where to open it. Already running: prints the address at once.
# usage: sh code/jupyter_up.sh [port] [extra frame origin ...]     (env NB_DIR: notebook folder, default $HOME)
# On a LogicPacks machine it uses the machine's own launcher: no token (only you reach the port, through LogicPacks)
# and a one-time private https link. Elsewhere: listens on 127.0.0.1 with Jupyter's token, prints the token URL.
set -u
port=${1:-8888}; [ $# -gt 0 ] && shift
dir=${NB_DIR:-$HOME}
log=${XDG_CACHE_HOME:-$HOME/.cache}/jupyter-lab-pack/jupyter-$port.log
mkdir -p "$(dirname "$log")"
up() { curl -fsS -o /dev/null --max-time 2 "http://127.0.0.1:$port/api/status" 2>/dev/null || curl -s -o /dev/null --max-time 2 -w '%{http_code}' "http://127.0.0.1:$port/api" 2>/dev/null | grep -q '^[2-4]'; }

if [ -x /lpm/web.sh ] && [ -d /lpm-run ]; then   # a LogicPacks machine
  if up; then echo "JupyterLab is already running on port $port."
  else
    echo "\$ jupyter lab --ip 0.0.0.0 --port $port   (log: ~/.cache/lpm-web/jupyter.log)"
    jlog=$HOME/.cache/lpm-web/jupyter.log; mkdir -p "$(dirname "$jlog")"; : >> "$jlog"
    tail -n 0 -F "$jlog" 2>/dev/null | sed -u -n 's/^\[\([IWE]\) [0-9-]* [0-9:.]* \([A-Za-z]*\)\] /  \1 \2 /p' &
    t=$!
    bash /lpm/web.sh start jupyter >/dev/null 2>&1; rc=$?
    sleep 0.3; kill $t 2>/dev/null
    [ $rc -eq 0 ] && up || { echo "fail: Jupyter did not start; see $jlog"; tail -5 "$jlog"; exit 1; }
  fi
  i=0; while [ ! -s /lpm-run/links/jupyter ] && [ $i -lt 20 ]; do sleep 0.25; i=$((i+1)); done
  echo "READY $(cat /lpm-run/links/jupyter 2>/dev/null || echo "open Jupyter from https://machines.techrealm.online/")"
  exit 0
fi

command -v jupyter >/dev/null 2>&1 && J="jupyter lab" || J="uvx --from jupyterlab jupyter lab"
if up; then
  echo "JupyterLab is already running on port $port."
  url=$(jupyter server list 2>/dev/null | grep -o "http://[^ ]*:$port/[^ ]*" | head -1)
  echo "READY ${url:-http://127.0.0.1:$port/lab}"; exit 0
fi
anc="'self'"; for o in "$@"; do anc="$anc $o"; done
cfg=$(dirname "$log")/frame.py   # only pages from these origins may show Jupyter in a frame (Jupyter default: 'self')
printf 'c.ServerApp.tornado_settings = {"headers": {"Content-Security-Policy": "frame-ancestors %s"}}\n' "$anc" > "$cfg"
echo "\$ $J --no-browser --ip 127.0.0.1 --port $port   (log: $log)"
: > "$log"
# shellcheck disable=SC2086
nohup $J --no-browser --ip 127.0.0.1 --port "$port" --ServerApp.root_dir="$dir" \
  --config="$cfg" >>"$log" 2>&1 &
tail -n +1 -F "$log" 2>/dev/null | sed -u -n 's/^\[\([IWE]\) [0-9-]* [0-9:.]* \([A-Za-z]*\)\] /  \1 \2 /p' &
t=$!
i=0; while ! up && [ $i -lt 360 ]; do sleep 0.25; i=$((i+1)); done
kill $t 2>/dev/null
up || { echo "fail: Jupyter did not answer in 90 s; see $log"; tail -5 "$log"; exit 1; }
url=$(grep -o "http://127.0.0.1:$port/lab?token=[0-9a-f]*" "$log" | head -1)
echo "READY ${url:-http://127.0.0.1:$port/lab}"
