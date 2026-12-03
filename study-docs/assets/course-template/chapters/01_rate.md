# 每分钟平均变了多少

在[上一章的两条记录](#readings-table)里, 水在 3 分钟内降温 6 °C. 这一章把温差除以时间, 再用一小段程序核对手算结果.

## 1.1 手算平均变化率 {#formula}

把整段变化平均分到每一分钟, 得到平均变化率 (average rate of change). 你先算两次读数的差, 再算两次记录的时间差.

\[
\frac{18\,{}^\circ\mathrm{C}-24\,{}^\circ\mathrm{C}}{3\,\mathrm{min}-0\,\mathrm{min}}=-2\,{}^\circ\mathrm{C}/\mathrm{min}
\]

> 两条记录只能确定整段的平均值. 要知道第 1 分钟实际降了多少, 还需要那一分钟的读数.

## 1.2 用代码核对手算

把下面的代码粘贴进 Python 运行, 先预测最后一行会出现什么.

```python
start_min, end_min = 0, 3
start_c, end_c = 24, 18
rate = (end_c - start_c) / (end_min - start_min)
print(f"{rate:.1f} °C/min")
```

你应看到 `-2.0 °C/min`. 如果结果的符号相反, 检查分子和分母是否都按终点减起点取值.

<details class="exercise"><summary>温差相同, 把记录间隔改为 6 分钟, 你能预测结果吗?</summary><p>平均是 −1 °C/min. 把 <code>end_min</code> 改为 <code>6</code>, 运行同一段代码核对.</p></details>

## 1.3 本章自查

<div class="checkpoint"><label><input type="checkbox" data-progress="rate"> 我能手算带单位的平均变化率, 并用另一组记录验证结果.</label></div>
