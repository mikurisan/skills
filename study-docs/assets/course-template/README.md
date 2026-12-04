# 温度记录 · 中文自学讲义

直接用浏览器打开 `index.html` 进入课程目录, 点击章节条目开始学习. 4 个学习单元各自对应 `pages/` 中的独立 HTML 页面, 章内有内容索引, 章末有自查和上一章 / 下一章. 正文, 公式, 样式与交互均可离线使用, 阅读时不需要 Python, Node.js 或服务器.

配套实验只用 Python 标准库. 在本目录运行 `python3 labs/01_rate.py`, 第 1 章说明了预期输出和核对方法.

- `chapters/`: 4 个单元的 Markdown 源文.
- `pages/`: 生成的章节页面, 阅读时直接打开.
- `sources/`: 讲义引用的项目源码预览, 带语法高亮, 行号定位和返回引用章节的链接.
- `labs/`: 配套实验脚本, 只读取输入, 不修改项目代码.
- `assets/`: 样式, 交互, 固定版本的 KaTeX 与字体声明, 以及生成的 `search-index.js`.
- `verification/`: 静态检查, 浏览器检查与验证记录.
- `course.json`, `build.py`, `templates/`, `hero_art.py`, `math_space.py`: 课程配置与构建器.

`index.html` 展示课程目录, `pages/` 目录入口自动进入课程目录. 全书搜索读取本地 `assets/search-index.js`, 不发起网络请求. 使用 ⌘K / Ctrl+K 聚焦搜索, Escape 清空搜索. 打印按钮打印当前页面, 折叠的练习答案在打印时展开. 阅读时保留 `index.html`, `pages/`, `sources/` 与 `assets/` 的相对位置.

代码块右上角可复制命令. 浏览器限制剪贴板访问时, 按钮会选中文本, 可再手动复制.

通过 HTTP 在线阅读时, `assets/fonts.css` 加载 SF Pro SC, SF Pro Display 和 SF Mono 网页字体, 服务不可用时回退系统字体. 离线及直接打开本地文件时不请求网页字体. 数学符号始终使用本地 KaTeX 字体.

## 维护与重新生成

修改 `chapters/`, `course.json` 或讲义引用的源码后重新生成. 构建端需要 Python 3.10+ 和 Node.js, 读者不需要.

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements-build.txt
.venv/bin/python build.py
.venv/bin/python verification/check_static.py
```

`build.py` 原地更新 `index.html`, `pages/`, `sources/` 和 `assets/search-index.js`, 同时移除已改名或删除的旧页面. 需要另外交付一份完整站点时, 运行 `build.py --output /path/to/new-dir`. 浏览器检查见 `verification/check_page.cjs`, 结果记录在 `verification/validation.md`.

KaTeX 0.16.22 使用 MIT 许可, 原文与资源出处见 `assets/katex/LICENSE` 和 `provenance.json`.
