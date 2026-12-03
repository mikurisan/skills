<figure class="rt-figure">
<div class="rt-heading"><strong>一帧人体数据怎样变成机器人 reference</strong></div>
<ol class="rt-flow">
<li><strong>① 标准化人体</strong><span>节点名称, 米制位置, 统一约定的朝向. 这里仍是人的身体.</span></li>
<li><strong>② 对齐起点与高度</strong><span>用骨盆建立水平位置与朝向的对应, 再整体调整高度.</span></li>
<li><strong>③ 构造机器人任务目标</strong><span>按比例表缩放人体点, 结合映射和局部偏移, 得到选定部位的目标位姿.</span></li>
<li><strong>④ 用 IK 寻找机器人配置</strong><span>综合位置, 朝向任务与关节限位, 逐步求出根部位姿和各关节角.</span></li>
<li><strong>⑤ 用 FK 得到机器人部件位姿</strong><span>检查模型中手, 脚, 躯干实际在哪里, 并生成可视化与下游 reference.</span></li>
</ol>
<figcaption>图 10-1. ②由本仓库的对齐器处理; ③④在 GMR 后端中完成; ⑤利用机器人模型计算. 映射表是配置, 求解时按它设置任务, 不是每帧重新学习一张表.</figcaption>
</figure>

<figure class="rt-figure">
<div class="rt-heading"><strong>俯视: 先把起点对上, 再保留位移</strong></div>
<div class="rt-panels">
<div class="rt-panel"><p class="rt-panel-title">A · 人体跟踪世界系</p>
<svg class="rt-diagram" viewBox="0 0 300 235" role="img" aria-labelledby="rt-align-in-title">
<title id="rt-align-in-title">输入骨盆从二米三米向横轴正向移动零点三米, 初始与目标朝向相同</title>
<path class="rt-axis" d="M25 195H280M35 207V25"/><foreignObject x="267" y="197" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(x\)</div></foreignObject><foreignObject x="16" y="9" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(y\)</div></foreignObject>
<path class="rt-guide" d="M35 130H110V195"/><path class="rt-motion" d="M110 130H205m-10-7 10 7-10 7"/>
<circle class="rt-source" cx="110" cy="130" r="6"/><circle class="rt-target" cx="205" cy="130" r="6"/>
<foreignObject x="71" y="137" width="229" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">起点 \((2, 3)\)</div></foreignObject><foreignObject x="158" y="83" width="142" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">移动 \(0.3\,\mathrm{m}\)</div></foreignObject><foreignObject x="160" y="161" width="140" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\((2.3, 3)\)</div></foreignObject>
</svg><p>本例输入与输出初始 yaw 都为 \(0\), 只需处理水平平移.</p></div>
<div class="rt-panel"><p class="rt-panel-title">B · GMR 模型世界系</p>
<svg class="rt-diagram" viewBox="0 0 300 235" role="img" aria-labelledby="rt-align-out-title">
<title id="rt-align-out-title">输出骨盆从零零移动到零点三零, 保留了零点三米位移</title>
<path class="rt-axis" d="M25 195H280M65 207V25"/><foreignObject x="267" y="197" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(x\)</div></foreignObject><foreignObject x="45" y="9" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(y\)</div></foreignObject>
<path class="rt-motion" d="M65 195H160m-10-7 10 7-10 7"/>
<circle class="rt-source" cx="65" cy="195" r="6"/><circle class="rt-target" cx="160" cy="195" r="6"/>
<foreignObject x="35" y="150" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">起点 \((0, 0)\)</div></foreignObject><foreignObject x="139" y="128" width="161" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\((0.3, 0)\)</div></foreignObject><foreignObject x="113" y="86" width="187" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">仍移动 \(0.3\,\mathrm{m}\)</div></foreignObject>
</svg><p>固定的是起点之间的对应, 后续位移没有被抹去.</p></div>
</div>
<figcaption>图 10-2. 左右两边画的是同一段人体骨盆轨迹, 分别是对齐前和对齐后的读数; 右边不是机器人解算结果. 单位为米, 不按比例绘制. 从骨盆锚点算出的同一组水平旋转和平移会用于所有人体点, 保持身体内部的几何关系.</figcaption>
</figure>

