from typing import Any

from utils.routebook_tool import RoutebookMcpTool


class GetTravelPreferencesTool(RoutebookMcpTool):
    mcp_tool_name = "get_travel_preferences"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        return {}
