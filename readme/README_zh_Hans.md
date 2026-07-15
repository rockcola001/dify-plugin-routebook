# AI自驾喵路书 Dify 插件

这个插件把 Dify Agent/Chatflow 的工具调用转发到 AI自驾喵 RouteBook MCP 服务。

Provider 里配置 RouteBook MCP endpoint，然后把后端传入 Dify 的隐藏输入变量 `accessToken` 绑定到每个工具同名的表单参数。

插件不会把 `accessToken` 当成 MCP tool 参数转发。它会在插件运行时读取这个值，并以 HTTP header 发给 RouteBook MCP：

```text
Authorization: Bearer <accessToken>
```

推荐 endpoint：

```text
https://trip.oetnn.cn/api/mcp/routebook
```

插件不直接访问数据库，鉴权、权限隔离、审计和业务校验都由现有 RouteBook MCP 服务处理。
