# paper-reading-notes v0.3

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

- Python 依赖仅 markdown-it-py；MathJax 3.2.1 SVG 已随包分发（Apache-2.0），无需 Node 或 CDN。
- 支持标准 Markdown、表格、代码块、自定义可视化块和 LaTeX 数学公式；不支持任意 LaTeX 文档或需要外部加载的扩展。
- 只构建可信笔记；可视化块包含可执行 JS。CSP 限制网络请求，但不是不可信代码的完整沙箱。
- 未接入 Zotero、未创建远程仓库；这是独立实现，不是第三方 Fork。

## 四种阅读模式

| 模式 | 调用示例 |
|---|---|
| skim | `$paper-reading-notes 略读这篇论文` |
| deep | `$paper-reading-notes 精读这篇论文` |
| survey | `$paper-reading-notes 综述阅读，建立领域知识体系` |
| synthesis | `$paper-reading-notes 综合阅读这几篇论文，比较并整合` |

显式模式优先，否则自动根据任务选择。模式由 Agent 指令实现，不是 HTML 构建器的 CLI 参数。所有模式均生成 MD 与 HTML，保留个人内容。

## 数学公式

行内 `$...$` 或 `\(...\)`；独立公式用 `$$` 或 `\[`、`\]`（推荐分行）。构建器只在识别到数学公式时内嵌 MathJax SVG。打开 HTML 即可离线渲染。数学公式示例：

```bash
python scripts/build_html.py examples/math-demo.md
```

升级时用新版完整目录替换旧版 Skill 目录（勿覆盖单独存放的论文笔记），重启 Agent；已有 MD 可直接重新构建 HTML。

## v0.3 精读更新

原调用方式不变。精读按问题和证据组织，示例见 examples/artic-outline.md。更新后需要让 Agent 重新组织旧笔记，单独重建 HTML 不会改写正文。个人段落保持原样。
