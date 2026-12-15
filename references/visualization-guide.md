# 可视化规范

在 Markdown 正文相关位置插入 `visualization` 围栏代码块，内部为可信 HTML 片段，可包含 SVG、style 和 script。围栏外保留标题、公式、假设与文字结论，使 Markdown 本身可独立阅读。构建器将该围栏渲染为交互卡片，而非代码展示。

- 静态图优先采用内联 SVG，使用 viewBox、可读标签、合理颜色对比。
- 动态图使用原生 input/button/output 和 JavaScript；使用 `document.currentScript.closest('.visualization')` 获取当前组件根元素，再在根内查询元素，避免全局 ID 冲突。
- 不使用 fetch、外部 CDN、远程脚本、外部字体、localStorage、eval 或网络通信。不读取用户文件。CSS 选择器限定在组件内，避免污染页面。
- 每个滑块应有标签、单位、取值范围和初始值；变化时更新数值及必要图形。提供可键盘操作的控件。
- 区分论文实测、理论推导、说明性模拟；注明参数、公式和简化假设。模拟不能伪装成论文数据。
- 检查量纲、边界条件、默认值及重复组件是否相互独立。
- 公式采用可读 Unicode 或 HTML/SVG 表达；当前构建器不自带 LaTeX 数学渲染引擎。不要依赖在线 MathJax。
- 参见 `examples/rtt-demo.md`。
