<figure class="study-figure">
<div class="study-lab-map">
<div><span class="study-kicker">实验 1 / 标准化</span><strong>位姿坐标转换</strong><span>输入一组位置与朝向, 观察转换后的数值.</span></div>
<div><span class="study-kicker">实验 2 / 输出格式</span><strong>机器人目标的数据结构与消息格式</strong><span>检查示例目标的数值个数, 关节名称和消息字段.</span></div>
<div><span class="study-kicker">实验 3 / 监督</span><strong>数据超时与输出恢复</strong><span>模拟时间推进和按键操作, 观察程序何时停止和恢复输出.</span></div>
</div>
<figcaption>图 2-1. 三个实验分别检查不同环节. 本章先把输入和结果看清楚, 重定向算法留到后面的原理课.</figcaption>
</figure>

<figure class="study-figure">
<div class="study-pose-map">
<div class="study-pose-row"><strong>位置 / position</strong><span>输入 (x, y, z)</span><span aria-hidden="true">→</span><span>输出 (x, -z, y)</span></div>
<div class="study-pose-row"><strong>代入本例</strong><span>(1, 2, 3) m</span><span aria-hidden="true">→</span><span>(1, -3, 2) m</span></div>
<div class="study-pose-row"><strong>朝向 / orientation</strong><span>输入 xyzw</span><span aria-hidden="true">→</span><span>转换朝向, 按 wxyz 输出</span></div>
</div>
<figcaption>图 2-2. 同一份位姿换成仓库约定的表达. 位置按 (x, -z, y) 转换; 朝向也要转换, 并采用 wxyz 顺序.</figcaption>
</figure>

<figure class="study-figure">
<div class="study-qpos-bar">
<div><strong>3 个数</strong><span>根部位置</span><code>qpos[0:3]</code></div>
<div><strong>4 个数</strong><span>根部朝向</span><code>qpos[3:7]</code></div>
<div><strong>24 / 28 个数</strong><span>各关节角度</span><code>qpos[7:]</code></div>
</div>
<div class="study-qpos-totals"><span>24 关节: 3 + 4 + 24 = <strong>31</strong></span><span>28 关节: 3 + 4 + 28 = <strong>35</strong></span></div>
<figcaption>图 2-3. 姿态向量的分段示意, 方块宽度不代表数量比例. 四元数用 4 个数表示朝向, 因此存储的数字个数与运动自由度不是同一件事.</figcaption>
</figure>

<figure class="study-figure">
<ol class="study-timeline">
<li><strong>t=0 ms / 尚无 reference</strong><span><code>starting</code> 等待输入, <code>output=False</code>.</span></li>
<li><strong>t=0 ms / 收到第 1 份 reference</strong><span><code>live</code> 正常, <code>output=True</code>.</span></li>
<li><strong>t=100 ms / 没有新 reference</strong><span><code>delayed</code> 已延迟, 此时仍为 <code>output=True</code>.</span></li>
<li><strong>t=200 ms / 仍没有新 reference</strong><span><code>stale</code> 已过期, <code>output=False</code>.</span></li>
<li><strong>t=200 ms / 新 reference 到来, 尚未 re-arm</strong><span><code>wait_rearm</code> 等待 re-arm, <code>output=False</code>.</span></li>
<li><strong>t=200 ms / 松开并重新按下恢复键</strong><span><code>live</code> 恢复, <code>output=True</code>.</span></li>
</ol>
<figcaption>图 2-4. 实验前半段的事件时间线. 多个动作发生在同一个模拟时刻, 所以 t=200 ms 会出现多行. True/False 表示本次检查是否取得输出 reference, 没有实际发送消息.</figcaption>
</figure>
