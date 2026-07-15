from typing import Any

from utils.routebook_tool import RoutebookMcpTool, compact_params


class FetchXhsTool(RoutebookMcpTool):
    mcp_tool_name = "fetch_xhs"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        return compact_params(tool_parameters, ["input"])
