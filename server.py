"""
Flask server to serve static landing page and proxy to Streamlit app.
Routes:
- / -> Static landing page
- /app/* -> Streamlit application
- /static/* -> Static assets (CSS, JS)
"""

from flask import Flask, send_from_directory, request, Response
import subprocess
import threading
import time
import os
import requests

app = Flask(__name__, static_folder='static')

STREAMLIT_URL = 'http://localhost:8501'

# Serve static landing page
@app.route('/')
def landing_page():
    """Serve the main landing page"""
    return send_from_directory('static', 'index.html')

# Serve static assets
@app.route('/static/<path:path>')
def serve_static(path):
    """Serve CSS, JS, and other static files"""
    return send_from_directory('static', path)

# Proxy to Streamlit app
@app.route('/app', defaults={'path': ''})
@app.route('/app/<path:path>')
def streamlit_proxy(path):
    """Proxy requests to Streamlit app"""
    try:
        # Build the target URL
        url = f"{STREAMLIT_URL}/{path}"
        
        # Forward the request
        resp = requests.request(
            method=request.method,
            url=url,
            headers={key: value for key, value in request.headers if key != 'Host'},
            data=request.get_data(),
            cookies=request.cookies,
            allow_redirects=False,
            params=dict(request.args)
        )
        
        # Build response
        excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
        headers = [(name, value) for name, value in resp.raw.headers.items()
                   if name.lower() not in excluded_headers]
        
        response = Response(resp.content, resp.status_code, headers)
        return response
    except Exception as e:
        return f"Error connecting to Streamlit app: {str(e)}", 502

def start_streamlit():
    """Start Streamlit app in background"""
    # Wait a bit for Flask to start
    time.sleep(2)
    
    # Start Streamlit on port 8501
    subprocess.run([
        'streamlit', 'run', 'app.py',
        '--server.port', '8501',
        '--server.address', '0.0.0.0',
        '--server.headless', 'true'
    ])

if __name__ == '__main__':
    # Start Streamlit in a separate thread
    streamlit_thread = threading.Thread(target=start_streamlit, daemon=True)
    streamlit_thread.start()
    
    # Start Flask on port 5000
    print("🚀 Starting Dubai AI Agent server...")
    print("📍 Landing page: http://0.0.0.0:5000")
    print("🤖 Streamlit app: http://0.0.0.0:5000/app")
    
    app.run(host='0.0.0.0', port=5000, debug=False)
