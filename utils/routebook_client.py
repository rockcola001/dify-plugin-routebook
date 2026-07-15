import json
from typing import Any
from uuid import uuid4

import requests


class RoutebookMcpError(Exception):
    pass


def normalize_mcp_url(url: str) -> str:
    value = (url or "").strip().rstrip("/")
    if not value:
        raise RoutebookMcpError("routebook_mcp_url is required")
    if value.endswith("/api/mcp/routebook"):
        return value
    if value.startswith("http://") or value.startswith("https://"):
        return f"{value}/api/mcp/routebook"
    raise RoutebookMcpError("routebook_mcp_url must start with http:// or https://")


def _post_json(url: str, body: dict[str, Any], headers: dict[str, str], timeout: int) -> dict[str, Any]:
    response = requests.post(url, headers=headers, json=body, timeout=timeout)
    if response.status_code < 200 or response.status_code >= 300:
        raise RoutebookMcpError(f"MCP HTTP {response.status_code}: {response.text[:500]}")
    try:
        return response.json()
    except ValueError as exc:
        raise RoutebookMcpError("MCP response is not valid JSON") from exc


def validate_mcp_endpoint(url: str) -> None:
    endpoint = normalize_mcp_url(url)
    body = {"jsonrpc": "2.0", "id": str(uuid4()), "method": "tools/list"}
    data = _post_json(endpoint, body, {"Content-Type": "application/json"}, timeout=15)
    if data.get("error"):
        raise RoutebookMcpError(data["error"].get("message") or "MCP tools/list failed")
    tools = data.get("result", {}).get("tools")
    if not isinstance(tools, list):
        raise RoutebookMcpError("MCP tools/list response missing result.tools")


def call_mcp_tool(
    url: str,
    access_token: str,
    tool_name: str,
    arguments: dict[str, Any],
    timeout: int = 60,
) -> Any:
    endpoint = normalize_mcp_url(url)
    token = (access_token or "").strip()
    if not token:
        raise RoutebookMcpError("accessToken is required")

    body = {
        "jsonrpc": "2.0",
        "id": str(uuid4()),
        "method": "tools/call",
        "params": {"name": tool_name, "arguments": arguments},
    }
    data = _post_json(
        endpoint,
        body,
        {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json",
        },
        timeout=timeout,
    )

    if data.get("error"):
        err = data["error"]
        raise RoutebookMcpError(err.get("message") or f"MCP error {err.get('code')}")

    result = data.get("result")
    if not isinstance(result, dict):
        raise RoutebookMcpError("MCP response missing result")

    content = result.get("content") or []
    if not content:
        return result
    text = content[0].get("text") if isinstance(content[0], dict) else None
    if not isinstance(text, str):
        return result
    try:
        return json.loads(text)
    except ValueError:
        return text
