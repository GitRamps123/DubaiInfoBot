#!/usr/bin/env python3
import os
import subprocess
import sys
import time
from pathlib import Path


def main():
    """Start all Dubai AI Agent services"""
    print("🚀 Starting Dubai Visitor AI Agent...")

    # Set environment
    os.environ['ENV'] = os.getenv('ENV', 'production')

    # Wait for database (if using external DB)
    db_url = os.getenv('DATABASE_URL')
    if db_url:
        print("⏳ Waiting for database...")
        # Add database connection check here
        time.sleep(5)

    try:
        # Start your custom server (adapt based on your setup)
        if Path('server.py').exists():
            print("🌐 Starting custom server...")
            subprocess.run(['python', 'server.py'], check=True)
        elif Path('app.py').exists():
            print("📱 Starting Streamlit app...")
            # Streamlit with proper Docker port binding
            subprocess.run([
                'streamlit', 'run', 'app.py', '--server.port', '8501',
                '--server.address', '0.0.0.0', '--server.enableCORS', 'false',
                '--server.enableXsrfProtection', 'false'
            ],
                           check=True)
        else:
            raise FileNotFoundError("No main app file found")

    except subprocess.CalledProcessError as e:
        print(f"❌ Service failed: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"❌ Startup error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
