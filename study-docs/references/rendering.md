# 构建与版式

## 构建一套新讲义

将 [course-template](../assets/course-template/) 完整复制为目标项目中的 `self-study/`. 保留模板, 样式, 脚本, KaTeX 及其字体的相对路径. 构建端需要 Python 3.10 以上和 Node.js.

```bash
cd /path/to/project/self-study
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-build.txt
.venv/bin/python build.py
.venv/bin/python verification/check_static.py
```

`build.py` 原地更新课程目录中的 `index.html`, `pages/`, `sources/` 和 `assets/search-index.js`. 课程目录与参考讲义的布局相同: `chapters/` 源文, `course.json`, 构建器, `labs/` 实验, `verification/` 检查记录和生成的网页放在一起, 整个目录就是交付物. 每次构建整体替换 `pages/` 和 `sources/`, 改名或删除的章节与源码预览不会残留. 这两个目录只放构建结果, 其中出现 HTML 以外的文件时构建停止并给出路径.

需要另交一份站点时, 运行 `build.py --output /path/to/new-dir`. 目标须是新目录或空目录, 构建器按原路径复制 `publish` 列出的文件. 两种方式生成的网页都可以从 `file://` 打开, 也可以部署到任意静态站点目录. 阅读端只使用浏览器, 不用 Python, Node.js 或服务器. 模板目录也可通过 `build.py --project /path/to/your/course` 给其他课程构建, 这时模板 `assets/` 中的文件会覆盖课程里的同名文件.

| 配置 | 写法 |
| --- | --- |
| 课程 | `id` 为该课程独有的浏览器进度键. 填 `title`, `description`, `intro`, `reading_hint`. 可选 `short_title`, `site_title`, `home_meta`, `footer`, `edition`, `units_intro` (目录引导语). `short_title` 是面包屑中的项目名, 例如 `Unified Teleop`, 不要重复 `title`. `footer` 和 `edition` 是页脚的两行, 各写一行, 例如 `UNIFIED TELEOP · 中文自学讲义` 与 `基于 023a9a2 / 2026-11-12 核对`. |
| 章节 | 在 `chapters` 按教学顺序列 `id`, `file` (`chapters/` 内的 `.md` 文件名), `number`, `title` (导航短标题), `group`, `summary`. 同组章节相邻时, 阅读顺序与分组目录一致. 首章属于导读, 最后两章是证据和速查. |
| 页头 | `theme` 选 `hero_art.py` 的 `THEMES` 键, 首页用 `home_theme`. 新增图形时沿用 `document-hero` 和三项 `--hero-*` 色值, 图形放在右侧并按现有媒体查询调节. |
| 图例与进度 | `figure_styles` 可以把专项图形样式挂到不同章节. `data-progress` 默认等于章节 `id`. 迁移旧文档时可在配置中指定 `progress_key`. `graduation` 指定全部完成后打开的章节, 指向含毕业任务的掌握章, 不指向证据或速查章. |
| 附件与源码 | `publish` 按课程根目录列出读者需要的文件或目录, 例如 `labs`. 列出的路径必须存在. 原地构建时它们已在课程目录中, `--output` 时按原路径复制. `source_root` 可指向课程外的项目源码根目录, 例如 `..`. 指向该目录中文本文件的 Markdown 链接会转成带行号的本地网页. 构建器识别常见的代码, 配置和文档后缀, 其他文本后缀用 `source_lexers` 指定 Pygments 词法器, 例如 `{".lock": "json"}`. |

Markdown 使用一条 `#`, 随后是将进入 "概览" 的段落. 从 `##` 向下写小节. 需要稳定锚点时写 `## 1.1 标题 {#stable-name}`, 生成 `章节-id-stable-name`. 写 `[链接](#章节-id-stable-name)` 由构建器分配同章或跨章路径, 避免移动小节后位置失效. 项目内图片和附件路径以课程根目录为起点, 例如 `assets/my-figure.svg`, 公开资源需列入 `publish`. SVG 内部的 `href` 与 `url(#id)` 保持原样, 手写图例 ID 在同一课程内使用唯一前缀.

