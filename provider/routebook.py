from typing import Any

from dify_plugin import ToolProvider
from dify_plugin.errors.tool import ToolProviderCredentialValidationError

from utils.routebook_client import validate_mcp_endpoint


class RoutebookProvider(ToolProvider):
    def _validate_credentials(self, credentials: dict[str, Any]) -> None:
        try:
            validate_mcp_endpoint(credentials.get("routebook_mcp_url", ""))
        except Exception as exc:
            raise ToolProviderCredentialValidationError(str(exc))
