import json
from collections.abc import Generator
from typing import Any

from dify_plugin import Tool
from dify_plugin.entities.tool import ToolInvokeMessage

from utils.routebook_client import RoutebookMcpError, call_mcp_tool


def compact_params(tool_parameters: dict[str, Any], allowed: list[str]) -> dict[str, Any]:
    result: dict[str, Any] = {}
    for key in allowed:
        value = tool_parameters.get(key)
        if value is None or value == "":
            continue
        result[key] = value
    return result


def json_param(tool_parameters: dict[str, Any], name: str, default: Any = None) -> Any:
    value = tool_parameters.get(name)
    if value is None or value == "":
        return default
    if not isinstance(value, str):
        return value
    try:
        return json.loads(value)
    except ValueError as exc:
        raise ValueError(f"{name} must be valid JSON") from exc


class RoutebookMcpTool(Tool):
    mcp_tool_name = ""

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        return {}

    def _invoke(self, tool_parameters: dict[str, Any]) -> Generator[ToolInvokeMessage]:
        try:
            arguments = self.build_arguments(tool_parameters)
            result = call_mcp_tool(
                url=self.runtime.credentials.get("routebook_mcp_url", ""),
                access_token=tool_parameters.get("accessToken") or tool_parameters.get("mcp_access_token", ""),
                tool_name=self.mcp_tool_name,
                arguments=arguments,
            )
        except (RoutebookMcpError, ValueError) as exc:
            yield self.create_text_message(str(exc))
            yield self.create_json_message({"ok": False, "message": str(exc)})
            return
        except Exception as exc:
            yield self.create_text_message(f"RouteBook tool failed: {exc}")
            yield self.create_json_message({"ok": False, "message": str(exc)})
            return

        if isinstance(result, dict) and result.get("ok") is False:
            yield self.create_text_message(result.get("message") or "RouteBook tool failed")
        yield self.create_json_message(result)
