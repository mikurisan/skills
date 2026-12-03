<figure class="kin-figure">
<div class="kin-heading"><strong>两个关节角, 从不同的方向开始量</strong><span>平面模型 · 每段 \(1\,\mathrm{m}\)</span></div>
<svg class="kin-diagram kin-angle-diagram" viewBox="0 0 340 300" role="img" aria-labelledby="kin-angle-title kin-angle-desc">
<title id="kin-angle-title">肩角三十度, 肘角六十度, 前臂相对固定水平轴为九十度</title>
<desc id="kin-angle-desc">肩位于左下方的原点. 上臂向右上方伸出, 与水平轴夹三十度; 前臂从肘部竖直向上. 肘部灰色虚线延续上臂方向, 六十度从这条虚线量到前臂.</desc>
<path class="kin-axis" d="M35 255H308M65 277V30"/>
<foreignObject x="308" y="240" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+x\)</div></foreignObject><foreignObject x="48" y="3" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+y\)</div></foreignObject>
<path class="kin-guide" d="M169 195L257 144M169 195H287"/>
<path class="kin-upper" d="M65 255L169 195"/><path class="kin-fore" d="M169 195V75"/>
<path class="kin-turn" d="M106 255A41 41 0 0 0 100.5 234.5M203.6 175A40 40 0 0 0 169 155"/>
<path class="kin-global-turn" d="M231 195A62 62 0 0 0 169 133"/>
<circle class="kin-dot" cx="65" cy="255" r="5"/><circle class="kin-dot" cx="169" cy="195" r="5"/><circle class="kin-tip" cx="169" cy="75" r="6"/>
<text x="34" y="293">肩 / 原点</text><text x="182" y="222">肘</text><text x="184" y="73">手</text>
<foreignObject x="108" y="225" width="110" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(\theta_1=30^\circ\)</div></foreignObject><foreignObject x="227" y="122" width="110" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(\theta_2=60^\circ\)</div></foreignObject>
<foreignObject x="76" y="186" width="110" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label kin-upper-label" style="text-align:left">上臂 \(l_1\)</div></foreignObject><foreignObject x="182" y="90" width="110" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label kin-fore-label" style="text-align:left">前臂 \(l_2\)</div></foreignObject>
<foreignObject x="244" y="188" width="65" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label kin-global-label" style="text-align:left">\(90^\circ\)</div></foreignObject>
</svg>
<figcaption>图 9-1. 蓝色上臂相对固定水平轴转 \(30^\circ\); 绿色前臂相对上臂延长线再转 \(60^\circ\), 所以前臂竖直向上, 相对固定坐标轴的角度为 \(90^\circ\). 灰色斜虚线是量肘角的起始方向; 橙色弧线从肘部水平线量到前臂.</figcaption>
</figure>

