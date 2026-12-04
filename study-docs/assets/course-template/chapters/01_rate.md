# 01 · 每分钟平均变了多少

在[上一章的两条记录](#readings-table)里, 水在 3 分钟内降温 6 °C. 这一章把温差除以时间, 再用一小段程序核对手算结果.

## 1.1 手算平均变化率 {#formula}

把整段变化平均分到每一分钟, 得到平均变化率 (average rate of change). 你先算两次读数的差, 再算两次记录的时间差.

\[
\frac{18\,{}^\circ\mathrm{C}-24\,{}^\circ\mathrm{C}}{3\,\mathrm{min}-0\,\mathrm{min}}=-2\,{}^\circ\mathrm{C}/\mathrm{min}
\]

> 两条记录只能确定整段的平均值. 要知道第 1 分钟实际降了多少, 还需要那一分钟的读数.

## 1.2 用实验脚本核对手算 {#lab}

[实验脚本 `labs/01_rate.py`](labs/01_rate.py) 只读两条记录并打印计算过程, 只用 Python 标准库. 在课程目录运行下面的命令, 先预测最后一行会出现什么.

```bash
python3 labs/01_rate.py --start 0 24 --end 3 18
```

你应看到:

```text
温差: 18 - 24 = -6 °C
间隔: 3 - 0 = 3 min
平均变化率: -2.0 °C/min
```

决定判断的是最后一行的符号和单位. 如果符号相反, 检查分子和分母是否都按终点减起点取值. 如果提示找不到文件, 先确认终端位于课程目录.

<details class="exercise"><summary>温差相同, 把记录间隔改为 6 分钟, 你能预测结果吗?</summary><p>平均是 −1 °C/min. 把 <code>--end 3 18</code> 改为 <code>--end 6 18</code>, 运行同一条命令核对.</p></details>

## 1.3 本章自查

<div class="checkpoint"><label><input type="checkbox" data-progress="rate"> 我能手算带单位的平均变化率, 并用另一组记录验证结果.</label></div>

每个结论的依据和尚未验证的部分, 见[第 2 章: 出处与验证边界](#sources).
