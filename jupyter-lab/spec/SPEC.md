# Start JupyterLab and get a working link

## Goal

JupyterLab running in the background on the machine you are on (a server, a container, a LogicPacks machine), and one
line `READY <link>` that opens it. Safe to run again: if it is already up you get the link at once.

## Steps

1. `sh code/jupyter_up.sh` (port 8888) or `sh code/jupyter_up.sh 8899`. It shows Jupyter's start-up log while it waits.
2. Open the link from the `READY` line. On a LogicPacks machine it is a one-time private https link (you stay signed in
   after); elsewhere it is `http://127.0.0.1:<port>/lab?token=...` (reach it through `ssh -L <port>:localhost:<port>`).
3. To show Jupyter inside your own page, pass the page's origin: `sh code/jupyter_up.sh 8888 https://example.com`.
   Jupyter's default `frame-ancestors 'self'` makes browsers draw an empty frame otherwise.
4. Stop it: `pkill -f 'jupyter-lab|jupyter lab'`.

## Edge cases

- No Jupyter installed: the script runs it with `uvx --from jupyterlab` (first run downloads it, about a minute).
- Port taken by something else: pick another port; the readiness check is `/api/status` on that port.
- The terminal closing does not stop Jupyter (nohup, background); the log is in `~/.cache/jupyter-lab-pack/`.
- A server started earlier without the frame header keeps it until restarted.

## Don'ts

- Don't start Jupyter with `--ip 0.0.0.0` and no token on a machine others can reach. This pack only does that on a
  LogicPacks machine, where the port is reachable by its owner alone, through LogicPacks.
- Don't put the token URL in shared logs or chats; it is a password.

## Routes (free first)

1. `background`: `code/jupyter_up.sh` (sh + curl; Jupyter or uvx).
