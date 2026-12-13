#!/usr/bin/env python3
"""Validate the hand-maintained Cuebo MCP catalog."""

import json
import re
from pathlib import Path
from urllib.parse import urlparse

catalog = json.loads((Path(__file__).resolve().parents[1] / "index.json").read_text())
assert catalog["schemaVersion"] == 1
assert isinstance(catalog["servers"], list) and len(catalog["servers"]) <= 500
seen_ids = set()
seen_endpoints = set()
for server in catalog["servers"]:
    assert set(server) == {"id", "name", "description", "localizations", "version", "endpoint", "websiteURL", "iconURL", "defaultAuthentication"}, server
    assert re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", server["id"]), server
    assert server["id"] not in seen_ids, server
    seen_ids.add(server["id"])
    assert re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", server["version"]), server
    for field in ("name", "description"):
        assert isinstance(server[field], str) and 0 < len(server[field]) <= 500, server
    assert set(server["localizations"]) == {"zh-Hans", "en"}, server
    for language in ("zh-Hans", "en"):
        translation = server["localizations"][language]
        assert set(translation) == {"name", "description"}, server
        assert all(isinstance(value, str) and value.strip() and len(value) <= 500 for value in translation.values()), server
    assert server["defaultAuthentication"] in {"none", "token", "oauth"}, server
    for field in ("endpoint", "websiteURL", "iconURL"):
        url = urlparse(server[field])
        allowed_schemes = {"http", "https"} if field == "endpoint" else {"https"}
        assert url.scheme in allowed_schemes and url.hostname and not url.username and not url.password and not url.fragment, server
        if field == "endpoint" and url.scheme == "http":
            assert url.hostname == "127.0.0.1", server
        assert len(server[field]) <= 2048, server
        if field == "iconURL":
            assert url.port in (None, 443), server
    assert "{" not in server["endpoint"] and "}" not in server["endpoint"], server
    assert server["endpoint"] not in seen_endpoints, server
    seen_endpoints.add(server["endpoint"])
print(f"Validated {len(seen_ids)} MCP services with zh-Hans and en metadata")
