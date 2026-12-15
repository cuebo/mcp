# Cuebo MCP 商店 / Cuebo MCP Catalog

Cuebo 独立维护的远程 MCP 服务目录。App 从 [`index.json`](index.json) 读取商店列表；本仓库仅提供服务地址与展示元信息，不代理服务请求，也不保存用户凭据。

This is Cuebo's independently maintained remote MCP catalog. The app reads [`index.json`](index.json) for listings. This repository stores service addresses and display metadata only; it does not proxy requests or store user credentials.

## 收录条件 / Listing requirements

- 服务商公开提供固定 HTTPS 地址的 Streamable HTTP MCP 端点，或在用户设备的回环地址提供固定 HTTP 端点，并有官方文档可以核对。
- 每条记录提供稳定 `id`、`endpoint`、`websiteURL`、HTTPS 图片地址 `iconURL`、默认鉴权方式 `defaultAuthentication`（`none`、`token` 或 `oauth`）、目录修订号 `version`，以及 `zh-Hans` 和 `en` 的 `name`、`description`。图标建议使用可在 iOS 上显示的 PNG/JPEG。`version` 是目录记录的修订号，不代表服务商的产品版本。
- 描述应说明主要用途及鉴权要求。默认鉴权方式仅用于预选，可在 Agent 配置时切换。添加到商店会保存地址和展示元信息；每个 Agent 独立授权、读取工具列表并勾选要挂载的工具。
- 不收录需要自定义请求头或动态 URL 模板才能连接的端点。

- The provider must document a fixed HTTPS Streamable HTTP MCP endpoint, or a fixed HTTP endpoint on the user's loopback interface.
- Each entry needs a stable `id`, `endpoint`, `websiteURL`, HTTPS image `iconURL`, default auth mode `defaultAuthentication` (`none`, `token`, or `oauth`), catalog revision `version`, and both `zh-Hans` and `en` names and descriptions. Use an iOS-compatible PNG/JPEG icon. The catalog revision is not the provider's product version.
- Describe the main use and authentication requirements. The default auth mode preselects the Agent configuration picker and can be changed. Adding a service saves its address and metadata; each Agent authorizes separately and selects its tools.
- Endpoints requiring custom headers or URL templates are not listed.

Run `python3 scripts/validate.py` before publishing. Update the catalog revision when changing an existing entry. Verify endpoint and authentication instructions against the linked provider documentation. An uncredentialed HTTP response alone does not prove that authenticated tools work.

| Service | Provider documentation |
| --- | --- |
| Notion | [Notion MCP setup](https://developers.notion.com/guides/mcp/get-started-with-mcp) |
| Cloudflare | [Cloudflare MCP servers](https://developers.cloudflare.com/agents/model-context-protocol/cloudflare/servers-for-cloudflare/) |
| Sentry | [Sentry MCP](https://mcp.sentry.dev/) |
| Stripe | [Stripe MCP](https://docs.stripe.com/mcp) |
| Context7 | [Context7 MCP](https://github.com/upstash/context7) |
| GitHub | [Remote MCP server](https://github.com/github/github-mcp-server/blob/main/docs/host-integration.md) — use a personal access token |
| Linear | [Linear MCP](https://linear.app/docs/mcp) |
| Atlassian | [Atlassian MCP](https://support.atlassian.com/atlassian-ai-gateway/docs/get-started-with-the-atlassian-remote-mcp-server/) |
| Microsoft Learn | [Learn MCP](https://learn.microsoft.com/en-us/training/support/mcp) |
| Supabase | [Supabase MCP](https://supabase.com/docs/guides/ai-tools/mcp) |
| Hugging Face | [Hugging Face MCP](https://huggingface.co/docs/hub/agents-mcp) |
| Intercom US / EU | [Intercom MCP](https://developers.intercom.com/docs/guides/mcp) |
| GitLab.com | [GitLab MCP](https://docs.gitlab.com/user/model_context_protocol/mcp_server/) |
| PostHog | [PostHog MCP](https://posthog.com/docs/model-context-protocol/) |
| Surge | [Surge HTTP API and MCP](https://manual.nssurge.com/tools/http-api.html) — same-device address `127.0.0.1:6171`; requires Surge iOS 6.0+ and its MCP feature subscription; enable MCP, enter the HTTP API key, and edit the address if the port differs |
| nmBot | [nmBot MCP setup](https://github.com/nm-Team/nmbot-skills/blob/main/skills/nmbot-api/SKILL.md) — generate a Bearer token in the [nmBot panel](https://nmbot.nmnm.fun/) under Settings → MCP Configuration |
| Gmail | [Configure the Gmail MCP server](https://developers.google.com/workspace/gmail/api/guides/configure-mcp-server) — enable the Gmail MCP API and create a Web OAuth client for an AI agent with the Cuebo redirect URI `https://oauth.myservers.plus/mcp/callback` |

See [provider survey and compatibility gaps](RESEARCH-2026-12-05.md) for the review of domestic providers and services requiring a different authentication flow.