<figure class="rt-figure">
<div class="rt-heading"><strong>同一段输入, 两种高度结果</strong><span>示例目标: 最低骨架节点 \(z=0\)</span></div>
<div class="rt-panels">
<div class="rt-panel"><p class="rt-panel-title">bootstrap: 标定后保持偏移</p>
<svg class="rt-diagram" viewBox="0 0 300 220" role="img" aria-labelledby="rt-height-fixed-title">
<title id="rt-height-fixed-title">标定结束后固定负零点零五米偏移, 最低点从零升到零点二米</title>
<path class="rt-axis" d="M28 180H278M40 195V25"/><foreignObject x="12" y="9" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(z\)</div></foreignObject><foreignObject x="16" y="164" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(0\)</div></foreignObject>
<path class="rt-guide" d="M40 80H250"/><foreignObject x="43" y="46" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(0.20\,\mathrm{m}\)</div></foreignObject>
<circle class="rt-source" cx="100" cy="180" r="7"/><circle class="rt-target" cx="225" cy="80" r="7"/>
<path class="rt-motion" d="M110 171L214 89m-12 2 12-2-4 11"/>
<text x="73" y="211">站立</text><text x="202" y="211">腾空</text>
</svg><p>站立: \(0.05-0.05=0\)<br>腾空: \(0.25-0.05=0.20\,\mathrm{m}\)</p></div>
<div class="rt-panel"><p class="rt-panel-title">per_frame: 每帧重算偏移</p>
<svg class="rt-diagram" viewBox="0 0 300 220" role="img" aria-labelledby="rt-height-frame-title">
<title id="rt-height-frame-title">逐帧把最低点移到零, 两次输出最低点均为零, 整体升高被消去</title>
<path class="rt-axis" d="M28 180H278M40 195V25"/><foreignObject x="12" y="9" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(z\)</div></foreignObject><foreignObject x="16" y="164" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(0\)</div></foreignObject>
<path class="rt-guide" d="M40 80H250"/><foreignObject x="43" y="46" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(0.20\,\mathrm{m}\)</div></foreignObject>
<circle class="rt-source" cx="100" cy="180" r="7"/><circle class="rt-target" cx="225" cy="180" r="7"/>
<path class="rt-motion" d="M113 180H210m-10-7 10 7-10 7"/>
<text x="73" y="211">站立</text><text x="202" y="211">腾空</text>
</svg><p>站立: \(0.05-0.05=0\)<br>腾空: \(0.25-0.25=0\,\mathrm{m}\)</p></div>
</div>
<figcaption>图 10-3. 圆点表示处理后 \(z\) 最低的人体节点, 不表示脚底表面. 左图假设标定已经结束, 再输入整个人体上移 0.20 米的数据; 它没有模拟起跳的动力学.</figcaption>
</figure>

<figure class="rt-figure">
<div class="rt-heading"><strong>以骨盆为参照, 缩小手目标的相对位移</strong></div>
<div class="rt-panels">
<div class="rt-panel"><p class="rt-panel-title">缩放前: 相对位移 \((0.4, 0.4)\)</p>
<svg class="rt-diagram" viewBox="0 0 300 245" role="img" aria-labelledby="rt-scale-in-title">
<title id="rt-scale-in-title">在横向和竖向, 原手位置相对骨盆均偏移零点四米</title>
<path class="rt-axis" d="M25 200H280M50 215V20"/><foreignObject x="267" y="206" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(x\)</div></foreignObject><foreignObject x="28" y="4" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(z\)</div></foreignObject>
<path class="rt-guide" d="M50 60H230V200"/><path class="rt-original" d="M50 200L230 60"/>
<circle class="rt-source" cx="50" cy="200" r="6"/><circle class="rt-source" cx="230" cy="60" r="6"/>
<foreignObject x="92" y="17" width="208" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">手 \((0.4, 1.4)\)</div></foreignObject><foreignObject x="62" y="207" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">骨盆 \((0, 1.0)\)</div></foreignObject>
</svg><p>先减去骨盆位置, 得到相对位移. \(y\) 坐标均为 \(0\).</p></div>
<div class="rt-panel"><p class="rt-panel-title">缩放后: 相对位移 \((0.32, 0.32)\)</p>
<svg class="rt-diagram" viewBox="0 0 300 245" role="img" aria-labelledby="rt-scale-out-title">
<title id="rt-scale-out-title">相对位移乘零点八后均为零点三二米, 骨盆位置保持不变</title>
<path class="rt-axis" d="M25 200H280M50 215V20"/><foreignObject x="267" y="206" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(x\)</div></foreignObject><foreignObject x="28" y="4" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(z\)</div></foreignObject>
<path class="rt-guide" d="M50 60H230V200M50 88H194V200"/><path class="rt-original" d="M50 200L230 60"/><path class="rt-motion" d="M50 200L194 88"/>
<circle class="rt-source" cx="50" cy="200" r="6"/><circle class="rt-target" cx="194" cy="88" r="6"/>
<foreignObject x="68" y="17" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">新目标 \((0.32, 1.32)\)</div></foreignObject><foreignObject x="62" y="207" width="230" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">骨盆 \((0, 1.0)\)</div></foreignObject>
</svg><p>相对位移乘 0.8, 再加回保持不变的骨盆位置.</p></div>
</div>
<figcaption>图 10-4. 只画 \(x\)-\(z\) 平面, \(y\) 均为 \(0\); 坐标单位为米, 两图采用相同示意尺度, 纵轴从骨盆高度处截取. 线段表示"骨盆到手的相对位移", 不是机器人手臂, 也不是以肩为圆心缩放. 灰线是原目标, 蓝线是缩放后目标.</figcaption>
</figure>

