<figure class="coord-figure">
<div class="coord-figure-heading"><strong>手没有动, 量它的轴变了</strong><span>俯视图 · 长度单位 \(\mathrm{m}\)</span></div>
<div class="coord-panels">
<div class="coord-panel">
<p class="coord-panel-title">在坐标系 \(A\) 中读数</p>
<svg viewBox="0 0 320 270" role="img" aria-labelledby="coord-frame-a-title coord-frame-a-desc">
<title id="coord-frame-a-title">坐标系 A 中的手位置是二, 一, 零米</title>
<desc id="coord-frame-a-desc">A 的 x 轴向右, y 轴向上. 手在共同原点右方二米, 上方一米处.</desc>
<defs><marker id="coord-arrow-a" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M1 1L6 4L1 7" fill="none" stroke="#687b91" stroke-width="1.5"/></marker></defs>
<path class="coord-axis" d="M40 190H285" marker-end="url(#coord-arrow-a)"/>
<path class="coord-axis" d="M100 226V35" marker-end="url(#coord-arrow-a)"/>
<path class="coord-guide" d="M100 130H220V190"/>
<path class="coord-vector" d="M100 190L220 130"/>
<circle class="coord-origin" cx="100" cy="190" r="5"/><circle class="coord-point" cx="220" cy="130" r="7"/>
<foreignObject x="272" y="196" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label" style="text-align:left">\(+x_{A}\)</div></foreignObject><foreignObject x="112" y="24" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label" style="text-align:left">\(+y_{A}\)</div></foreignObject>
<text x="52" y="215" class="coord-muted">原点</text><foreignObject x="231" y="104" width="60" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-point-label" style="text-align:left">手 \(P\)</div></foreignObject>
<foreignObject x="138" y="195" width="40" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-measure" style="text-align:center">\(2\,\mathrm{m}\)</div></foreignObject><foreignObject x="230" y="150" width="40" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-measure" style="text-align:left">\(1\,\mathrm{m}\)</div></foreignObject>
<foreignObject x="20" y="236" width="280" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-result" style="text-align:center">\(p_{A} = (2, 1, 0)\)</div></foreignObject>
</svg>
</div>
<div class="coord-panel">
<p class="coord-panel-title">在坐标系 \(B\) 中读数</p>
<svg viewBox="0 0 320 270" role="img" aria-labelledby="coord-frame-b-title coord-frame-b-desc">
<title id="coord-frame-b-title">同一只手在坐标系 B 中的位置是一, 负二, 零米</title>
<desc id="coord-frame-b-desc">原点与手的位置均未改变. B 的 x 轴向上, y 轴向左, 所以手沿正 x 方向一米, 负 y 方向二米.</desc>
<defs><marker id="coord-arrow-b" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M1 1L6 4L1 7" fill="none" stroke="#687b91" stroke-width="1.5"/></marker></defs>
<path class="coord-axis" d="M285 190H35" marker-end="url(#coord-arrow-b)"/>
<path class="coord-axis" d="M100 226V35" marker-end="url(#coord-arrow-b)"/>
<path class="coord-guide" d="M100 130H220V190"/>
<path class="coord-vector" d="M100 190L220 130"/>
<circle class="coord-origin" cx="100" cy="190" r="5"/><circle class="coord-point" cx="220" cy="130" r="7"/>
<foreignObject x="17" y="196" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label" style="text-align:left">\(+y_{B}\)</div></foreignObject><foreignObject x="112" y="24" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label" style="text-align:left">\(+x_{B}\)</div></foreignObject>
<text x="52" y="215" class="coord-muted">原点</text><foreignObject x="231" y="104" width="60" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-point-label" style="text-align:left">手 \(P\)</div></foreignObject>
<foreignObject x="104" y="195" width="108" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-measure" style="text-align:center">\(-2\,\mathrm{m}\) 沿 \(y_B\)</div></foreignObject><foreignObject x="230" y="150" width="40" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-measure" style="text-align:left">\(1\,\mathrm{m}\)</div></foreignObject>
<foreignObject x="20" y="236" width="280" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-result" style="text-align:center">\(p_{B} = (1, -2, 0)\)</div></foreignObject>
</svg>
</div>
</div>
<figcaption>图 8-1. 两幅图的观察位置相同, 手 \(P\) 和原点都没有移动. 只改变轴的约定. 两套坐标系的 \(+z\) 都朝向读者, 因此手的 \(z\) 分量均为 0. \(A\), \(B\) 是教学坐标系, 并非设备的实际轴向说明.</figcaption>
</figure>

