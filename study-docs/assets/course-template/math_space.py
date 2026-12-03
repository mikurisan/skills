"""Project the chapter 07 diagram from a right-handed 3D scene into SVG.

The camera is in front of, left of, and above the teaching frame. All axes,
grid lines, points and component lines use the same orthographic projection.
"""

from math import sqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def cross(a, b):
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def unit(v):
    return tuple(x / sqrt(dot(v, v)) for x in v)


def coordinate_diagram():
    camera = unit((3.2, 4.8, 3.4))
    right = unit(cross((0, 0, 1), camera))
    up = cross(camera, right)

    def project(point):
        return (350 + 245 * dot(right, point), 356 - 245 * dot(up, point))

    def path(points, attrs="", closed=False):
        coords = [project(point) for point in points]
        d = "M" + "L".join(f"{x:.2f} {y:.2f}" for x, y in coords)
        return f'<path d="{d}{"Z" if closed else ""}" {attrs}/>'

    def circle(point, radius, attrs):
        x, y = project(point)
        return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{radius}" {attrs}/>'

    svg = [r'''<svg class="space-diagram" viewBox="70 0 500 480" role="img" aria-labelledby="math-displacement-title math-displacement-desc">
<title id="math-displacement-title">从左前上方观察三维坐标中的位置与位移</title>
<desc id="math-displacement-desc">右手坐标系, 正 x 是主体前方, 正 y 是主体左侧, 正 z 是上方. 观察者位于主体的左前上方, 所以正 x 在画面上向左下, 正 y 向右下. 肩膀坐标为 0, 0, 1 米, 手坐标为 0.3, 0, 1.4 米. 两点间蓝色位移箭头长 0.5 米, 沿正 x 和正 z 的分量分别是 0.3 米和 0.4 米.</desc>
<defs>
<linearGradient id="math-space-floor" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#f9fafc"/><stop offset="1" stop-color="#f0f3f7"/></linearGradient>
<linearGradient id="math-space-plane" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#e9f2fe" stop-opacity="0.65"/><stop offset="1" stop-color="#f4f8fd" stop-opacity="0.26"/></linearGradient>
<marker id="math-displacement-arrow" markerUnits="userSpaceOnUse" markerWidth="10" markerHeight="10" viewBox="0 0 8 8" refX="7" refY="4" orient="auto"><path d="M1 1L7 4L1 7Z" fill="#2673d9"/></marker>
<marker id="math-space-axis-arrow" markerUnits="userSpaceOnUse" markerWidth="9" markerHeight="9" viewBox="0 0 8 8" refX="6" refY="4" orient="auto"><path d="M1 1L6 4L1 7" fill="none" stroke="#8291a4" stroke-width="1.4"/></marker>
</defs>''']
    svg.append(path([(0, 0, 0), (0, .5, 0), (0, .5, 1.5), (0, 0, 1.5)],
                    'fill="#fafbfd" stroke="#e9edf3"', True))
    svg.append(path([(0, 0, 0), (.72, 0, 0), (.72, .5, 0), (0, .5, 0)],
                    'fill="url(#math-space-floor)" stroke="#e2e8f0"', True))
    svg.append('<g class="space-grid">')
    for x in (.24, .48):
        svg.append(path([(x, 0, 0), (x, .5, 0)]))
    for y in (.25,):
        svg.append(path([(0, y, 0), (.72, y, 0)]))
        svg.append(path([(0, y, 0), (0, y, 1.5)]))
    for z in (.5, 1):
        svg.append(path([(0, 0, z), (0, .5, z)]))
    svg.append('</g>')
    svg.append(path([(0, 0, 0), (.72, 0, 0), (.72, 0, 1.5), (0, 0, 1.5)],
                    'fill="url(#math-space-plane)" stroke="#d6e4f5"', True))
    svg.append('<g class="space-plane-grid">')
    for x in (.24, .48):
        svg.append(path([(x, 0, 0), (x, 0, 1.5)]))
    for z in (.5, 1):
        svg.append(path([(0, 0, z), (.72, 0, z)]))
    svg.append('</g>')
    for end in ((.98, 0, 0), (0, .75, 0), (0, 0, 1.58)):
        svg.append(path([(0, 0, 0), end],
                        'class="space-axis" marker-end="url(#math-space-axis-arrow)"'))
    svg.append('''<g class="space-axis-labels">
<text x="134" y="429" text-anchor="end" class="space-axis-label">+<tspan font-style="italic">x</tspan></text>
<text x="134" y="451" text-anchor="end" class="space-direction">主体前方</text>
<text x="467" y="440" class="space-axis-label">+<tspan font-style="italic">y</tspan></text>
<text x="467" y="462" class="space-direction">主体左侧</text>
<text x="364" y="27" class="space-axis-label">+<tspan font-style="italic">z</tspan><tspan dx="10" class="space-direction">上方</tspan></text>
</g>''')
    for z in (.5, 1, 1.4):
        x, y = project((0, 0, z))
        svg.append(f'<path d="M{x-3:.2f} {y:.2f}H{x+3:.2f}" class="space-tick"/>'
                   f'<text x="{x+11:.2f}" y="{y+5:.2f}" class="space-tick-label">{z:.1f}</text>')
    shoulder, hand, corner = (0, 0, 1), (.3, 0, 1.4), (.3, 0, 1)
    svg.append(path([(0, 0, 1.4), hand], 'class="space-projection"'))
    svg.append(path([corner, (.3, 0, 0)], 'class="space-projection"'))
    svg.append(path([shoulder, corner, hand], 'fill="#2673d9" fill-opacity="0.06"', True))
    svg.append(path([shoulder, corner], 'class="space-component space-forward"'))
    svg.append(path([corner, hand], 'class="space-component space-up"'))
    svg.append(path([(.26, 0, 1), (.26, 0, 1.04), (.3, 0, 1.04)],
                    'fill="none" stroke="#8496ab" stroke-width="1.2"'))
    # Stop at the hand marker's edge so the arrowhead reads as the displacement endpoint.
    end = tuple(a + .95 * (b - a) for a, b in zip(shoulder, hand))
    svg.append(path([shoulder, end],
                    'class="space-displacement" marker-end="url(#math-displacement-arrow)"'))
    # Keep screen-space labels clear of the projected geometry.
    hx, hy = project(hand)
    sx, sy = project(shoulder)
    mx, my = project(tuple((a + b) / 2 for a, b in zip(shoulder, hand)))
    svg.append(f'<path d="M{hx-9:.2f} {hy:.2f}H207" class="space-point-leader"/>'
               f'<path d="M{sx+8:.2f} {sy+12:.2f}L394 {sy+34:.2f}H419" class="space-point-leader"/>')
    svg.append('''<g class="space-point-label">
<circle cx="137" cy="81" r="10" class="space-point-end-fill"/><text x="137" y="85" class="space-point-number">2</text>
<text x="155" y="86" class="space-point-name space-end-name">手</text><text x="179" y="86" class="space-point-role">终点</text>
<circle cx="437" cy="179" r="10" class="space-point-start-fill"/><text x="437" y="183" class="space-point-number">1</text>
<text x="455" y="184" class="space-point-name">肩膀</text><text x="496" y="184" class="space-point-role">起点</text>
</g>''')
    svg.append(f'<path d="M{mx+5:.2f} {my-5:.2f}L388 98" class="space-callout"/>')
    svg.append('''<g class="space-distance-label">
<rect x="388" y="75" width="113" height="44" rx="10"/>
<text x="402" y="102" class="space-length">0.5<tspan dx="4" class="space-unit">m</tspan></text>
<text x="460" y="101" class="space-distance-word">位移</text>
</g>
<text x="321" y="193" text-anchor="middle" class="space-component-label space-forward-label">0.3<tspan dx="4" class="space-unit">m</tspan></text>
<text x="272" y="130" text-anchor="end" class="space-component-label space-up-label">0.4<tspan dx="4" class="space-unit">m</tspan></text>''')
    svg.append(circle(shoulder, 9, 'fill="white" fill-opacity="0.9"'))
    svg.append(circle(shoulder, 5.5, 'class="space-shoulder-dot"'))
    svg.append(circle(hand, 10, 'fill="#2673d9" fill-opacity="0.1"'))
    svg.append(circle(hand, 4.5, 'class="space-hand-dot"'))
    svg.append(circle((0, 0, 0), 3.5, 'fill="#8291a4"'))
    svg.append('<text x="364" y="347" class="space-origin">原点</text></svg>')
    return '\n'.join(svg)
