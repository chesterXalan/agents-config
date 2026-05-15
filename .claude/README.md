# Claude Config

Claude Code 設定細節

## 檔案對應

| 檔案 | 放置位置 | 說明 |
| ---- | ---- | ---- |
| `CLAUDE.md` | `~/.claude/CLAUDE.md` | 全域指引（對話風格、程式碼慣例、行為準則） |
| `settings.json` | `~/.claude/settings.json` | 偏好設定、plugins 清單、hooks |
| `claude-powerline.json` | `~/.claude/claude-powerline.json` | statusline 主題和佈局 |
| `hooks/notification.py` | `~/.claude/hooks/notification.py` | 等待輸入時的通知 hook |
| `mcp-servers.example.json` | 參考用 | MCP servers 設定範例（密鑰已脫敏） |

## MCP 安裝

Claude Code 的 MCP servers 儲存在 `~/.claude.json` 的 `mcpServers` 欄位，可用 CLI 新增：

```bash
# 例：加入 gitea MCP（記得換成自己的 token）
claude mcp add gitea -e GITEA_HOST=https://git.example.com -e GITEA_ACCESS_TOKEN=xxx -- \
  docker run -i --rm -e GITEA_HOST -e GITEA_ACCESS_TOKEN docker.gitea.com/gitea-mcp-server

# 列出 / 移除
claude mcp list
claude mcp remove gitea
```

完整伺服器清單和啟動參數見 [`mcp-servers.example.json`](./mcp-servers.example.json)，將其中的 `<your-*>` 換成實際密鑰即可。

### 本地建置 MCP

有些 MCP server 需要自己 clone source code 編譯，路徑指向本機建置產物：

| MCP | Source | 備註 |
| ---- | ---- | ---- |
| `mattermost` | [`JasonWang1124/mattermost-plugin-agents`](https://github.com/JasonWang1124/mattermost-plugin-agents)（private） | 個人 fork + 客製化修改，`make mcp-server` 後二進位在 `bin/mattermost-mcp-server`，直接指向該路徑 |
| `openai-gpt-image` | [`SureScaleAI/openai-gpt-image-mcp`](https://github.com/SureScaleAI/openai-gpt-image-mcp) | clone 後 `pnpm build`，指向 `dist/index.js` |
| `mcp-youtube-transcribe` | [`chesterXalan/MCP-YouTube-Transcribe`](https://github.com/chesterXalan/MCP-YouTube-Transcribe) | clone 後跑 `run_server.sh`（內含 venv 與依賴安裝） |

## 外部插件

| 插件 | 說明 |
| ---- | ---- |
| [claude-powerline](https://github.com/Owloops/claude-powerline) | 自訂 statusline，設定檔為 `claude-powerline.json` |

## 外部 Skills

放置於 `~/.claude/skills/`，需手動 clone 安裝。

| Skill | 說明 |
| ---- | ---- |
| [huashu-design](https://github.com/alchaincyf/huashu-design) | 花叔 Design — 用 HTML 做高保真原型、交互 Demo、幻燈片、動畫 |