<figure class="coord-figure">
<div class="coord-figure-heading"><strong>用三个单位方向检查转换</strong><span>每张卡对应 \(C\) 的一列</span></div>
<div class="coord-mapping">
<div><span>输入 \(+x\) 方向</span><code>(1, 0, 0)</code><span class="coord-map-arrow" aria-hidden="true">↓</span><code>(1, 0, 0)</code><strong>输出 \(+x\)</strong></div>
<div><span>输入 \(+y\) 方向</span><code>(0, 1, 0)</code><span class="coord-map-arrow" aria-hidden="true">↓</span><code>(0, 0, 1)</code><strong>输出 \(+z\)</strong></div>
<div><span>输入 \(+z\) 方向</span><code>(0, 0, 1)</code><span class="coord-map-arrow" aria-hidden="true">↓</span><code>(0, −1, 0)</code><strong>输出 \(-y\)</strong></div>
</div>
<figcaption>图 8-2. 固定另外两个分量为零, 分别测试三个输入方向, 就能检查矩阵的每一列. 这里检查的是方向映射, 没有加入原点平移, 也没有改变长度单位.</figcaption>
</figure>

<figure class="coord-figure">
<div class="coord-figure-heading"><strong>原点不变, 局部轴随手一起转</strong><span>沿 \(+z\) 轴朝原点看</span></div>
<div class="coord-panels">
<div class="coord-panel">
<p class="coord-panel-title">初始朝向: \(B\) 与 \(A\) 对齐</p>
<svg viewBox="0 0 320 255" role="img" aria-labelledby="coord-orient-before-title coord-orient-before-desc">
<title id="coord-orient-before-title">手上的 B 坐标系与参考 A 坐标系对齐</title>
<desc id="coord-orient-before-desc">A 的 x 轴和 B 的 x 轴都向右, A 的 y 轴和 B 的 y 轴都向上. 箭头由共同原点出发.</desc>
<defs><marker id="coord-local-before" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M1 1L6 4L1 7" fill="none" stroke="#297d68" stroke-width="1.5"/></marker></defs>
<path class="coord-reference" d="M45 175H290M100 220V25"/>
<path class="coord-local" d="M100 175H235" marker-end="url(#coord-local-before)"/>
<path class="coord-local" d="M100 175V65" marker-end="url(#coord-local-before)"/>
<circle class="coord-origin" cx="100" cy="175" r="5"/>
<foreignObject x="248" y="147" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-local-label" style="text-align:left">\(+x_{B}\)</div></foreignObject><foreignObject x="112" y="55" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-local-label" style="text-align:left">\(+y_{B}\)</div></foreignObject>
<foreignObject x="265" y="181" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-muted" style="text-align:left">\(+x_{A}\)</div></foreignObject><foreignObject x="111" y="12" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-muted" style="text-align:left">\(+y_{A}\)</div></foreignObject>
<foreignObject x="10" y="227" width="300" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-result" style="text-align:center">三根轴分别对齐, \(R_{AB}=I\)</div></foreignObject>
</svg>
</div>
<div class="coord-panel">
<p class="coord-panel-title">转过 90°: \(B\) 的轴改变方向</p>
<svg viewBox="0 0 320 255" role="img" aria-labelledby="coord-orient-after-title coord-orient-after-desc">
<title id="coord-orient-after-title">手绕 z 轴正向旋转九十度后的局部轴</title>
<desc id="coord-orient-after-desc">A 的轴不动. B 的 x 轴变成向上, B 的 y 轴变成向左, 原点不变, 两套 z 轴都朝向读者.</desc>
<defs><marker id="coord-local-after" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M1 1L6 4L1 7" fill="none" stroke="#297d68" stroke-width="1.5"/></marker></defs>
<path class="coord-reference" d="M45 175H290M100 220V25"/>
<path class="coord-local" d="M100 175V65" marker-end="url(#coord-local-after)"/>
<path class="coord-local" d="M100 175H35" marker-end="url(#coord-local-after)"/>
<path class="coord-turn" d="M167 175A67 67 0 0 0 100 108" marker-end="url(#coord-local-after)"/>
<circle class="coord-origin" cx="100" cy="175" r="5"/>
<foreignObject x="112" y="55" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-local-label" style="text-align:left">\(+x_{B}\)</div></foreignObject><foreignObject x="13" y="139" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-local-label" style="text-align:left">\(+y_{B}\)</div></foreignObject><text x="163" y="121" class="coord-local-label">90°</text>
<foreignObject x="265" y="181" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-muted" style="text-align:left">\(+x_{A}\)</div></foreignObject><foreignObject x="111" y="12" width="48" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-muted" style="text-align:left">\(+y_{A}\)</div></foreignObject>
<foreignObject x="20" y="227" width="280" height="30"><div xmlns="http://www.w3.org/1999/xhtml" class="coord-svg-label coord-result" style="text-align:center">\(+x_{B} \to +y_{A}\,;\quad+y_{B} \to -x_{A}\)</div></foreignObject>
</svg>
</div>
</div>
<figcaption>图 8-3. 灰色虚线是固定参考轴 \(A\), 绿色箭头是随手转动的局部轴 \(B\). 两套 \(+z\) 均朝向读者. 按右手规则, 图中的正向转动为逆时针. 与图 8-1 不同, 这里是在固定参考系中实际转动手.</figcaption>
</figure>

