"""
Flask server to serve static landing page and proxy to Streamlit app.
Routes:
- / -> Static landing page
- /assets/* -> Landing page static assets (CSS, JS)
- /static/* -> Proxy to Streamlit static assets
- /app/* -> Streamlit application proxy
"""

from flask import Flask, send_from_directory, request, Response
import subprocess
import threading
import time
import requests

app = Flask(__name__)

STREAMLIT_URL = 'http://localhost:8501'

# Serve static landing page
@app.route('/')
def landing_page():
    """Serve the main landing page"""
    return send_from_directory('static', 'index.html')

# Serve landing page static assets (CSS, JS)
@app.route('/assets/<path:filename>')
def serve_landing_assets(filename):
    """Serve CSS, JS, and other static files for landing page"""
    # Map /assets/css -> static/css, /assets/js -> static/js
    return send_from_directory('static', filename)

# Proxy Streamlit's static assets - handles both /static/* and requests from landing page
@app.route('/static/<path:path>')
def proxy_streamlit_static(path):
    """Proxy Streamlit's static assets (CSS, JS, fonts, media)
    
    This route handles absolute /static/* requests from Streamlit's JavaScript.
    The /app/<path:path> route handles relative ./static/* requests from HTML.
    """
    try:
        url = f"{STREAMLIT_URL}/static/{path}"
        print(f"Proxying static asset: /static/{path} -> {url}")
        resp = requests.get(url, stream=True, timeout=10)
        print(f"Static asset /static/{path} response: {resp.status_code}")
        
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for name, value in resp.raw.headers.items()
                   if name.lower() not in excluded_headers]
        
        return Response(resp.content, resp.status_code, headers)
    except Exception as e:
        print(f"Error loading Streamlit asset /static/{path}: {e}")
        return f"Error loading Streamlit asset: {str(e)}", 502

# Proxy to Streamlit app
@app.route('/app', defaults={'path': ''})
@app.route('/app/<path:path>')
def streamlit_proxy(path):
    """Proxy all /app/* requests to Streamlit"""
    try:
        # Build the target URL - map /app to Streamlit root
        # If path starts with 'static/', it's a static asset request from Streamlit's HTML
        if path and path.startswith('static/'):
            # Map /app/static/* to Streamlit's /static/*
            url = f"{STREAMLIT_URL}/{path}"
        else:
            url = f"{STREAMLIT_URL}/{path}" if path else STREAMLIT_URL
        print(f"Proxying /app/{path} -> {url}")
        
        # Forward the request
        resp = requests.request(
            method=request.method,
            url=url,
            headers={key: value for key, value in request.headers if key.lower() != 'host'},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False,
            params=dict(request.args),
            stream=True,
            timeout=30
        )
        
        print(f"/app/{path} response: {resp.status_code}")
        
        # Build response
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for name, value in resp.raw.headers.items()
                   if name.lower() not in excluded_headers]
        
        response = Response(resp.content, resp.status_code, headers)
        return response
    except Exception as e:
        print(f"Proxy error for /app/{path}: {e}")
        return f"Error connecting to Streamlit app: {str(e)}", 502

def start_streamlit():
    """Start Streamlit app in background"""
    time.sleep(2)  # Wait for Flask to start
    
    # Start Streamlit on port 8501
    subprocess.run([
        'streamlit', 'run', 'app.py',
        '--server.port', '8501',
        '--server.address', '0.0.0.0',
        '--server.headless', 'true',
        '--server.baseUrlPath', ''
    ])

if __name__ == '__main__':
    # Start Streamlit in a separate thread
    streamlit_thread = threading.Thread(target=start_streamlit, daemon=True)
    streamlit_thread.start()
    
    # Start Flask on port 5000
    print("🚀 Starting Dubai AI Agent server...")
    print("📍 Landing page: http://0.0.0.0:5000")
    print("🤖 Streamlit app: http://0.0.0.0:5000/app")
    
    app.run(host='0.0.0.0', port=5000, debug=False, threaded=True)
