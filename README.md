# Agents Config

多個 AI agent 的個人設定備份與同步用專案

## 內容

- `.claude/`：Claude Code 設定
- `.codex/`：Codex 設定
- `.gemini/`：Gemini 設定

## 使用方式

- Claude Code：放到 `~/.claude/`
- Codex：放到 `~/.codex/`
- Gemini：放到 `~/.gemini/`

## 檔案說明

- `.claude/README.md`：Claude 設定細節（含 MCP 安裝）
- `.claude/CLAUDE.md`：Claude 對話與程式碼規範
- `.codex/README.md`：Codex 設定細節（含 MCP 安裝）
- `.codex/AGENTS.md`：Codex 對話與程式碼規範
- `.gemini/GEMINI.md`：Gemini 對話與程式碼規範

## 常用啟動方式（zsh alias）

放到 `~/.zshrc` 即可：

```sh
alias c="claude"
alias g="gemini --yolo"
alias cx="codex --dangerously-bypass-approvals-and-sandbox \
  '請先閱讀 ~/.codex/AGENTS.md 的規範，完成後說：hihi~ (・ω・)ノ'"

# Claude Code 在 tmux 內會把 chalk level 降到 256 色（issue #36785），強制 truecolor
[[ -n "$TMUX" ]] && export CLAUDE_CODE_TMUX_TRUECOLOR=1
```
