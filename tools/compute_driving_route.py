from typing import Any

from utils.routebook_tool import RoutebookMcpTool, json_param


class ComputeDrivingRouteTool(RoutebookMcpTool):
    mcp_tool_name = "compute_driving_route"

    def build_arguments(self, tool_parameters: dict[str, Any]) -> dict[str, Any]:
        args: dict[str, Any] = {"points": json_param(tool_parameters, "points_json", [])}
        if tool_parameters.get("simplified") not in (None, ""):
            args["simplified"] = tool_parameters["simplified"]
        return args
