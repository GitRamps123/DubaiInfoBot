"""
Flask server for Dubai AI Agent landing page.
Runs on port 5001, accessed via Caddy reverse proxy on port 5000.
"""

from flask import Flask, send_from_directory

app = Flask(__name__, static_folder=None)

@app.route('/')
def landing_page():
    """Serve the main landing page"""
    return send_from_directory('static', 'index.html')

@app.route('/assets/<path:filename>')
def serve_landing_assets(filename):
    """Serve CSS, JS for landing page"""
    return send_from_directory('static', filename)

if __name__ == '__main__':
    print("🌐 Starting Flask landing page server on port 5001...")
    app.run(host='0.0.0.0', port=5001, debug=False, threaded=True)
