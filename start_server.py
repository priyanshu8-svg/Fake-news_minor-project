"""
Quick server startup script
This will start the FastAPI server and verify it's working
"""
import uvicorn
import sys
import time
from threading import Thread
import requests

def check_server():
    """Check if server is responding"""
    max_attempts = 10
    for i in range(max_attempts):
        try:
            response = requests.get("http://127.0.0.1:8000/", timeout=2)
            if response.status_code == 200:
                print("\n" + "="*60)
                print("✓ SERVER IS RUNNING!")
                print("="*60)
                print("\n🌐 API Endpoints:")
                print("   • Root: http://127.0.0.1:8000/")
                print("   • Docs: http://127.0.0.1:8000/docs")
                print("   • Text Detection: http://127.0.0.1:8000/api/detect/text")
                print("   • Full Analysis: http://127.0.0.1:8000/api/detect/full")
                print("\n💡 Tip: Open http://127.0.0.1:8000/docs in your browser")
                print("   to test the API interactively!")
                print("\n" + "="*60)
                return True
        except:
            if i < max_attempts - 1:
                time.sleep(1)
            else:
                print("\n⚠️  Server started but not responding yet.")
                print("   It may still be initializing. Check http://127.0.0.1:8000/")
    return False

if __name__ == "__main__":
    print("="*60)
    print("  FAKE NEWS DETECTION API - SERVER STARTUP")
    print("="*60)
    print("\n🚀 Starting server...")
    print("   (Models will load on first use - server starts immediately)")
    print("\n⏳ Please wait...\n")
    
    # Start server in a way that allows checking
    try:
        # Start server
        config = uvicorn.Config(
            "main:app",
            host="0.0.0.0",
            port=8000,
            reload=True,
            log_level="info"
        )
        server = uvicorn.Server(config)
        
        # Start server in background thread
        server_thread = Thread(target=server.run, daemon=False)
        server_thread.start()
        
        # Wait a bit then check
        time.sleep(3)
        check_server()
        
        # Keep running
        print("\n📡 Server is running. Press CTRL+C to stop.\n")
        server_thread.join()
        
    except KeyboardInterrupt:
        print("\n\n🛑 Server stopped by user.")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Error starting server: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

