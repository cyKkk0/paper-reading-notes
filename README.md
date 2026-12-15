# paper-reading-notes

轻量级论文阅读 Skill：Markdown 主笔记 + 独立 HTML 阅读版，支持人工增删、个人思考、静态 SVG 和交互式解释组件。无需服务端或数据库。

## 安装

将本目录复制到 Codex 的 `~/.agents/skills/paper-reading-notes/` 或 Claude Code 的 `~/.claude/skills/paper-reading-notes/`（具体路径以客户端版本为准）。重启或刷新技能列表。也可直接把 `SKILL.md` 所在目录交给支持 Agent Skills 的工具。

```bash
python -m pip install -r requirements.txt
python scripts/build_html.py examples/rtt-demo.md
```

打开 `examples/rtt-demo.html` 查看滑块演示。阅读真实论文时，在 Agent 中输入“使用 paper-reading-notes 阅读这篇 PDF，生成笔记”。后续直接编辑 Markdown 或要求 Agent 增量修改，再重新构建 HTML。

## 输出

每篇论文一个目录，包含 `note.md`、`note.html`，可选本地图片。Markdown 是唯一正文源，HTML 不提供反向编辑。HTML 将 Markdown 本地图像内嵌，交互组件也必须内联资源。外部链接可供导航，但不保证离线访问。普通 Markdown 编辑器可能把交互组件显示为代码；围栏外的正文保留完整解释。

## 限制与安全

- Python 依赖仅 markdown-it-py；无需额外 JS 库。
- 当前支持标准 Markdown、表格、代码块和自定义可视化块；不内置 LaTeX 排版引擎。
- 只构建可信笔记；可视化块包含可执行 JS。CSP 限制网络请求，但不是不可信代码的完整沙箱。
- 未接入 Zotero。该 Skill 为独立实现。
