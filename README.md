# Cuebo MCP 商店 / Cuebo MCP Catalog

Cuebo 独立维护的远程 MCP 服务目录。App 从 [`index.json`](index.json) 读取商店列表；本仓库仅提供服务地址与展示元信息，不代理服务请求，也不保存用户凭据。

This is Cuebo's independently maintained remote MCP catalog. The app reads [`index.json`](index.json) for listings. This repository stores service addresses and display metadata only; it does not proxy requests or store user credentials.

## 收录条件 / Listing requirements

- 服务商公开提供固定 HTTPS 地址的 Streamable HTTP MCP 端点，并有官方文档可以核对。
- 每条记录提供稳定 `id`、`endpoint`、`websiteURL`、目录修订号 `version`，以及 `zh-Hans` 和 `en` 的 `name`、`description`。`version` 是目录记录的修订号，不代表服务商的产品版本。
- 描述应说明主要用途及鉴权要求。添加到商店仅保存地址；每个 Agent 独立授权、读取工具列表并勾选要挂载的工具。
- 不收录需要自定义请求头或动态 URL 模板才能连接的端点。

- The provider must document a fixed HTTPS Streamable HTTP MCP endpoint.
- Each entry needs a stable `id`, `endpoint`, `websiteURL`, catalog revision `version`, and both `zh-Hans` and `en` names and descriptions. The catalog revision is not the provider's product version.
- Describe the main use and authentication requirements. Adding a service saves its address; each Agent authorizes separately and selects its tools.
- Endpoints requiring custom headers or URL templates are not listed.

Run `python3 scripts/validate.py` before publishing. Update the catalog revision when changing an existing entry. Verify endpoint and authentication instructions against the linked provider documentation. An uncredentialed HTTP response alone does not prove that authenticated tools work.

| Service | Provider documentation |
| --- | --- |
| GitHub | [Remote GitHub MCP Server](https://github.com/github/github-mcp-server/blob/main/docs/remote-server.md) |
| Linear | [Linear MCP server](https://linear.app/docs/mcp) |
| Google Health Developer Docs | [Google Health Developer MCP server](https://developers.google.com/health/mcp) |