指向课程目录之外的相对链接只能落在 `source_root` 中可预览的文件上. 其他向外的链接只在仓库检出中有效, 交付后会断开, 构建器会报错并给出章节和链接. 改为源码预览, 或把文件复制进课程并列入 `publish`.

| 内容 | 渲染方式 |
| --- | --- |
| 公式 | 行内 `\(...\)`, 独立公式 `\[...\]`. 本地 KaTeX 在构建时生成 HTML 与 MathML, 阅读时直接使用本地 CSS 和字体. |
| 命令和输出 | 用带语言名的三反引号围栏. Pygments 生成语法高亮, 代码块带复制按钮, 剪贴板不可访问时选中代码. |
| 表格 | CommonMark 表格自动包裹 `.table-wrap`, 小屏在容器内横向滚动, 表内公式也留在滚动框中. |
| 正文组件 | `.note`, `.reference`, `.interactive` 以及 `figure`, `figcaption` 可用于结构化内容. 折叠练习和进度组件见 [Markdown 示例](../assets/course-template/chapters/00_readings.md). |
| 源码预览 | 预览中生成 `#L1` 等行号锚点, 语法高亮, 复制按钮和返回引用章节的链接. `source_line_hint` 可自定义行号提示. |

构建器允许讲义作者在 Markdown 中直接写 HTML/SVG, 用于图例, 交互, 参考条目和自查组件. 段落, 列表和表格仍用 Markdown 写. 导入外部内容时先核对其标记和文件路径, 只发布课程实际引用的资料.

## 交付前检查

[check_static.py](../assets/course-template/verification/check_static.py) 只用 Python 标准库, 读取 `course.json`, `chapters/` 和构建结果. 默认检查课程目录本身, 另交的站点用 `--site` 指定, `--report` 另存 JSON 结果.

- 错误会让命令失败: 断链和缺失的锚点, 链出站点目录的相对链接, 运行时从网络加载的样式或脚本, 重复 id, 公式渲染失败, 首页卡片, 章节结构, 前后章链接或章末进度缺失, 过期的章页和源码预览, 预览与源文件不一致, 搜索索引与课程配置不一致, 概览重复摘要, 页脚字段写成两行, 通不过 `bash -n` 的 Shell 代码块.
- 警告对应参考讲义的写作约定: 分组顺序, 首章导读和末尾的证据, 速查章, 毕业章, `short_title`, 章标题和小节编号, 自查句式与重复, 用原始 HTML 写的段落或表格, 图注编号, 全角标点和标点后的空格. 加 `--strict` 时警告也会失败. 有理由保留的偏离写进 `verification/validation.md`.

[check_page.cjs](../assets/course-template/verification/check_page.cjs) 用 Playwright 和 Chromium 从 `file://` 离线打开课程. 它检查每页在 1440, 390 和 320 px 下没有横向溢出, 正文为 17 / 25 px, 并检查标题字号与正文栏宽, 首页卡片, 继续按钮和章末进度, 顶栏当前小节, 目录收起与展开, `⌘K` / `Ctrl+K` 搜索与 Escape, 复制按钮, 打印时展开折叠答案, 手机浮层的打开与关闭, 禁用 JavaScript 时的阅读和翻页, 以及脚本错误和失败的请求. 结果写入 `verification/browser-check.json`, 另存 1440 px 和 390 px 的首页与图例最多的章页截图. 找不到 `playwright` 时设置 `PLAYWRIGHT_MODULE` 和 `CHROMIUM_EXECUTABLE`.

```bash
node verification/check_page.cjs
```

## 原站版式约束

