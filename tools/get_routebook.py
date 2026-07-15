from typing import Any

from utils.routebook_tool import RoutebookMcpTool, compact_params


class GetRoutebookTool(RoutebookMcpTool):
    mcp_tool_name = "get_routebook"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        return compact_params(tool_parameters, ["routebookId"])
