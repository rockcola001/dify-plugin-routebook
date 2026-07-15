# RouteBook Dify Plugin

RouteBook tools for Dify Agents and Chatflows.

Configure the provider with your RouteBook MCP endpoint, then bind the hidden `accessToken` input to every tool's form parameter of the same name.

The plugin does not forward `accessToken` as a MCP tool argument. It reads the value inside the plugin runtime and sends it to the RouteBook MCP endpoint as:

```text
Authorization: Bearer <accessToken>
```

Recommended endpoint:

```text
https://trip.oetnn.cn/api/mcp/routebook
```

The plugin delegates all authorization and business rules to the RouteBook MCP server.
