# 02 · 这些结论靠什么成立

前两章的每个数字都能追到一条记录, 一个公式或一次运行. 这一章把它们的出处放在一起. 你复查结论, 或者发现讲义与实际结果不同时, 先回到这里核对.

**本章区分两类结论: 已经用记录和运行结果验证的, 以及两条记录本身无法回答的.**

## 2.1 每个结论的直接依据 {#claims}

| 结论 | 讲义采用的值 | 直接依据 |
| --- | --- | --- |
| 3 min 内温度下降 | 18 − 24 = −6 °C | [0.1 节的两条记录](#readings-table) |
| 平均变化率 | −2 °C/min | [1.1 节的公式](#rate-formula)与 `labs/01_rate.py` 的输出 |
| 单位写法 | °C, min, °C/min | [E1](#ref-si) |

## 2.2 外部资料 {#external}

<div class="reference" id="ref-si"><b>E1 · 国际单位制手册 (SI Brochure)</b><p><a href="https://www.bipm.org/en/publications/si-brochure">BIPM 发布页</a>. 用于核对温度和时间单位的写法. 讲义只用到 °C, min 及二者的比值.</p></div>

## 2.3 已验证与待验证 {#boundary}

| 内容 | 状态 | 怎样复查 |
| --- | --- | --- |
| 手算结果 | 已验证 | 运行 `python3 labs/01_rate.py`, 最后一行为 `-2.0 °C/min` |
| 两次读数之间的温度变化过程 | 待验证 | 需要中间时刻的读数, 两条记录无法回答 |

<div class="checkpoint"><label><input type="checkbox" data-progress="sources"> 我能指出每个结论的依据, 并区分已验证和待验证的部分.</label></div>

遇到不熟悉的词时, 查[第 3 章: 名词速查](#glossary).
