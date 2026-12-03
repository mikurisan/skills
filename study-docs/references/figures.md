# 图例与交互

图例库保留原 Markdown 中的 `<figure>`, SVG, HTML 面板和图注, 可直接拷入讲义源文. 挑一张与本节任务对应的图, 保留类名和容器关系, 替换标题, 数值, 标签与说明.

| 示范原件 | 何时使用 | 样式入口 |
| --- | --- | --- |
| [02 离线实验](../assets/figure-examples/02_offline.md) | 多实验路线, 前后数据映射, 数组分段, 状态时序 | `figure_styles: ["offline"]` 搭配 `.study-lab-map`, `.study-pose-map`, `.study-qpos-bar`, `.study-timeline` |
| [04 PICO](../assets/figure-examples/04_pico.md)与[05 全身](../assets/figure-examples/05_fullbody.md) | 沿链路逐步定位, 或观察同一份数据的分支 | `.flow-figure`, `.note` 与步骤列表 |
| [07 数学与物理](../assets/figure-examples/07_math.md) | 读空间坐标, 投影, 向量分量, 速度或数据表 | `figure_styles: ["math"]` 搭配 `.space-figure`, `.projection-figure` 和 `.math-figure`. `<!-- MATH_SPACE_DIAGRAM -->` 调用 `math_space.py` 生成原三维图. |
| [08 坐标与位姿](../assets/figure-examples/08_coordinates.md) | 对照不同坐标系, 矩阵映射, 原点平移和朝向 | `figure_styles: ["coordinates"]` 搭配 `.coord-figure`, `.coord-panel`, `.coord-diagram` |
| [09 运动学](../assets/figure-examples/09_kinematics.md) | 关节角, 可达区域, 解的对照, 滑杆驱动的几何 | `figure_styles: ["kinematics"]` 搭配 `.kin-figure`, `.kin-panels`, `.interactive` |
| [10 重定向](../assets/figure-examples/10_retarget.md) | 按阶段对比源点, 目标点, 变换前后和固定参考 | `figure_styles: ["retarget"]` 搭配 `.rt-figure`, `.rt-panels`, `.rt-diagram` |
| [12 实时性](../assets/figure-examples/12_realtime.md) | 读滑杆输入, 阈值和状态条件 | `.interactive`, `.lab-caption`, 状态输出与复选框 |

## 读图顺序

1. 正文提出要看的一项关系, 给出已知量和对象. 图框上方用短标题交代场景, 多个面板各有明确的比较对象或阶段.
2. 图内标出起终点, 坐标轴的正方向, 单位, 可动件, 参考位置. 用与正文一致的符号和字段名, 在图例里给出颜色, 实线, 虚线或箭头的含义. 用文字, 形状或线型共同表达状态.
3. `<figcaption>` 用 "图 8-1. ..." 定位, 讲清读者应观察的变化, 比较条件和无法从图中读出的量. 例如分段条形图的宽度若仅为排版, 要写清数量应读标签. 公式或对应输出紧跟在图前后, 使用同一组数字.
4. 多面板在桌面并排, 移动端使用样式内置的换行或堆叠. 保持面板顺序, 对齐和比较基线. 确保 320 px 屏幕可读, 打印时图框和图注尽量留在同页.

## SVG 与交互

- 页头图由 `hero_art.py` 内联 SVG, 使用低饱和渐变和同色线稿. 常用主题含路线, 数据流, 数学, 坐标, 运动学与时序. `assets/map-flow.svg` 是原全景页页头图. 装饰图为 `aria-hidden="true"`, `focusable="false"`, 窄屏减弱或收缩, 打印隐藏.
- 正文图保留 `viewBox`, `role="img"`, 独立的 `<title>` / `<desc>` 与 `aria-labelledby`. 每图给 marker, gradient, 文本标签等 ID 加唯一前缀, 同步改写 `url(#arrow-id)` 和无障碍引用. 带公式的图内标签沿用 `foreignObject` 中的 HTML 容器和 KaTeX 定界符, 检查公式, 字号, 文字边界和打印结果.
- 原双杆滑杆示范依赖 `#theta1`, `#theta2`, `#arm-straight`, SVG 路径与输出标签. 原时效示范依赖 `#age-slider`, `#rearm-pending`, `#age-result`. 复用原示范时保留整块标记和 `app.js` 对应函数. 同一章有多张交互图时为每张图使用不同 ID 与各自的绑定.
- 交互图的初始图, 初始数值和说明写在 HTML 中. JS 更新受影响的数字, 状态或 SVG 属性, 原有公式继续由 KaTeX 预渲染. 练习提示给读者一个要试的输入和预期观察, 状态变化用节点里的文字表述.