<figure class="interactive" id="arm-lab">
<p class="lab-caption">交互实验 · 两段长度均为 \(1\,\mathrm{m}\). 先预测位置, 再移动滑块核对.</p>
<div class="control-grid"><label>肩角 \(\theta_1\): <span class="kin-angle-value"><output id="theta1-value">30</output>\({}^\circ\)</span><input id="theta1" aria-label="肩关节角, 单位为度" type="range" min="-180" max="180" value="30"></label><label>肘角 \(\theta_2\): <span class="kin-angle-value"><output id="theta2-value">60</output>\({}^\circ\)</span><input id="theta2" aria-label="肘关节角, 单位为度" type="range" min="-180" max="180" value="60"></label></div>
<svg id="arm-svg" viewBox="0 0 500 370" role="img" aria-labelledby="arm-title arm-desc">
<title id="arm-title">两段手臂的正向运动学</title><desc id="arm-desc">肩固定在原点. 蓝色上臂连接肩和肘, 绿色前臂连接肘和手. 拖动两个角度滑块, 位置数值会随之更新; 虚线圆半径为二米.</desc>
<path d="M45 185H455 M250 25V345" class="axis"/><foreignObject x="462" y="158" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+x\)</div></foreignObject><foreignObject x="260" y="6" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+y\)</div></foreignObject><circle cx="250" cy="185" r="145" class="reach"/>
<path id="arm-path" d="M250 185L312.8 148.8L312.8 76.3" class="arm-line"/><path id="arm-forearm" d="M312.8 148.8L312.8 76.3" class="arm-line kin-fore"/>
<circle cx="250" cy="185" r="5" class="joint"/><circle id="elbow-dot" cx="312.8" cy="148.8" r="5" class="joint"/><circle id="wrist-dot" cx="312.8" cy="76.3" r="6" class="joint"/>
<text x="208" y="225">肩 / 原点</text><text id="arm-elbow-label" x="325" y="164">肘</text><text id="arm-hand-label" x="325" y="64">手</text>
</svg>
<p id="arm-world-angle">前臂相对固定 \(+x\) 的角度: <span id="arm-angle-shoulder">30</span>\({}^\circ\) + <span id="arm-angle-elbow">60</span>\({}^\circ\) = <span id="arm-angle-total">90</span>\({}^\circ\)</p>
<p id="arm-result" aria-live="polite">末端: \(x=\) <span id="arm-result-x">0.866</span>\(\,\mathrm{m}\), \(y=\) <span id="arm-result-y">1.500</span>\(\,\mathrm{m}\)</p>
<button type="button" id="arm-straight" aria-label="设为完全伸直, 肩角和肘角均为零度">设为完全伸直: \(\theta_1=0^\circ\), \(\theta_2=0^\circ\)</button>
<figcaption>图 9-2. 虚线圆是以肩为圆心, 半径为 \(2\,\mathrm{m}\) 的最大伸展边界. 图中长度按同一比例绘制; 手的位置以读数为准. 这里没有输入目标并自动求角度的 IK 功能.</figcaption>
</figure>

<figure class="kin-figure">
<div class="kin-heading"><strong>目标相同, 肘的位置不同</strong><span>两段均为 \(1\,\mathrm{m}\)</span></div>
<div class="kin-panels">
<div class="kin-panel"><p class="kin-panel-title">解 \(A\): 肩 \(0^\circ\), 肘 \(+90^\circ\)</p>
<svg class="kin-diagram" viewBox="0 0 300 250" role="img" aria-labelledby="kin-ik-a-title">
<title id="kin-ik-a-title">上臂向右, 前臂向上, 手到达一, 一米</title>
<path class="kin-axis" d="M30 205H272M55 225V28"/><foreignObject x="268" y="204" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+x\)</div></foreignObject><foreignObject x="30" y="6" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+y\)</div></foreignObject>
<path class="kin-guide" d="M55 85H175"/><path class="kin-upper" d="M55 205H175"/><path class="kin-fore" d="M175 205V85"/>
<circle class="kin-dot" cx="55" cy="205" r="5"/><circle class="kin-dot" cx="175" cy="205" r="5"/><circle class="kin-tip" cx="175" cy="85" r="6"/>
<foreignObject x="34" y="218" width="114" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">肩 \((0,0)\)</div></foreignObject><foreignObject x="185" y="177" width="114" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">肘 \((1,0)\)</div></foreignObject><foreignObject x="186" y="50" width="114" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">手 \((1,1)\)</div></foreignObject>
</svg><p>两段的位移相加: \((1,0)\) + \((0,1)\).</p></div>
<div class="kin-panel"><p class="kin-panel-title">解 \(B\): 肩 \(90^\circ\), 肘 \(-90^\circ\)</p>
<svg class="kin-diagram" viewBox="0 0 300 250" role="img" aria-labelledby="kin-ik-b-title">
<title id="kin-ik-b-title">上臂向上, 前臂向右, 手也到达一, 一米</title>
<path class="kin-axis" d="M30 205H272M55 225V28"/><foreignObject x="268" y="204" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+x\)</div></foreignObject><foreignObject x="30" y="6" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(+y\)</div></foreignObject>
<path class="kin-guide" d="M175 85V205"/><path class="kin-upper" d="M55 205V85"/><path class="kin-fore" d="M55 85H175"/>
<circle class="kin-dot" cx="55" cy="205" r="5"/><circle class="kin-dot" cx="55" cy="85" r="5"/><circle class="kin-tip" cx="175" cy="85" r="6"/>
<foreignObject x="34" y="218" width="114" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">肩 \((0,0)\)</div></foreignObject><foreignObject x="65" y="43" width="114" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">肘 \((0,1)\)</div></foreignObject><foreignObject x="186" y="81" width="114" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">手 \((1,1)\)</div></foreignObject>
</svg><p>两段的位移相加: \((0,1)\) + \((1,0)\).</p></div>
</div>
<figcaption>图 9-3. 两组角度的 FK 都得到 \((1,1)\) 米, 但肘部的位置, 前臂的朝向不同. 只指定手的位置, 尚未指定末端朝向, 也未决定采用哪组关节角.</figcaption>
</figure>

