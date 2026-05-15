# Codex Config

Codex CLI 設定細節

## 檔案對應

| 檔案 | 放置位置 | 說明 |
| ---- | ---- | ---- |
| `AGENTS.md` | `~/.codex/AGENTS.md` | 全域指引（對話風格、程式碼慣例、行為準則） |
| `config.example.toml` | 參考用 | `~/.codex/config.toml` 範例（含 MCP servers，密鑰已脫敏） |

## MCP 安裝

Codex 的 MCP servers 寫在 `~/.codex/config.toml` 的 `[mcp_servers.*]` 區塊，照 [`config.example.toml`](./config.example.toml) 補上 `<your-*>` 密鑰即可。
