#!/usr/bin/env python3
"""Normalize a Sublist3r result into an engine-tagged FQDN.

Offline pattern from the ZQM Computing cookbook series. Uses bundled sample
data only: no credentials, network calls, or upstream tool binaries.
"""
from __future__ import annotations

import json
import math
import re
from typing import Any

SAMPLE: Any = {"subdomain":"mail.example.test","engine":"google"}


def pattern(data: Any) -> dict:
    """Return a flat, JSON-serializable record from the sample input."""
    return {"fqdn": data.get("subdomain", ""), "engine": data.get("engine", "")}


if __name__ == "__main__":
    print(json.dumps(pattern(SAMPLE), indent=2, sort_keys=True))
