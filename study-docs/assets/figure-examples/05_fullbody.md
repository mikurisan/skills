<figure class="flow-figure">
<div class="note">
<strong>PICO 跟踪你的动作 → 程序算出 RP1 的目标姿势</strong>
<ul>
<li><strong>网页这一路:</strong> 浏览器画出 RP1 模型 (T2 的预览页面).</li>
<li><strong>ROS 这一路:</strong> 只发布经过检查, 允许发布的目标姿势, 由 T3 订阅查看.</li>
</ul>
</div>
<figcaption>图 5-1. 目标姿势算出后分成网页预览和 ROS 发布两路.</figcaption>
</figure>