- `templates/page.html` 共享 52 px 粘顶顶栏, 文档标题, 打印键, 左侧章节树, 正文和页脚. 顶栏以内宽 1920 px 居中, 滚动后过渡到 70% 白底, 20 px 模糊, 180% 饱和度, 系统减少透明度时走不透明样式.
- `templates/home.html` 是渐变页头, 课程信息, 继续按钮和按组排列的文档条目. `templates/chapter.html` 是面包屑, 分组, 标题, 摘要, 阅读入口, 单元信息, 概览, 正文和前后章链接. `templates/source.html` 保留同一导航和源码预览结构.
- 以 [style.css](../assets/course-template/assets/style.css) 为具体尺寸和层叠规则的准绳. 正文 17 px / 25 px, 最大宽 820 px. 桌面标题 40 / 44, 32 / 36, 28 / 32 px. 代码为 15 px 等宽字, 浅灰底, 15 px 圆角. 正文链接是蓝色下划线.
- 左侧栏以内容宽度参与网格并限制到 320 px. 视口宽度 900 px 及以下为浮层, 有遮罩, 焦点管理和 Escape 关闭, 浮层限制为视口宽度的 90%. 标题, 页头装饰, 表格, 公式, 图例和分页按 CSS 中各自断点变化.
- [app.js](../assets/course-template/assets/app.js) 负责目录显隐, 当前小节, `⌘K` / `Ctrl+K`, 折叠答案的打印处理, 复制, 进度和原书两处交互实验. 进度键, 首页引导语和毕业章来自课程配置. 索引是 `assets/search-index.js`, 用普通脚本加载, 不发起 `fetch`. 搜索匹配章名和标题, 浏览器页面查找可搜当前页正文.
- 打印样式隐藏导航和装饰, 保留正文, 表格, 公式, 图注和代码. 交互脚本打印前展开折叠练习, 打印后恢复状态. 离线优先用系统字体和本地 KaTeX. HTTP 在线模式可用 `fonts.css` 声明的字体, 字体不可达时自然回退.

## 复原参考讲义

参考案例使用 RoboParty 的 [课程配置](roboparty-course.json) 和 `roboparty_teleop/self-study` 工作树, 提取时提交是 `b4d94990558c1dcdd71264feb6c1dea822ebd45b`. 原页脚里的 `023a9a2 / 2026-11-12` 是讲义自身的核对标记. 从技能根目录执行下方命令, 将 Python 替换为已安装构建依赖的解释器. 复原时始终用 `--output` 写到新目录, 原地构建会改写参考讲义.

```bash
python3 assets/course-template/build.py \
  --project /opt/repo/studio/roboparty_teleop/self-study \
  --config references/roboparty-course.json \
  --output /tmp/roboparty-study-replay
```

配置包含课程原始目录, 18 个主题, 摘要和发布清单. 原 Markdown, 实验和被引用的项目代码读取自原仓库. 对比 `index.html`, `pages/`, `sources/` 与原站, 浏览器截图应使用相同引擎, 视口, 字体加载状态和媒体模式. 验证时重点覆盖章页, 专题图例, 源码预览, 手机浮层, 键盘搜索, 复制, 章末自查和打印. 原毕业章的进度键是 `graduation`, 配置用 `progress_key` 保留它, 读者已有的浏览器进度继续计入完成数.

2026-12-03 用当前模板复原: 首页, 18 个章页, 30 个源码预览和目录跳转页共 50 个 HTML 文件与原站逐字节一致. 原站另有一个没有章节链接的旧预览 `sources/unified_teleop/tools/pico_topics.py.html`, 复原结果不含它. `check_static.py` 检查复原结果时没有错误, 16 个警告全部来自原文后半部分的全角标点. 模板的 `style.css` 用 `data-hero-theme` 和 `data-figure-style` 代替原站按章 id 写的选择器, `app.js` 从课程配置读取进度键, 引导语和毕业章, 二者对原课程的渲染结果相同.

Chrome 在 1440 px 和 390 px 下离线截取首页, 第 2, 5, 6, 8, 9 章全长, 第 0, 12 章首屏和一个源码预览, 共 18 张. 1440 px 的截图全部逐像素一致. 390 px 下, 原站第 5, 6 章表格中的 KaTeX MathML 层越出滚动框, 页面横向溢出到 449 px 和 537 px. 模板给 `.table-wrap` 加了 `position: relative`, 两页保持 390 px 宽. 这条声明也让第 2, 9 章少量像素的抗锯齿略有变化, 第 9 章一张 SVG 中有 28 个像素的色差超过 16, 肉眼看不出. 从复原结果的 `style.css` 删去这条声明后, 全部截图与原站逐像素一致.