<figure class="coord-figure">
<div class="coord-figure-heading"><strong>把刚才的例子装进 \(T_{AB}\)</strong><span>左上 3×3 是 \(R\) · 右上 3×1 是 \(t\)</span></div>
<div class="coord-pose-layout">
<div class="coord-matrix" role="img" aria-label="四乘四位姿矩阵: 第一行零, 负一, 零, 一. 第二行一, 零, 零, 零. 第三行零, 零, 一, 零. 最后一行零, 零, 零, 一. 蓝色九格是旋转, 橙色右上三格是以米为单位的位置, 灰色最后一行固定.">
<span class="coord-r">0</span><span class="coord-r">−1</span><span class="coord-r">0</span><span class="coord-t">1</span>
<span class="coord-r">1</span><span class="coord-r">0</span><span class="coord-r">0</span><span class="coord-t">0</span>
<span class="coord-r">0</span><span class="coord-r">0</span><span class="coord-r">1</span><span class="coord-t">0</span>
<span class="coord-bottom">0</span><span class="coord-bottom">0</span><span class="coord-bottom">0</span><span class="coord-bottom">1</span>
</div>
<div class="coord-matrix-notes"><p><strong>蓝色九格 · 朝向</strong><span>\(B\) 的三根轴在 \(A\) 中的方向, 没有长度单位.</span></p><p><strong>橙色三格 · 位置</strong><span>\(B\) 原点在 \(A\) 中是 (1, 0, 0) 米.</span></p><p><strong>灰色一行 · 固定形式</strong><span>本章的刚体位姿使用 [0, 0, 0, 1].</span></p></div>
</div>
<figcaption>图 8-4. 本例把点 (0.2, 0, 0) 米从 \(B\) 换算到 \(A\), 得到 (1, 0.2, 0) 米. 矩阵本身同时描述 \(B\) 相对于 \(A\) 的位姿, 也能用于换算附着在 \(B\) 上的点.</figcaption>
</figure>
