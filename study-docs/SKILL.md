---
name: study-docs
description: 将项目, 代码或技术主题写成可离线打开的中文多章节 HTML 自学讲义. 复用课程目录, 章节布局, 教学写法, 公式, 图例, 源码预览, 配套实验, 证据与速查章和打印样式.
---

# 技术自学讲义

用 [course-template](assets/course-template/) 的构建器, HTML, CSS 和 JS 生成可直接打开的静态讲义. 保持套件的页面结构, 排版, 断点和交互. 用课程配置, Markdown, 配套实验和主题图表达新内容.

- **写新讲义**时, 读[教学写作](references/teaching.md). 把模板目录整个复制为项目中的 `self-study/`, 替换 `course.json`, `README.md`, `labs/` 和四章示例. 四章依次示范导读, 运行, 证据和速查章的写法. 从读者要完成的任务, 手头设备和已知条件推导课程分组, 再写章内可操作的例子和自查. 正文和图注使用半角英文标点, 逗号后接文字时留一个空格.
- **构建或复原**时, 读[构建与版式](references/rendering.md), 了解课程配置, Markdown 写法, 原地构建, 源码预览和版式验证. `build.py` 默认在课程目录中更新网页, 不需要另写构建脚本.
- **写图例**时, 读[图例与交互](references/figures.md). 从已有图形骨架选能表达关系的部件, 替换图中内容, 单位和图注. 各个图例的 Markdown/HTML/SVG 位于 [figure-examples](assets/figure-examples/).

交付前运行 `verification/check_static.py`, 修完全部错误, 逐条处理警告. 警告对应参考讲义的写作约定. 再运行 `verification/check_page.cjs`, 打开生成的 `index.html` 和一篇图文丰富的章页, 核对桌面, 手机和打印版式. 运行每个配套实验, 确认例子的输入与结果相符, 硬件, 网络或版本相关结论有明确的验证条件. 把检查结果和未现场验证的部分记入 `verification/validation.md`.
