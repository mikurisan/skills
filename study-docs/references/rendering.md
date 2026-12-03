# 构建与版式

## 构建一套新讲义

将 [course-template](../assets/course-template/) 完整复制到目标项目. 保留模板, 样式, 脚本, KaTeX 及其字体的相对路径. 构建端需要 Python 3.10 以上和 Node.js.

```bash
cd /path/to/course-template
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-build.txt
.venv/bin/python build.py
```

打开 `site/index.html`. 把 `site/` 整体交付, 可以从 `file://` 打开, 也可以部署到任意静态站点目录. 阅读端只使用浏览器, 不用 Python, Node.js 或服务器. 反复构建时, 给 `--output` 一个新的空目录, 避免旧章节残留. 模板目录也可通过 `build.py --project /path/to/your/course` 给其他课程构建.

| 配置 | 写法 |
| --- | --- |
| 课程 | `id` 为该课程独有的浏览器进度键. 填 `title`, `description`, `intro`, `reading_hint`. 可选 `short_title`, `site_title`, `home_meta`, `footer`, `edition`, `units_intro` (目录引导语). |
| 章节 | 在 `chapters` 按教学顺序列 `id`, `file` (`chapters/` 内的 `.md` 文件名), `number`, `title` (导航短标题), `group`, `summary`. 同组章节相邻时, 阅读顺序与分组目录一致. |
| 页头 | `theme` 选 `hero_art.py` 的 `THEMES` 键, 首页用 `home_theme`. 新增图形时沿用 `document-hero` 和三项 `--hero-*` 色值, 图形放在右侧并按现有媒体查询调节. |
| 图例与进度 | `figure_styles` 可以把专项图形样式挂到不同章节. `data-progress` 默认等于章节 `id`. 迁移旧文档时可在配置中指定 `progress_key`. `graduation` 指定全部完成后打开的章节. |
| 附件与源码 | `publish` 按课程根目录列出要原路径交付的文件或目录. `source_root` 可指向课程外的项目源码根目录, 指向该目录中支持的文本文件的 Markdown 链接会转成带行号的本地网页. |

Markdown 使用一条 `#`, 随后是将进入 "概览" 的段落. 从 `##` 向下写小节. 需要稳定锚点时写 `## 1.1 标题 {#stable-name}`, 生成 `章节-id-stable-name`. 写 `[链接](#章节-id-stable-name)` 由构建器分配同章或跨章路径, 避免移动小节后位置失效. 项目内图片和附件路径以课程根目录为起点, 例如 `assets/my-figure.svg`, 公开资源需列入 `publish`. SVG 内部的 `href` 与 `url(#id)` 保持原样, 手写图例 ID 在同一课程内使用唯一前缀.

| 内容 | 渲染方式 |
| --- | --- |
| 公式 | 行内 `\(...\)`, 独立公式 `\[...\]`. 本地 KaTeX 在构建时生成 HTML 与 MathML, 阅读时直接使用本地 CSS 和字体. |
| 命令和输出 | 用带语言名的三反引号围栏. Pygments 生成语法高亮, 代码块带复制按钮, 剪贴板不可访问时选中代码. |
| 表格 | CommonMark 表格自动包裹 `.table-wrap`, 小屏在容器内横向滚动. |
| 正文组件 | `.note`, `.reference`, `.interactive` 以及 `figure`, `figcaption` 可用于结构化内容. 折叠练习和进度组件见 [Markdown 示例](../assets/course-template/chapters/00_readings.md). |
| 源码预览 | 预览中生成 `#L1` 等行号锚点, 语法高亮, 复制按钮和返回引用章节的链接. `source_line_hint` 可自定义行号提示. |

构建器允许讲义作者在 Markdown 中直接写 HTML/SVG. 导入外部内容时先核对其标记和文件路径, 只发布课程实际引用的资料.

## 原站版式约束

- `templates/page.html` 共享 52 px 粘顶顶栏, 文档标题, 打印键, 左侧章节树, 正文和页脚. 顶栏以内宽 1920 px 居中, 滚动后过渡到 70% 白底, 20 px 模糊, 180% 饱和度, 系统减少透明度时走不透明样式.
- `templates/home.html` 是渐变页头, 课程信息, 继续按钮和按组排列的文档条目. `templates/chapter.html` 是面包屑, 分组, 标题, 摘要, 阅读入口, 单元信息, 概览, 正文和前后章链接. `templates/source.html` 保留同一导航和源码预览结构.
- 以 [style.css](../assets/course-template/assets/style.css) 为具体尺寸和层叠规则的准绳. 正文 17 px / 25 px, 最大宽 820 px. 桌面标题 40 / 44, 32 / 36, 28 / 32 px. 代码为 15 px 等宽字, 浅灰底, 15 px 圆角. 正文链接是蓝色下划线.
- 左侧栏以内容宽度参与网格并限制到 320 px. 视口宽度 900 px 及以下为浮层, 有遮罩, 焦点管理和 Escape 关闭, 浮层限制为视口宽度的 90%. 标题, 页头装饰, 表格, 公式, 图例和分页按 CSS 中各自断点变化.
- [app.js](../assets/course-template/assets/app.js) 负责目录显隐, 当前小节, `⌘K` / `Ctrl+K`, 折叠答案的打印处理, 复制, 进度和原书两处交互实验. 索引是 `assets/search-index.js`, 用普通脚本加载, 不发起 `fetch`. 搜索匹配章名和标题, 浏览器页面查找可搜当前页正文.
- 打印样式隐藏导航和装饰, 保留正文, 表格, 公式, 图注和代码. 交互脚本打印前展开折叠练习, 打印后恢复状态. 离线优先用系统字体和本地 KaTeX. HTTP 在线模式可用 `fonts.css` 声明的字体, 字体不可达时自然回退.

## 复原参考讲义

参考案例使用 RoboParty 的 [课程配置](roboparty-course.json) 和 `roboparty_teleop/self-study` 工作树, 提取时提交是 `b4d94990558c1dcdd71264feb6c1dea822ebd45b`. 原页脚里的 `023a9a2 / 2026-11-12` 是讲义自身的核对标记. 从技能根目录执行下方命令, 将 Python 替换为已安装构建依赖的解释器.

```bash
python3 assets/course-template/build.py \
  --project /opt/repo/studio/roboparty_teleop/self-study \
  --config references/roboparty-course.json \
  --output /tmp/roboparty-study-replay
```

配置包含课程原始目录, 18 个主题, 摘要和发布清单. 原 Markdown, 实验和被引用的项目代码读取自原仓库. 对比 `index.html`, `pages/`, `sources/` 与原站, 浏览器截图应使用相同引擎, 视口, 字体加载状态和媒体模式. 验证时重点覆盖章页, 专题图例, 源码预览, 手机浮层, 键盘搜索, 复制, 章末自查和打印. JS 对原毕业章的 `data-progress="graduation"` 有显式映射, 使其计入原课程的完成数.

提取时对首页, 18 个章页, 30 个源码预览和目录跳转页做了逐字节比对, 50 个 HTML 文件全部一致. Chrome 在 1440 px 和 390 px 下离线渲染了首页, 章页首屏, 代表性专题图例和源码标题, 共 52 张截图逐像素一致.