<figure class="rt-figure">
<div class="rt-heading"><strong>局部偏移会跟着目标朝向转动</strong></div>
<div class="rt-panels">
<div class="rt-panel"><p class="rt-panel-title">目标局部 \(x\) 轴朝右</p>
<svg class="rt-diagram" viewBox="0 0 300 210" role="img" aria-labelledby="rt-offset-a-title">
<title id="rt-offset-a-title">修正后的目标局部横轴朝右, 沿它增加零点零五米, 目标从跟踪点向右移动</title>
<path class="rt-axis" d="M35 175H275M45 185V25"/><foreignObject x="234" y="177" width="66" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">世界 \(x\)</div></foreignObject><foreignObject x="8" y="6" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(y\)</div></foreignObject>
<path class="rt-motion" d="M95 130H220m-10-7 10 7-10 7M95 130V55m-7 10 7-10 7 10"/>
<circle class="rt-source" cx="95" cy="130" r="6"/><circle class="rt-target" cx="170" cy="130" r="6"/>
<foreignObject x="144" y="84" width="156" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">局部 \(x\)</div></foreignObject><text x="66" y="157">跟踪点</text><text x="157" y="157">新目标</text>
</svg><p>偏移为局部坐标 \((+0.05, 0, 0)\) 米, 表现为向世界右方移动.</p></div>
<div class="rt-panel"><p class="rt-panel-title">目标局部 \(x\) 轴转向上</p>
<svg class="rt-diagram" viewBox="0 0 300 210" role="img" aria-labelledby="rt-offset-b-title">
<title id="rt-offset-b-title">目标局部坐标系旋转九十度后, 同样沿局部横轴增加零点零五米, 目标向世界上方移动</title>
<path class="rt-axis" d="M35 175H275M45 185V25"/><foreignObject x="234" y="177" width="66" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">世界 \(x\)</div></foreignObject><foreignObject x="8" y="6" width="32" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">\(y\)</div></foreignObject>
<path class="rt-motion" d="M125 140V35m-7 10 7-10 7 10M125 140H65m10-7-10 7 10 7"/>
<circle class="rt-source" cx="125" cy="140" r="6"/><circle class="rt-target" cx="125" cy="75" r="6"/>
<foreignObject x="141" y="27" width="159" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="rt-svg-label">局部 \(x\)</div></foreignObject><text x="141" y="80">新目标</text><text x="136" y="155">跟踪点</text>
</svg><p>局部偏移数值不变, 换到世界坐标后方向变了.</p></div>
</div>
<figcaption>图 10-5. 灰点是缩放后的跟踪点位置, 蓝点是加偏移后的目标位置, 蓝轴表示完成旋转修正后的目标局部轴. 为看清方向, 偏移被放大绘制; 这不是实际脚踝标定值.</figcaption>
</figure>
