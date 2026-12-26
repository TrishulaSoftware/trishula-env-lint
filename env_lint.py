#!/usr/bin/env python3
"""Trishula Env Lint: validate .env against .env.example without printing secret values."""

import argparse
import json
from pathlib import Path
from typing import Dict, List


def parse_env_keys(path: Path) -> Dict[str, bool]:
    """Return {key: is_non_empty} without exposing secret values."""
    keys: Dict[str, bool] = {}
    for raw in path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        k, v = line.split("=", 1)
        keys[k.strip()] = bool(v.strip())
    return keys


def lint_env(env_path: Path, example_path: Path) -> Dict[str, List[str]]:
    env_keys = parse_env_keys(env_path)
    req_keys = parse_env_keys(example_path)
    missing = sorted(k for k in req_keys if k not in env_keys)
    empty = sorted(k for k in req_keys if k in env_keys and not env_keys[k])
    extra = sorted(k for k in env_keys if k not in req_keys)
    return {"missing": missing, "empty": empty, "extra": extra}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate .env against .env.example safely.")
    parser.add_argument("--env", default=".env", help="Path to .env file")
    parser.add_argument("--example", default=".env.example", help="Path to .env.example file")
    args = parser.parse_args()
    report = lint_env(Path(args.env), Path(args.example))
    print(json.dumps(report, indent=2))
    return 1 if (report["missing"] or report["empty"]) else 0


if __name__ == "__main__":
    raise SystemExit(main())
