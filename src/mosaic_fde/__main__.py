from __future__ import annotations

import argparse

import uvicorn

from mosaic_fde import NOTICE


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", type=int, default=8774)
    args = parser.parse_args()
    print(f"{NOTICE} host={args.host} port={args.port}")
    uvicorn.run("mosaic_fde.api:create_app", factory=True, host=args.host, port=args.port)


if __name__ == "__main__":
    main()
