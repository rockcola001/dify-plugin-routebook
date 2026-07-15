from typing import Any

from utils.routebook_tool import RoutebookMcpTool, compact_params


class SearchPoiTool(RoutebookMcpTool):
    mcp_tool_name = "search_poi"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        return compact_params(tool_parameters, ["keyword", "city", "limit"])
