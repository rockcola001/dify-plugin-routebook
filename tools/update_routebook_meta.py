from typing import Any

from utils.routebook_tool import RoutebookMcpTool, json_param


class UpdateRoutebookMetaTool(RoutebookMcpTool):
    mcp_tool_name = "update_routebook_meta"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        payload = json_param(tool_parameters, "payload_json", {})
        if not isinstance(payload, dict):
            raise ValueError("payload_json must be a JSON object")
        return payload
