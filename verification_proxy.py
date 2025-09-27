#!/usr/bin/env python3
"""
Verification Proxy Server
Handles fo-verify verification file requests and proxies everything else to Streamlit
"""

from flask import Flask, Response, request, redirect
import requests
import subprocess
import threading
import time
import os

app = Flask(__name__)

# Verification HTML content
VERIFICATION_HTML = """<!DOCTYPE html>
<html>
<head>
    <meta name="fo-verify" content="99cb66ec-da5e-4002-aa35-da7d789c5c43">
    <title>Website Verification</title>
</head>
<body>
    <h1>Website Verification</h1>
    <p>This page verifies ownership of this website.</p>
</body>
</html>"""

STREAMLIT_URL = "http://localhost:8501"

def start_streamlit():
    """Start Streamlit server in background"""
    print("Starting Streamlit server...")
    subprocess.Popen([
        "streamlit", "run", "app.py", 
        "--server.port", "8501",
        "--server.headless", "true",
        "--browser.gatherUsageStats", "false"
    ])

@app.route('/fo-verify_1759006979064.html')
def verification_file():
    """Serve verification file directly"""
    return Response(VERIFICATION_HTML, mimetype='text/html')

@app.route('/_stcore/stream')
def proxy_stream():
    """Handle Streamlit's SSE stream endpoint"""
    try:
        # Forward the streaming request to Streamlit
        target_url = f"{STREAMLIT_URL}/_stcore/stream"
        
        # Prepare headers for the request to Streamlit
        headers = {k: v for k, v in request.headers if k.lower() != 'host'}
        
        # Make the streaming request
        resp = requests.get(
            target_url,
            params=request.args,
            headers=headers,
            stream=True,
            timeout=None
        )
        
        # Return the streaming response
        def generate():
            try:
                for chunk in resp.iter_content(chunk_size=1024):
                    if chunk:
                        yield chunk
            except Exception as e:
                print(f"Stream error: {e}")
        
        return Response(
            generate(),
            status=resp.status_code,
            headers=dict(resp.headers),
            mimetype=resp.headers.get('content-type', 'text/plain')
        )
        
    except Exception as e:
        print(f"Stream proxy error: {e}")
        return Response("Stream error", status=500)

@app.route('/', defaults={'path': ''})
@app.route('/<path:path>')
def proxy_to_streamlit(path):
    """Proxy all other requests to Streamlit"""
    try:
        # Build the target URL
        target_url = f"{STREAMLIT_URL}/{path}"
        
        # Prepare headers for the request to Streamlit
        headers = {k: v for k, v in request.headers if k.lower() != 'host'}
        
        # Determine the HTTP method
        method = request.method
        
        # Forward the request to Streamlit with appropriate method
        if method == 'GET':
            resp = requests.get(
                target_url, 
                params=request.args,
                headers=headers,
                timeout=30
            )
        elif method == 'POST':
            resp = requests.post(
                target_url,
                params=request.args,
                headers=headers,
                data=request.get_data(),
                timeout=30
            )
        else:
            resp = requests.request(
                method,
                target_url,
                params=request.args,
                headers=headers,
                data=request.get_data(),
                timeout=30
            )
        
        # Return the response
        return Response(
            resp.content,
            status=resp.status_code,
            headers=dict(resp.headers)
        )
    except requests.exceptions.RequestException as e:
        print(f"Proxy error: {e}")
        return Response("Streamlit server not ready", status=503)

if __name__ == '__main__':
    # Start Streamlit in background
    start_streamlit()
    
    # Wait a moment for Streamlit to start
    time.sleep(3)
    
    # Start Flask proxy server
    print("Starting verification proxy server on port 5000...")
    app.run(host='0.0.0.0', port=5000, debug=False)