<figure class="kin-figure">
<div class="kin-heading"><strong>两根杆能覆盖哪里?</strong><span>蓝色区域与边界可达</span></div>
<div class="kin-panels">
<div class="kin-panel"><p class="kin-panel-title">本章模型: \(1\,\mathrm{m}\) + \(1\,\mathrm{m}\)</p>
<svg class="kin-diagram" viewBox="0 0 300 265" role="img" aria-labelledby="kin-reach-equal-title">
<title id="kin-reach-equal-title">等长两杆的可达区域是半径二米的圆盘, 三米目标在圆外</title>
<circle class="kin-workspace" cx="119" cy="130" r="80"/><path class="kin-axis" d="M22 130H274M119 232V28"/><path class="kin-radius" d="M119 130L175.6 73.4"/>
<circle class="kin-dot" cx="119" cy="130" r="4"/><circle class="kin-unreachable" cx="239" cy="130" r="5"/>
<foreignObject x="137" y="61" width="56" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(2\,\mathrm{m}\)</div></foreignObject><text x="90" y="154">肩</text><foreignObject x="208" y="142" width="90" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\((3,0)\)</div></foreignObject><foreignObject x="270" y="100" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(x\)</div></foreignObject><foreignObject x="130" y="6" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(y\)</div></foreignObject><foreignObject x="2" y="230" width="296" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:center">最近 \(0\,\mathrm{m}\), 最远 \(2\,\mathrm{m}\)</div></foreignObject>
</svg><p>两杆可以完全重叠折回, 手能到肩部原点.</p></div>
<div class="kin-panel"><p class="kin-panel-title">对照模型: \(1.5\,\mathrm{m}\) + \(0.5\,\mathrm{m}\)</p>
<svg class="kin-diagram" viewBox="0 0 300 265" role="img" aria-labelledby="kin-reach-unequal-title">
<title id="kin-reach-unequal-title">不等长两杆的可达区域是半径一米到二米的圆环, 中央空洞不可达</title>
<path class="kin-workspace" fill-rule="evenodd" d="M230 130a80 80 0 1 0-160 0a80 80 0 1 0 160 0M190 130a40 40 0 1 0-80 0a40 40 0 1 0 80 0"/>
<path class="kin-axis" d="M40 130H260M150 232V28"/><path class="kin-radius" d="M150 130L206.6 73.4M150 130L121.7 101.7"/>
<circle class="kin-dot" cx="150" cy="130" r="4"/><foreignObject x="172" y="60" width="56" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(2\,\mathrm{m}\)</div></foreignObject><foreignObject x="91" y="77" width="56" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(1\,\mathrm{m}\)</div></foreignObject><text x="137" y="153">肩</text><foreignObject x="254" y="100" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(x\)</div></foreignObject><foreignObject x="160" y="6" width="30" height="32"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:left">\(y\)</div></foreignObject><foreignObject x="2" y="230" width="296" height="34"><div xmlns="http://www.w3.org/1999/xhtml" class="kin-svg-label" style="text-align:center">最近 \(1\,\mathrm{m}\), 最远 \(2\,\mathrm{m}\)</div></foreignObject>
</svg><p>短杆折回后仍不能抵消长杆的长度, 中央空洞够不到.</p></div>
</div>
<figcaption>图 9-4. 左图使用本章的等长手臂; 右图专门改变长度, 用来解释公式的内边界. 两图均忽略关节限位与杆件相互碰撞, 也没有要求末端朝向.</figcaption>
</figure>

