from typing import Any

from utils.routebook_tool import RoutebookMcpTool, json_param


class SetTravelPreferencesTool(RoutebookMcpTool):
    mcp_tool_name = "set_travel_preferences"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        preferences = json_param(tool_parameters, "preferences_json", {})
        if not isinstance(preferences, dict):
            raise ValueError("preferences_json must be a JSON object")
        return {"preferences": preferences}
