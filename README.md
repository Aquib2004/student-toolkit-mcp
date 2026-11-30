# omencp

A plain, simple MCP server for testing MCP tools locally and on Render.

## Run locally

```powershell
.venv\Scripts\Activate.ps1
python src\student_toolkit\server.py
```

The server will block on stdio. That is expected — it waits for an MCP client to connect.

## Deploy on Render

1. Push this repo to GitHub.
2. In Render, create a new **Web Service** from the repository.
3. Select the **Free** compute plan.
4. Build command: `pip install -r requirements.txt`
5. Start command: `python src\student_toolkit\server.py --transport streamable-http --host 0.0.0.0 --port 10000`
   (Render injects the port via the `$PORT` environment variable; we will wire that up in the deployment phase.)
