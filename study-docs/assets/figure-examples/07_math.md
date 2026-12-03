<figure class="math-figure space-figure">
<div class="space-heading"><strong>把两个位置放进同一个三维坐标系</strong><span>位置单位: m</span></div>
<p class="space-intro">观察位置: 主体的左前上方. \(+x\) 是主体前方, \(+y\) 是主体左侧, \(+z\) 是上方. 两点的 \(y\) 分量都为 0, 落在蓝色的 \(xz\) 平面内.</p>
<!-- MATH_SPACE_DIAGRAM -->
<div class="space-points">
<div><span class="space-point-id">1</span><div><strong>起点: 肩膀</strong><span>\(p_{\mathrm{shoulder}}=(0,0,1)^{\mathsf T}\,\mathrm{m}\)</span></div></div>
<div><span class="space-point-id space-point-end">2</span><div><strong>终点: 手</strong><span>\(p_{\mathrm{hand}}=(0.3,0,1.4)^{\mathsf T}\,\mathrm{m}\)</span></div></div>
</div>
<div class="space-components">
<div><span>沿 \(x\) 向前</span><strong>0.3 m</strong></div><div><span>沿 \(z\) 向上</span><strong>0.4 m</strong></div><div><span>两点直线距离</span><strong>0.5 m</strong></div>
</div>
<figcaption>图 7-1. 从主体左前上方观察, 主体的前方投影到画面左下, 左侧投影到画面右下, 上方投影到画面上方. 蓝色箭头表示从肩膀到手的位移; 橙色与绿色虚线分别表示向前与向上的分量. 灰色虚线是位置投影辅助线. 立体投影会改变屏幕上看到的角度与长度比例, 数值以标注为准.</figcaption>
</figure>

<figure class="math-figure">
<div class="math-array" role="group" aria-label="位置数组的三个格子, 索引从零开始">
<div><span>索引 0</span><strong>0.3</strong><span>\(x\) 分量</span></div>
<div><span>索引 1</span><strong>0</strong><span>\(y\) 分量</span></div>
<div><span>索引 2</span><strong>1.4</strong><span>\(z\) 分量</span></div>
</div>
<figcaption>图 7-2. 手的位置数组, 三个数均以米为单位. 索引 (index) 从 0 开始, 所以索引 2 对应第三个数.</figcaption>
</figure>

<figure class="math-figure projection-figure">
<div class="space-heading"><strong>一根杆转动后, 末端落在哪里?</strong><span>二维坐标 · 位置单位: m</span></div>
<p class="space-intro">固定端在原点. 从水平向右的 \(x\) 轴开始逆时针转动 \(30^\circ\); 斜杆长 \(1\,\mathrm{m}\).</p>
<svg class="projection-diagram" viewBox="0 0 600 330" role="img" aria-labelledby="math-projection-title math-projection-desc">
<title id="math-projection-title">一米长的杆转动三十度后的水平与竖直投影</title>
<desc id="math-projection-desc">杆从原点向右上方伸出, 长一米, 与水平正方向夹角三十度. 蓝色斜杆是末端位置, 橙色水平投影为零点八六六米, 绿色竖直投影为零点五米.</desc>
<defs>
<marker id="projection-axis-arrow" markerWidth="8" markerHeight="8" refX="6.5" refY="4" orient="auto"><path d="M1 1L6.5 4L1 7" fill="none" stroke="#8291a4" stroke-width="1.3"/></marker>
<marker id="projection-vector-arrow" markerWidth="8.5" markerHeight="8.5" viewBox="0 0 10 10" refX="8" refY="5" orient="auto"><path d="M1 1L8 5L1 9Z" fill="#2673d9"/></marker>
</defs>
<path d="M110 272V45M78 272H530" class="projection-axis" marker-end="url(#projection-axis-arrow)"/>
<path d="M110 272H450" class="projection-component projection-horizontal"/>
<path d="M450 272V76" class="projection-component projection-vertical"/>
<path d="M110 272L450 76" class="projection-vector" marker-end="url(#projection-vector-arrow)"/>
<path d="M182 272A72 72 0 0 0 172.4 236" class="projection-angle"/>
<path d="M438 272V260H450" class="projection-right-angle"/>
<circle cx="110" cy="272" r="6" class="projection-origin-dot"/><circle cx="450" cy="76" r="8" class="projection-end-dot"/>
<text x="84" y="298" class="projection-origin-label">原点</text>
<text x="526" y="292" class="projection-axis-label">+x</text><text x="526" y="311" class="projection-axis-note">水平</text>
<text x="84" y="42" class="projection-axis-label">+y</text><text x="84" y="61" class="projection-axis-note">竖直</text>
<text x="193" y="249" class="projection-angle-label">30°</text>
<text x="242" y="143" class="projection-length-label">杆长 1 m</text>
<text x="463" y="80" class="projection-end-label">末端</text>
<text x="280" y="300" text-anchor="middle" class="projection-measure projection-horizontal-label">0.866 m</text>
<text x="475" y="179" class="projection-measure projection-vertical-label">0.5 m</text>
</svg>
<div class="space-components projection-results">
<div><span>水平投影 · \(x=L\cos\theta\)</span><strong>0.866 m</strong></div><div><span>竖直投影 · \(y=L\sin\theta\)</span><strong>0.5 m</strong></div>
</div>
<figcaption>图 7-3. 杆长 \(L=1\,\mathrm{m}\), 转角 \(\theta=30^\circ\). 蓝色斜杆表示末端位置; 橙色与绿色虚线分别表示水平和竖直投影. 坐标图用于说明分量, 数值以标注为准.</figcaption>
</figure>

<figure class="math-figure">
<ol class="math-timeline" aria-label="五次理想更新时间, 每次相隔二十毫秒">
<li><strong>0 ms</strong><span>第 1 次</span></li>
<li><strong>20 ms</strong><span>第 2 次</span></li>
<li><strong>40 ms</strong><span>第 3 次</span></li>
<li><strong>60 ms</strong><span>第 4 次</span></li>
<li><strong>80 ms</strong><span>第 5 次</span></li>
</ol>
<figcaption>图 7-4. 50 Hz 的理想时间线, 图中只截取开头五次更新. 每两个相邻点之间间隔 20 ms. 实际运行时, 调度和处理耗时可能使间隔不完全相等.</figcaption>
</figure>

<figure class="math-figure">
<div class="table-wrap"><table>
<thead><tr><th>候选结果</th><th>脚的位置误差</th><th>手的位置误差</th></tr></thead>
<tbody><tr><td>A</td><td>0.01 m</td><td>0.10 m</td></tr><tr><td>B</td><td>0.04 m</td><td>0.02 m</td></tr></tbody>
</table></div>
<figcaption>图 7-5. A 的脚更接近目标, B 的手更接近目标. 只看这两项时, 我们怎样比较它们, 取决于选择的权重.</figcaption>
</figure>
