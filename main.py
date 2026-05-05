from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse

app = FastAPI(title="DevOps Quest FastAPI Website")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>DevOps Quest</title>
        <style>
            body { font-family: Arial, sans-serif; background: #f4f7fb; color: #333; margin: 0; padding: 0; }
            .container { max-width: 720px; margin: 80px auto; padding: 24px; background: #fff; border-radius: 12px; box-shadow: 0 14px 30px rgba(20,40,80,.08); }
            h1 { color: #1070ca; }
            p { line-height: 1.7; }
            a { color: #1070ca; text-decoration: none; }
            .card { margin-top: 24px; padding: 18px; border: 1px solid #e1e7ef; border-radius: 10px; background: #f8fbff; }
            .card code { display: block; margin: 4px 0; padding: 12px; background: #eef6ff; border-radius: 8px; }
        </style>
    </head>
    <body>
        <div class="container">
            <h1>DevOps Quest FastAPI Website</h1>
            <p>Welcome! This website is served by FastAPI and can run on your Ubuntu VM.</p>
            <div class="card">
                <h2>API Endpoints</h2>
                <p>Try these paths:</p>
                <code>GET /</code>
                <code>GET /api/status</code>
            </div>
            <p>Open the API docs at <a href="/docs">/docs</a> or <a href="/redoc">/redoc</a>.</p>
        </div>
    </body>
    </html>
    """
    return HTMLResponse(content=html_content)

@app.get("/api/status", response_class=JSONResponse)
async def status():
    return {"status": "ok", "app": "DevOps Quest FastAPI Website", "version": "1.0.0"}
