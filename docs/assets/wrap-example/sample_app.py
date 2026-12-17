"""Serve the disposable clinic bundled with Flow 4.2.0 on loopback."""
from openadapt_flow.mockmed.fault_server import serve

if __name__ == "__main__":
    url, db, stop = serve(port=8765)
    try:
        print(f"Inspect {url}api/db after each save.")
        while True:
            command = input("Type reset to clear the sample, or quit to stop: ")
            if command == "quit":
                break
            if command == "reset":
                db.reset()
                print("Sample cleared.")
    finally:
        stop()