<figure class="kin-figure">
<div class="kin-heading"><strong>同样是轻转, 两个姿态的方向能力不同</strong><span>箭头只表示瞬时方向</span></div>
<div class="kin-panels">
<div class="kin-panel"><p class="kin-panel-title">弯曲: 两个方向不重合</p>
<svg class="kin-diagram" viewBox="0 0 300 260" role="img" aria-labelledby="kin-j-normal-title">
<title id="kin-j-normal-title">弯曲手臂中, 肩正转让手向左上, 肘正转让手向左</title>
<defs><marker id="kin-blue-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9Z" fill="#2673d9"/></marker><marker id="kin-green-arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M1 1L9 5L1 9Z" fill="#297d68"/></marker></defs>
<path class="kin-axis" d="M25 220H276M55 242V22"/><path class="kin-upper" d="M55 220H175"/><path class="kin-fore" d="M175 220V100"/>
<path class="kin-shoulder-motion" marker-end="url(#kin-blue-arrow)" d="M175 100L130 55"/><path class="kin-elbow-motion" marker-end="url(#kin-green-arrow)" d="M175 100H112"/>
<circle class="kin-dot" cx="55" cy="220" r="4"/><circle class="kin-dot" cx="175" cy="220" r="4"/><circle class="kin-tip" cx="175" cy="100" r="5"/>
<text x="72" y="40" class="kin-upper-label">肩正转 ↖</text><text x="65" y="137" class="kin-fore-label">肘正转 ←</text><text x="186" y="100">手</text><text x="45" y="255">肩</text><text x="185" y="241">肘</text>
</svg><p>组合两个关节的小变化, 可以调整水平和竖直位移.</p></div>
<div class="kin-panel"><p class="kin-panel-title">伸直: 两个方向重合</p>
<svg class="kin-diagram" viewBox="0 0 300 260" role="img" aria-labelledby="kin-j-singular-title">
<title id="kin-j-singular-title">手臂完全伸直时, 肩和肘的瞬时运动方向均向上, 缺少水平的瞬时调整能力</title>
<path class="kin-axis" d="M22 210H282M45 232V22"/><path class="kin-upper" d="M45 210H145"/><path class="kin-fore" d="M145 210H245"/>
<path class="kin-shoulder-motion" marker-end="url(#kin-blue-arrow)" d="M241 210V67"/><path class="kin-elbow-motion" marker-end="url(#kin-green-arrow)" d="M250 210V140"/>
<circle class="kin-dot" cx="45" cy="210" r="4"/><circle class="kin-dot" cx="145" cy="210" r="4"/><circle class="kin-tip" cx="245" cy="210" r="5"/>
<text x="140" y="53" class="kin-upper-label">肩正转 ↑</text><text x="146" y="128" class="kin-fore-label">肘正转 ↑</text><text x="33" y="251">肩</text><text x="134" y="251">肘</text><text x="234" y="251">手</text>
</svg><p>两列都指向竖直方向, 无法提供水平的一阶位移.</p></div>
</div>
<figcaption>图 9-5. 两图都只比较位置任务中的瞬时运动方向, 箭头长度不表示本次实际位移; 右图两根箭头稍微错开以便辨认. 杆件示意不用于测量长度. 蓝箭头对应肩角增加, 绿箭头对应肘角增加.</figcaption>
</figure>

<figure class="kin-figure">
<div class="kin-heading"><strong>每调一次角度, 都重新检查真实的 FK</strong></div>
<ol class="kin-loop">
<li><strong>① 用当前角度算 FK</strong><span>得到当前手的位置 \(p(\theta)\).</span></li>
<li><strong>② 计算误差 \(e=p^*-p(\theta)\)</strong><span>误差足够小则结束; 达到迭代上限或无法继续改善时, 也要停止并报告结果.</span></li>
<li><strong>③ 用当前 \(J\) 建议一小步角度</strong><span>寻找能减小误差的变化, 并限制每次调整幅度.</span></li>
<li><strong>④ 更新角度, 回到第 ① 步</strong><span>新角度 = 当前角度 + 这次变化量; 下一轮重新计算 FK 与 \(J\).</span></li>
</ol>
<figcaption>图 9-6. 数值 IK 的教学流程. 雅可比提供局部预测, FK 用来检查更新后的实际几何结果. 重复不代表一定能到达目标, 还需要结束条件.</figcaption>
</figure>
