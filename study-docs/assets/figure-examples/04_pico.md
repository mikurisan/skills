<figure class="flow-figure">
<div class="note">
<strong>你的动作 → 头显与跟踪设备 → PC Service (T1) → 项目读取并整理数据 (T2)</strong>
<ul>
<li><strong>网页这一路:</strong> 项目内的 viewer (可视化预览页面) 直接用跟踪数据画骨架 (skeleton).</li>
<li><strong>ROS 这一路:</strong> 项目把数据发到命名的 topic (话题) 上, 另一个终端 (T3) 订阅查看.</li>
</ul>
</div>
<figcaption>图 4-1. 两路来自同一份跟踪输入. viewer 直接从运行进程 (process) 获取数据.</figcaption>
</figure>
