"""Quiet, chapter-specific backgrounds for the reading headers.

The artwork is embedded in the generated HTML so it works offline. Its color
and geometry are decorative; the document's type and layout remain shared.
"""

# Inline SVG motifs share a 240 × 220 canvas.
# Palette: gradient start, gradient end, illustration ink.
THEMES = {
    "course": (
        ("#f3eafb", "#fcf9ff", "#b28bd1"),
        '<path d="M82 24H68Q46 24 46 48V78Q46 102 30 108Q46 114 46 138V168Q46 192 68 192H82'
        'M158 24H172Q194 24 194 48V78Q194 102 210 108Q194 114 194 138V168Q194 192 172 192H158"/>',
    ),
    "start": (
        ("#e9f4f1", "#f8fcfa", "#578f83"),
        # One continuous ribbon suggests both a learning route and a motion trace.
        '<defs><linearGradient id="start-ribbon-ink" gradientUnits="userSpaceOnUse" x1="0" x2="206">'
        '<stop stop-color="var(--hero-ink)" stop-opacity="0"/>'
        '<stop offset=".65" stop-color="var(--hero-ink)" stop-opacity=".65"/>'
        '<stop offset="1" stop-color="var(--hero-ink)"/>'
        '</linearGradient></defs>'
        '<path d="M-32 178C32 184 68 153 96 112L131 61C151 32 181 31 200 49'
        'C220 69 212 94 195 111L155 151C138 168 143 191 163 199C189 210 217 187 265 143"'
        ' stroke="url(#start-ribbon-ink)" stroke-width="30"/>',
    ),
    "map": (
        ("#e9f2fc", "#f8fbff", "#648fbf"),
        '<g stroke-width="2">'
        # Viewfinder for the captured pose, dashed outline for the robot reference.
        '<path d="M16 48V32q0-8 8-8h16m36 0h16q8 0 8 8v16'
        'm0 70v16q0 8-8 8H76m-36 0H24q-8 0-8-8v-16" opacity=".54"/>'
        '<rect x="124" y="24" width="102" height="118" rx="8"'
        ' stroke-dasharray="3 5" opacity=".55"/>'
        '<path d="M38 132h44m69 0h54" opacity=".5"/>'
        # The wearer raises their right hand (left side in this front view).
        '<path d="M28 80q-5-7-6-15m0-5v-2" stroke-dasharray="2 4" opacity=".62"/>'
        '<path class="hero-art-fill" d="M51 67q-4 2-8 5l-5 3-5-17'
        'q3-3 2-7l-1-5q-1-2-3-1v6l-3-10q-1-2-3-1t-1 3l2 12q0 3 3 5'
        'l3 22q1 5 6 4l8-4 2 17-4 27-5 4q0 3 4 3h7l7-27h3l7 27h8'
        'q3 0 3-3l-5-4-4-27 1-17 5 19q1 4 4 3t3-5l-4-22q-1-5-6-7l-6-3z"/>'
        '<path d="M51 67q7 8 14 0M48 99h20" opacity=".72"/>'
        '<path class="hero-art-fill" d="M47 53c0-8 4-12 11-12s11 4 11 12v4'
        'c0 8-5 13-11 13s-11-5-11-13z"/>'
        '<rect class="hero-art-fill" x="45" y="49" width="26" height="10" rx="4"/>'
        '<path d="M51 54h14" opacity=".65"/>'
        # Articulated robot holding the corresponding target pose.
        '<path class="hero-art-fill" d="M142 48l-2-8 4-4 3 7 3-1v6l-3 5'
        'm0 27-7-28 6-3 10 26m1 8-11 2-3-7 13-8m35 8 8 19-5 3-8-16'
        'm-27 16-4 24-5 3v5h13l7-30m8 0 7 30h13v-5l-5-3-4-24"/>'
        '<path class="hero-art-fill" d="M157 72h31l-2 22-5 9h-17l-5-9z"/>'
        '<path d="M162 96h22m-16-12h10m-5-12v-9"/>'
        '<rect class="hero-art-fill" x="161" y="41" width="24" height="22" rx="6"/>'
        '<path d="M166 50h14m-13 7h1m10 0h1"/>'
        '<g class="hero-art-fill"><circle cx="147" cy="80" r="4"/>'
        '<circle cx="157" cy="76" r="5"/><circle cx="188" cy="76" r="5"/>'
        '<circle cx="161" cy="114" r="3"/><circle cx="186" cy="114" r="3"/></g>'
        # Follow the pose through five steps, then back up to the target frame.
        '<path d="M32 142v20m-3-4 3 4 3-4M212 162v-20m-3 4 3-4 3 4'
        'M46 176h17m-4-4 4 4-4 4m32-4h17m-4-4 4 4-4 4'
        'm32-4h17m-4-4 4 4-4 4m32-4h17m-4-4 4 4-4 4" opacity=".68"/>'
        '<g class="hero-art-fill"><rect x="18" y="162" width="28" height="28" rx="7"/>'
        '<rect x="63" y="162" width="28" height="28" rx="7"/>'
        '<rect x="108" y="162" width="28" height="28" rx="7"/>'
        '<rect x="153" y="162" width="28" height="28" rx="7"/>'
        '<rect x="198" y="162" width="28" height="28" rx="7"/></g>'
        # Capture: scan points. Normalize: axes. Retarget: articulated joints.
        '<path d="M24 173v-4h4m8 0h4v4m0 6v4h-4m-8 0h-4v-4M30 176h4m-2-2v4'
        'M73 170v10h11m-14-7 3-3 3 3m5 4 3 3-3 3M73 180l-3 3'
        'M117 181v-8l10-3"/>'
        '<g class="hero-art-fill"><circle cx="117" cy="181" r="2.5"/>'
        '<circle cx="117" cy="173" r="2.5"/><circle cx="127" cy="170" r="2.5"/></g>'
        # Supervise: check whether the frame is fresh. Output: send the packet.
        '<circle cx="167" cy="176" r="8"/><path d="M167 172v4l3 2"/>'
        '<path d="M205 172v-3h10v3m-10 7v4h10v-4m-7-3h12m-4-4 4 4-4 4"/>'
        '</g>',
    ),
    "offline": (
        ("#eaf5ed", "#f9fcf9", "#39795e"),
        # Two faces of a folded terminal prompt share a single crease.
        '<defs><linearGradient id="offline-fold" x2="100%" y2="25%">'
        '<stop stop-color="#b7d4ba" stop-opacity=".36"/>'
        '<stop offset="1" stop-color="var(--hero-ink)"/></linearGradient></defs>'
        '<g stroke="none"><path d="M18 7H71L215 108H159Z" fill="url(#offline-fold)"/>'
        '<path d="M159 108H215L75 207H22Z" fill="#8dbb9a"/></g>',
    ),
    "environment": (
        ("#eaf0ed", "#f8fbf9", "#708d80"),
        None,
    ),
    "pico": (
        ("#eeedfc", "#faf9ff", "#8880bd"),
        # A single sculpted visor with a soft reflection along its brow.
        '<defs><linearGradient id="pico-visor-shade" x1="8%" y1="5%" x2="88%" y2="100%">'
        '<stop stop-color="var(--hero-ink)" stop-opacity=".21"/>'
        '<stop offset="1" stop-color="var(--hero-ink)"/>'
        '</linearGradient></defs>'
        '<g transform="rotate(-14 120 110)">'
        '<path d="M51 62C84 54 156 54 189 62C213 68 224 86 224 111'
        'C224 137 209 156 188 160C164 165 147 151 132 147'
        'C124 145 116 145 108 147C93 151 76 165 52 160'
        'C31 156 16 137 16 111C16 86 27 68 51 62Z"'
        ' fill="url(#pico-visor-shade)" stroke="none"/>'
        '<path d="M38 88C57 69 159 68 192 79" stroke="var(--hero-to)" stroke-width="2.5"/>'
        '</g>',
    ),
    "fullbody": (
        ("#fbefe7", "#fefbf8", "#b97957"),
        # A single folded-paper figure caught mid-stride.
        '<g stroke="none">'
        '<g fill="#dcae90">'
        '<path d="M136 58L150 76L185 58Q188 57 186 61L153 89Q149 92 145 89L125 68Z"/>'
        '<path d="M113 113L121 128L84 157Q80 160 76 159L31 149Q27 147 32 146L75 143Z"/>'
        '</g>'
        '<g fill="var(--hero-ink)">'
        '<circle cx="145" cy="38" r="13"/>'
        '<path d="M57 100L80 63Q82 60 86 59L118 53Q126 51 136 58'
        'L112 107L144 131Q148 134 147 141L137 196Q136 200 134 196'
        'L133 145L95 124Q87 119 92 109L109 71L87 72L60 102Q55 106 57 100Z"/>'
        '</g></g>',
    ),
    "advanced": (
        ("#f2eafa", "#fcf9fe", "#9c72b2"),
        # A solid record dot fans out into three fading strands: one take,
        # three onward branches (SOMA, dual-arm, deploy).
        '<defs><linearGradient id="advanced-strand" gradientUnits="userSpaceOnUse" x1="60" x2="222">'
        '<stop stop-color="var(--hero-ink)"/>'
        '<stop offset="1" stop-color="var(--hero-ink)" stop-opacity=".18"/>'
        '</linearGradient></defs>'
        '<g stroke="url(#advanced-strand)">'
        '<path d="M60 150C118 150 134 58 212 42" stroke-width="20"/>'
        '<path d="M60 150C124 150 150 112 222 110" stroke-width="14"/>'
        '<path d="M60 150C122 150 148 182 212 186" stroke-width="9"/>'
        '</g>'
        '<circle cx="60" cy="150" r="34" fill="var(--hero-ink)" stroke="none"/>',
    ),
    "math": (
        ("#ecf2fc", "#f9fbff", "#748fbd"),
        # One vector sweeps an angle and drops onto its projection: position,
        # rotation and projection in a single gesture.
        '<defs><linearGradient id="math-sweep" gradientUnits="userSpaceOnUse"'
        ' x1="26" y1="188" x2="190" y2="70">'
        '<stop stop-color="var(--hero-ink)" stop-opacity=".06"/>'
        '<stop offset="1" stop-color="var(--hero-ink)" stop-opacity=".4"/>'
        '</linearGradient></defs>'
        '<path d="M26 188H216A190 190 0 0 0 171.5 65.9Z" fill="url(#math-sweep)" stroke="none"/>'
        '<path d="M171.5 112V178" stroke="var(--hero-ink)" stroke-width="3"'
        ' stroke-dasharray="2 9" opacity=".7"/>'
        '<path d="M26 188H171.5" stroke="var(--hero-ink)" stroke-width="16"/>'
        '<path d="M26 188 141 91.6" stroke="var(--hero-ink)" stroke-width="16"/>'
        '<path d="M171.5 65.9 153.8 106.9 128.1 76.3Z" fill="var(--hero-ink)"'
        ' stroke="var(--hero-ink)" stroke-width="4"/>',
    ),
    "coordinates": (
        ("#e8f4f8", "#f7fcfd", "#5798ac"),
        # One point read from two frames: a solid reference frame and a
        # faded, rotated and shifted copy share the same target dot.
        '<path d="M63.7 53.3L104 136L204.7 86.9" stroke-width="13" stroke-opacity=".28"/>'
        '<path d="M46 32V182H216" stroke-width="18"/>'
        '<circle cx="180" cy="56" r="15" fill="var(--hero-ink)" stroke="none"/>',
    ),
    "kinematics": (
        ("#efeffc", "#fafaff", "#8581bc"),
        # One shoulder, one target, two ways to reach it: the bold arm and its
        # mirrored ghost form a rhombus (FK forward, IK's two solutions).
        '<defs><linearGradient id="kinematics-arm" gradientUnits="userSpaceOnUse"'
        ' x1="52" y1="170" x2="196" y2="70">'
        '<stop stop-color="var(--hero-ink)"/>'
        '<stop offset="1" stop-color="var(--hero-ink)" stop-opacity=".45"/>'
        '</linearGradient></defs>'
        '<path d="M52 170L151 160L196 70" stroke-width="4" stroke-dasharray="2 11"/>'
        '<path d="M52 170L97 80L196 70" stroke="url(#kinematics-arm)" stroke-width="18"/>'
        '<circle cx="97" cy="80" r="11" class="hero-art-fill" stroke-width="6"/>'
        '<circle cx="196" cy="70" r="24" stroke-width="3"/>'
        '<circle cx="52" cy="170" r="28" fill="var(--hero-ink)" stroke="none"/>',
    ),
    "retarget": (
        ("#faedf2", "#fef9fb", "#b9819b"),
        # One body re-cast as another: a round human form steps along an arc,
        # shrinking and squaring off until it lands as a compact robot block.
        '<g stroke="none" fill="var(--hero-ink)">'
        '<rect x="14" y="106" width="92" height="92" rx="46" opacity=".16"/>'
        '<rect x="64" y="82" width="80" height="80" rx="30" opacity=".3"'
        ' transform="rotate(7 104 122)"/>'
        '<rect x="110" y="60" width="68" height="68" rx="18" opacity=".55"'
        ' transform="rotate(14 144 94)"/>'
        '<rect x="160" y="40" width="58" height="58" rx="10"'
        ' transform="rotate(21 189 69)"/>'
        '</g>',
    ),
    "arms": (
        ("#faf0e9", "#fdfbf9", "#b78f75"),
        '<path d="M120 32v158" stroke-dasharray="3 10"/>'
        '<path d="M26 170l18-58 48-34M214 170l-18-58-48-34"/>'
        '<circle cx="44" cy="112" r="11" class="hero-art-fill"/>'
        '<circle cx="196" cy="112" r="11" class="hero-art-fill"/>'
        '<circle cx="92" cy="78" r="8"/><circle cx="148" cy="78" r="8"/>'
        '<path d="m88 56 15 9-8 16m57-25-15 9 8 16M18 184h30M192 184h30"/>',
    ),
    "realtime": (
        ("#e7f5f3", "#f7fcfb", "#5a9c93"),
        '<circle cx="120" cy="108" r="76"/>'
        '<path d="M120 48v10M180 108h-10M60 108h10M120 168v-10M120 108V74M120 108l28 18"/>'
        '<circle cx="120" cy="108" r="5" class="hero-art-fill"/>'
        '<path d="M24 172h32l12-18 16 34 16-28 10 12h26"/>'
        '<path d="M156 24q32 10 48 36" stroke-dasharray="3 9"/>',
    ),
    "transport": (
        ("#eaf3fb", "#f8fbfe", "#628fb6"),
        '<rect x="22" y="65" width="40" height="90" rx="12"/>'
        '<rect x="178" y="65" width="40" height="90" rx="12"/>'
        '<path d="M62 92h116m-12-10 12 10-12 10M178 132H62m12-10-12 10 12 10"/>'
        '<rect x="82" y="80" width="20" height="24" rx="5" class="hero-art-fill"/>'
        '<rect x="132" y="120" width="20" height="24" rx="5" class="hero-art-fill"/>'
        '<path d="M36 83h12M36 99h12M192 129h12M192 145h12"/>',
    ),
    "source": (
        ("#f0eef7", "#fbfafe", "#9284af"),
        '<path d="M154 28H62q-12 0-12 12v140q0 12 12 12h116q12 0 12-12V64Z"/>'
        '<path d="M154 28v36h36M90 94l-20 19 20 19M150 94l20 19-20 19M130 84l-20 58M84 164h72"/>',
    ),
    "troubleshooting": (
        ("#faf3e5", "#fefcf7", "#b39a62"),
        '<circle cx="100" cy="94" r="57"/><path d="m141 135 55 55"/>'
        '<path d="M60 100h18l12-24 18 40 12-22h20M182 44h18M191 35v18"/>'
        '<path d="m190 178 12 12-12 12"/>',
    ),
    "references": (
        ("#f0f4e9", "#fbfcf8", "#929e72"),
        '<path d="M50 162H40q-12 0-12-12V38q0-12 12-12h100q12 0 12 12v8"/>'
        '<rect x="54" y="52" width="122" height="140" rx="12"/>'
        '<path d="M78 82h74M78 106h60M78 130h40"/>'
        '<circle cx="176" cy="166" r="31" class="hero-art-fill"/>'
        '<path d="m161 166 10 10 21-23"/>',
    ),
    "glossary": (
        ("#edf2f5", "#f9fbfc", "#8499a9"),
        '<path d="M120 66Q88 42 32 50v132q56-8 88 16 32-24 88-16V50q-56-8-88 16Z"/>'
        '<path d="M120 66v132M54 82q26 0 44 10M54 108q26 0 44 10M54 134q26 0 44 10'
        'M142 92q18-10 44-10M142 118q18-10 44-10M142 144q18-10 44-10"/>',
    ),
}


def hero_header(chapter_id):
    """Open a themed header with its inline, non-interactive illustration."""
    (start, end, ink), drawing = THEMES[chapter_id]
    if chapter_id == "environment":
        # Three aligned planes evoke the chapter's dependency layers.
        artwork = (
            '<span class="hero-mark environment-stack" aria-hidden="true">'
            '<span></span><span></span><span></span></span>'
        )
    else:
        artwork = (
            '<svg class="hero-mark" viewBox="0 0 240 220" fill="none" aria-hidden="true" focusable="false">'
            f'{drawing}</svg>'
        )
    return (
        f'<header class="document-hero" data-hero-theme="{chapter_id}" '
        f'style="--hero-from:{start};--hero-to:{end};--hero-ink:{ink}">'
        f'{artwork}'
    )
