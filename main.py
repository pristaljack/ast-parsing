import json
from concurrency.multithread import analyze_multiple_files
from concurrency.multithread import collect_files_from_paths

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Multilingual SAST Platform")
    subparsers = parser.add_subparsers(dest="command")

    serve_parser = subparsers.add_parser("serve", help="Start web server")
    serve_parser.add_argument("--host", default="127.0.0.1", help="Host to bind to")
    serve_parser.add_argument("--port", type=int, default=8000, help="Port to bind to")

    scan_parser = subparsers.add_parser("scan", help="Analyze file(s) automatically")

    args = parser.parse_args()

    if args.command == "serve":
        import uvicorn
        print(f"🚀 Starting Multilingual SAST Platform at http://{args.host}:{args.port}")
        uvicorn.run("app:app", host=args.host, port=args.port, reload=True)
    else:
        # Auto-scan logic — supports both files and directories
        files_to_analyze = [
            r"//C:",  # directory or file path
        ]

        all_files = collect_files_from_paths(files_to_analyze)

        if not all_files:
            print("No valid source files found to analyze.")
        else:
            print(f"Found {len(all_files)} files to analyze...")
            output = analyze_multiple_files(all_files, max_threads=4)
            print(json.dumps(output, indent=2))