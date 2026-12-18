import math
W, H = 1000, 920
out = []
a = out.append
cid = [0]

def window(x, y, w, h, title, sub=None):
    cid[0] += 1
    c = f"c{cid[0]}"
    a(f'<clipPath id="{c}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9"/></clipPath>')
    a(f'<g filter="url(#shadow)">')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="url(#body)" stroke="#BFE9FF" stroke-opacity="0.55"/>')
    a('</g>')
    a(f'<g clip-path="url(#{c})">')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="36" fill="url(#bar)"/>')
    a(f'<rect x="{x}" y="{y}" width="{w}" height="17" fill="#FFFFFF" fill-opacity="0.16"/>')
    a(f'<polygon points="{x},{y+36} {x+w*0.55},{y+36} {x+w*0.25},{y+h} {x},{y+h}" fill="#FFFFFF" fill-opacity="0.045"/>')
    a(f'<polygon points="{x+w*0.62},{y+36} {x+w*0.78},{y+36} {x+w*0.5},{y+h} {x+w*0.34},{y+h}" fill="#FFFFFF" fill-opacity="0.03"/>')
    a('</g>')
    a(f'<line x1="{x+1}" y1="{y+36}" x2="{x+w-1}" y2="{y+36}" stroke="#0B2E45" stroke-opacity="0.8"/>')
    a(f'<text x="{x+16}" y="{y+24}" font-size="16" font-weight="600" fill="#FFFFFF" filter="url(#tglow)">{title}</text>')
    if sub:
        a(f'<text x="{x+16+len(title)*9.2+10}" y="{y+24}" font-size="12" fill="#BFE6FF" fill-opacity="0.8">{sub}</text>')
    bx = x + w - 92
    a(f'<rect x="{bx}" y="{y+4}" width="86" height="20" rx="4" fill="#0B2E45" fill-opacity="0.35" stroke="#BFE9FF" stroke-opacity="0.5"/>')
    a(f'<rect x="{bx+1}" y="{y+5}" width="26" height="18" rx="3" fill="url(#cap)"/>')
    a(f'<rect x="{bx+28}" y="{y+5}" width="26" height="18" rx="3" fill="url(#cap)"/>')
    a(f'<rect x="{bx+55}" y="{y+5}" width="30" height="18" rx="3" fill="url(#close)"/>')
    a(f'<rect x="{bx+9}" y="{y+16}" width="9" height="3" fill="#fff"/>')
    a(f'<rect x="{bx+37}" y="{y+10}" width="10" height="8" fill="none" stroke="#fff" stroke-width="1.6"/>')
    a(f'<path d="M{bx+64} {y+10} l11 9 m0 -9 l-11 9" stroke="#fff" stroke-width="2"/>')

def folder(x, y, badge="#4AA8E8"):
    a(f'<path d="M{x} {y+6} q0 -4 4 -4 h14 l5 5 h19 q4 0 4 4 v26 q0 4 -4 4 h-38 q-4 0 -4 -4z" fill="#C98E24"/>')
    a(f'<rect x="{x}" y="{y+12}" width="46" height="28" rx="4" fill="url(#fold)"/>')
    a(f'<rect x="{x+2}" y="{y+13}" width="42" height="5" rx="2" fill="#fff" fill-opacity="0.5"/>')
    a(f'<rect x="{x+28}" y="{y+20}" width="14" height="14" rx="3" fill="{badge}" stroke="#fff" stroke-opacity="0.8"/>')

# ---------- defs ----------
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Segoe UI, Tahoma, Helvetica, Arial, sans-serif">')
a('''<defs>
<linearGradient id="wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#06182A"/><stop offset="0.55" stop-color="#0A2E3F"/><stop offset="1" stop-color="#0B3B2F"/></linearGradient>
<linearGradient id="body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1B5C84" stop-opacity="0.78"/><stop offset="1" stop-color="#0B2F47" stop-opacity="0.88"/></linearGradient>
<linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#6DC0F0"/><stop offset="0.5" stop-color="#2F86BE"/><stop offset="0.5" stop-color="#1F6FA8"/><stop offset="1" stop-color="#2C86BE"/></linearGradient>
<linearGradient id="cap" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#9AD8F8"/><stop offset="0.5" stop-color="#4E9ED2"/><stop offset="0.5" stop-color="#2E7FB8"/><stop offset="1" stop-color="#5BB0E0"/></linearGradient>
<linearGradient id="close" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6A79B"/><stop offset="0.5" stop-color="#D8523E"/><stop offset="0.5" stop-color="#C0301E"/><stop offset="1" stop-color="#E0654E"/></linearGradient>
<linearGradient id="fold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFE9A3"/><stop offset="1" stop-color="#E7AE3C"/></linearGradient>
<linearGradient id="orb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#A8FBA8"/><stop offset="0.5" stop-color="#37B34A"/><stop offset="1" stop-color="#0E6B24"/></linearGradient>
<radialGradient id="orbglow"><stop offset="0" stop-color="#7CFF9A" stop-opacity="0.9"/><stop offset="1" stop-color="#7CFF9A" stop-opacity="0"/></radialGradient>
<linearGradient id="chev" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.55"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.1"/></linearGradient>
<linearGradient id="row" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.16"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.04"/></linearGradient>
<linearGradient id="rib1" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#2AA9E0" stop-opacity="0"/><stop offset="0.5" stop-color="#4CE38E" stop-opacity="0.65"/><stop offset="1" stop-color="#2AA9E0" stop-opacity="0"/></linearGradient>
<linearGradient id="rib2" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7C6CF0" stop-opacity="0"/><stop offset="0.5" stop-color="#34C6E8" stop-opacity="0.5"/><stop offset="1" stop-color="#7C6CF0" stop-opacity="0"/></linearGradient>
<linearGradient id="task" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4A7FA0" stop-opacity="0.9"/><stop offset="0.5" stop-color="#143B57" stop-opacity="0.95"/><stop offset="1" stop-color="#06202F"/></linearGradient>
<linearGradient id="tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF" stop-opacity="0.35"/><stop offset="0.5" stop-color="#FFFFFF" stop-opacity="0.05"/><stop offset="0.5" stop-color="#000000" stop-opacity="0.15"/><stop offset="1" stop-color="#FFFFFF" stop-opacity="0.12"/></linearGradient>
<linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset="0.5" stop-color="#fff" stop-opacity="0.5"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<filter id="shadow" x="-10%" y="-10%" width="120%" height="125%"><feDropShadow dx="0" dy="6" stdDeviation="7" flood-color="#000" flood-opacity="0.55"/></filter>
<filter id="tglow" x="-10%" y="-40%" width="120%" height="190%"><feDropShadow dx="0" dy="0" stdDeviation="2.2" flood-color="#0A2E45" flood-opacity="0.95"/></filter>
<filter id="blur8"><feGaussianBlur stdDeviation="9"/></filter>
</defs>''')

# ---------- wallpaper ----------
a(f'<rect width="{W}" height="{H}" rx="14" fill="url(#wall)"/>')
a('<g filter="url(#blur8)" opacity="0.9">')
a('<path d="M-100 260 C150 120 350 380 600 240 S900 120 1100 220 L1100 330 C900 230 750 360 520 350 S120 230 -100 380Z" fill="url(#rib1)"><animateTransform attributeName="transform" type="translate" values="0 0;40 14;0 0" dur="9s" repeatCount="indefinite"/></path>')
a('<path d="M-100 520 C200 420 400 640 700 520 S950 430 1100 520 L1100 600 C900 520 700 700 450 640 S100 560 -100 640Z" fill="url(#rib2)"><animateTransform attributeName="transform" type="translate" values="0 0;-50 -10;0 0" dur="11s" repeatCount="indefinite"/></path>')
a('<path d="M-100 760 C200 700 450 820 720 740 S950 700 1100 760 L1100 840 C900 780 700 880 450 850 S100 790 -100 860Z" fill="url(#rib1)" opacity="0.7"><animateTransform attributeName="transform" type="translate" values="0 0;30 -12;0 0" dur="13s" repeatCount="indefinite"/></path>')
a('</g>')
import random
random.seed(7)
for i in range(26):
    sx, sy, r = random.randint(15, 985), random.randint(10, 820), random.choice([1.2, 1.6, 2.2])
    d = random.choice([3, 4, 5, 6]); b = random.random() * 4
    a(f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="#CFF3FF"><animate attributeName="opacity" values="0.1;0.9;0.1" dur="{d}s" begin="{b:.1f}s" repeatCount="indefinite"/></circle>')

# ---------- header ----------
window(20, 20, 960, 130, "Welcome", "viczx1 : AI, 3D and Software")
a('<circle cx="105" cy="102" r="60" fill="url(#orbglow)"><animate attributeName="r" values="52;66;52" dur="3.2s" repeatCount="indefinite"/></circle>')
a('<circle cx="105" cy="102" r="40" fill="url(#orb)" stroke="#E8FFE8" stroke-width="3"/>')
a('<ellipse cx="105" cy="84" rx="30" ry="15" fill="#fff" fill-opacity="0.55"/>')
a('<ellipse cx="105" cy="132" rx="22" ry="7" fill="#C8FFC8" fill-opacity="0.35"/>')
a('<text x="175" y="102" font-size="42" font-weight="600" fill="#fff" filter="url(#tglow)">Welcome, viczx1</text>')
a('<text x="177" y="132" font-size="18" fill="#CFEBFF">AI  •  3D  •  Software</text>')
a('<rect x="790" y="100" width="150" height="34" rx="17" fill="#0B3B22" stroke="#6BE58F"/><rect x="792" y="102" width="146" height="14" rx="7" fill="#fff" fill-opacity="0.12"/>')
a('<circle cx="812" cy="117" r="7" fill="#6BE58F"><animate attributeName="opacity" values="1;0.35;1" dur="2s" repeatCount="indefinite"/></circle>')
a('<text x="828" y="123" font-size="16" fill="#C9F8D8">Online</text>')
a('<g clip-path="url(#c1)"><rect x="-300" y="56" width="260" height="94" fill="url(#shine)" opacity="0.6"><animate attributeName="x" values="-300;1000" dur="5s" repeatCount="indefinite"/></rect></g>')

# ---------- programs ----------
window(20, 170, 560, 350, "Programs", "Selected projects")
progs = [("viczx-sculpt", "Text-to-3D engine for AI agents  -  Rust, MCP, glTF", "#4AA8E8"),
         ("IndicMaxxer", "Indic language project  -  Jupyter", "#8E6BE0"),
         ("IndicMaxxer-2Bv1", "Indic language project, v1  -  Jupyter", "#8E6BE0"),
         ("OpsLens", "Python tooling  -  MIT licence", "#3A8FD0"),
         ("skillmaxxing", "Skills project", "#4CC27A")]
for i, (n, d, col) in enumerate(progs):
    ry = 170 + 46 + i * 60
    a(f'<rect x="36" y="{ry}" width="528" height="52" rx="7" fill="url(#row)" stroke="#BFE9FF" stroke-opacity="0.25"/>')
    if i == 0:
        a(f'<rect x="36" y="{ry}" width="528" height="52" rx="7" fill="#7FD3FF" fill-opacity="0.12"><animate attributeName="fill-opacity" values="0.06;0.2;0.06" dur="3s" repeatCount="indefinite"/></rect>')
    folder(48, ry + 6, col)
    a(f'<text x="108" y="{ry+23}" font-size="17" font-weight="600" fill="#fff">{n}</text>')
    a(f'<text x="108" y="{ry+41}" font-size="12.5" fill="#B9DFF5">{d}</text>')
    a(f'<circle cx="538" cy="{ry+26}" r="14" fill="#0A2740" stroke="#BFE9FF" stroke-opacity="0.8"/><circle cx="538" cy="{ry+26}" r="12" fill="url(#chev)"/>')
    a(f'<path d="M534 {ry+20} l7 6 l-7 6" stroke="#fff" stroke-width="2.2" fill="none"/>')

# ---------- languages ----------
window(600, 170, 380, 160, "Languages", "by repository bytes")
segs = [("Rust", 37.59, "#E39B6B"), ("Python", 26.33, "#3A78B8"), ("Jupyter", 17.82, "#E0612C"), ("JavaScript", 15.17, "#F2DC4A"), ("TypeScript", 1.92, "#2F74C0"), ("HTML", 1.17, "#E44D26")]
bx = 620; bw = 340
a(f'<rect x="{bx}" y="222" width="{bw}" height="16" rx="8" fill="#031521" stroke="#BFE9FF" stroke-opacity="0.4"/>')
a('<clipPath id="lbar"><rect x="620" y="222" width="340" height="16" rx="8"/></clipPath><g clip-path="url(#lbar)">')
cx = bx
for n, p, col in segs:
    sw = bw * p / 100
    a(f'<rect x="{cx:.1f}" y="222" width="{sw:.1f}" height="16" fill="{col}"/>')
    cx += sw
a('<rect x="620" y="222" width="340" height="7" fill="#fff" fill-opacity="0.3"/>')
a('<rect x="-80" y="222" width="80" height="16" fill="url(#shine)"><animate attributeName="x" values="-80;960" dur="4s" repeatCount="indefinite"/></rect></g>')
for i, (n, p, col) in enumerate(segs):
    lx = 622 + (i % 2) * 175; ly = 262 + (i // 2) * 21
    a(f'<circle cx="{lx}" cy="{ly-4}" r="5" fill="{col}"/><text x="{lx+12}" y="{ly}" font-size="13" fill="#E3F4FF">{n}  <tspan fill="#9ACBEA">{p}%</tspan></text>')

# ---------- stat tiles ----------
window(600, 350, 380, 170, "GitHub activity", "snapshot")
tiles = [("15", "Stars", "#F2C94C"), ("97", "Commits / yr", "#5BE38A"), ("7", "Repositories", "#52B6F0")]
for i, (v, l, col) in enumerate(tiles):
    tx = 616 + i * 120
    a(f'<rect x="{tx}" y="398" width="112" height="104" rx="10" fill="#0A2740" stroke="{col}" stroke-opacity="0.6"/><rect x="{tx}" y="398" width="112" height="104" rx="10" fill="url(#tile)"/>')
    a(f'<text x="{tx+56}" y="450" font-size="38" font-weight="600" fill="{col}" text-anchor="middle" filter="url(#tglow)">{v}</text>')
    a(f'<text x="{tx+56}" y="478" font-size="13" fill="#D4EEFF" text-anchor="middle">{l}</text>')
    a(f'<rect x="{tx+14}" y="488" width="84" height="4" rx="2" fill="{col}" fill-opacity="0.35"><animate attributeName="fill-opacity" values="0.2;0.7;0.2" dur="{3+i}s" repeatCount="indefinite"/></rect>')

# ---------- toolkit ----------
window(20, 540, 560, 150, "Development toolkit", "what I build with")
tk = [("Rust", "Rs", "#B7410E"), ("Python", "Py", "#2F6FA8"), ("Jupyter", "Jp", "#E36A1F"), ("Blender", "Bl", "#E87D0D"), ("WebAssembly", "WA", "#654FF0")]
for i, (n, g, col) in enumerate(tk):
    tx = 36 + i * 107
    a(f'<rect x="{tx}" y="588" width="98" height="92" rx="9" fill="#0A2740" stroke="#BFE9FF" stroke-opacity="0.45"/><rect x="{tx}" y="588" width="98" height="92" rx="9" fill="url(#tile)"/>')
    a(f'<rect x="{tx+27}" y="597" width="44" height="44" rx="11" fill="{col}" stroke="#fff" stroke-opacity="0.8"/><rect x="{tx+30}" y="599" width="38" height="17" rx="8" fill="#fff" fill-opacity="0.35"/>')
    a(f'<text x="{tx+49}" y="628" font-size="19" font-weight="700" fill="#fff" text-anchor="middle">{g}</text>')
    a(f'<text x="{tx+49}" y="666" font-size="12.5" fill="#E3F4FF" text-anchor="middle">{n}</text>')

# ---------- clock gadget ----------
window(600, 540, 180, 150, "Clock")
ccx, ccy, cr = 690, 620, 54
a(f'<circle cx="{ccx}" cy="{ccy}" r="{cr+3}" fill="#C9D6DF"/><circle cx="{ccx}" cy="{ccy}" r="{cr}" fill="#F4F9FC"/><circle cx="{ccx}" cy="{ccy}" r="{cr}" fill="none" stroke="#7F98A8" stroke-width="2"/>')
for k in range(12):
    ang = k * 30 * math.pi / 180
    x1, y1 = ccx + math.sin(ang) * (cr - 4), ccy - math.cos(ang) * (cr - 4)
    x2, y2 = ccx + math.sin(ang) * (cr - (11 if k % 3 == 0 else 7)), ccy - math.cos(ang) * (cr - (11 if k % 3 == 0 else 7))
    a(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" stroke="#2B4658" stroke-width="{2.4 if k%3==0 else 1.2}"/>')
a(f'<line x1="{ccx}" y1="{ccy}" x2="{ccx}" y2="{ccy-28}" stroke="#16313F" stroke-width="4" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="0 {ccx} {ccy}" to="360 {ccx} {ccy}" dur="43200s" repeatCount="indefinite"/></line>')
a(f'<line x1="{ccx}" y1="{ccy}" x2="{ccx}" y2="{ccy-40}" stroke="#16313F" stroke-width="3" stroke-linecap="round"><animateTransform attributeName="transform" type="rotate" from="60 {ccx} {ccy}" to="420 {ccx} {ccy}" dur="3600s" repeatCount="indefinite"/></line>')
a(f'<line x1="{ccx}" y1="{ccy+10}" x2="{ccx}" y2="{ccy-46}" stroke="#D23B2A" stroke-width="1.5"><animateTransform attributeName="transform" type="rotate" from="0 {ccx} {ccy}" to="360 {ccx} {ccy}" dur="60s" repeatCount="indefinite"/></line>')
a(f'<circle cx="{ccx}" cy="{ccy}" r="3.5" fill="#D23B2A"/>')
a(f'<path d="M{ccx-48} {ccy-10} A50 50 0 0 1 {ccx+48} {ccy-10} A58 30 0 0 0 {ccx-48} {ccy-10}Z" fill="#fff" fill-opacity="0.35"/>')

# ---------- system monitor ----------
window(800, 540, 180, 150, "System")
a('<rect x="814" y="588" width="152" height="86" rx="5" fill="#04160F" stroke="#3FB86B" stroke-opacity="0.6"/>')
for gx in range(814 + 19, 966, 19):
    a(f'<line x1="{gx}" y1="588" x2="{gx}" y2="674" stroke="#1E5E3A" stroke-width="0.7"/>')
for gy in range(588 + 17, 674, 17):
    a(f'<line x1="814" y1="{gy}" x2="966" y2="{gy}" stroke="#1E5E3A" stroke-width="0.7"/>')
f = ["M814 660 L833 650 L852 655 L871 630 L890 645 L909 620 L928 640 L947 628 L966 636 L966 674 L814 674Z",
     "M814 650 L833 640 L852 648 L871 640 L890 622 L909 645 L928 625 L947 640 L966 630 L966 674 L814 674Z",
     "M814 660 L833 650 L852 655 L871 630 L890 645 L909 620 L928 640 L947 628 L966 636 L966 674 L814 674Z"]
a(f'<path d="{f[0]}" fill="#3FE07A" fill-opacity="0.45" stroke="#6BFFA0" stroke-width="1.6"><animate attributeName="d" values="{";".join(f)}" dur="4s" repeatCount="indefinite"/></path>')
a('<circle cx="828" cy="605" r="5" fill="#6BFFA0"><animate attributeName="opacity" values="1;0.3;1" dur="1.6s" repeatCount="indefinite"/></circle><text x="840" y="609" font-size="11" fill="#9DF5BC">all systems online</text>')

# ---------- now building ----------
window(20, 710, 560, 120, "Now building", "current focus")
items = [("viczx-sculpt : refinements", True), ("IndicMaxxer : new work", False), ("Tooling and experiments", False)]
for i, (t, done) in enumerate(items):
    iy = 772 + i * 20
    a(f'<rect x="40" y="{iy-13}" width="17" height="17" rx="3" fill="#0A2740" stroke="{"#5BE38A" if done else "#8CD3F5"}" stroke-width="1.6"/>')
    if done:
        a(f'<path d="M43 {iy-4} l4 4 l8 -10" stroke="#5BE38A" stroke-width="2.2" fill="none"/>')
    a(f'<text x="68" y="{iy}" font-size="15" fill="#E8F6FF">{t}</text>')
# progress bar
a('<rect x="330" y="772" width="220" height="18" rx="9" fill="#031521" stroke="#BFE9FF" stroke-opacity="0.5"/>')
a('<clipPath id="pg"><rect x="330" y="772" width="220" height="18" rx="9"/></clipPath><g clip-path="url(#pg)"><rect x="330" y="772" width="150" height="18" fill="#3BC55F"/><rect x="330" y="772" width="150" height="8" fill="#fff" fill-opacity="0.35"/><rect x="300" y="772" width="50" height="18" fill="url(#shine)"><animate attributeName="x" values="290;480" dur="2.4s" repeatCount="indefinite"/></rect></g>')
a('<text x="330" y="815" font-size="12" fill="#B9DFF5">always shipping</text>')

# ---------- connect ----------
window(600, 710, 380, 120, "Connect", "find me online")
a('<rect x="618" y="760" width="170" height="52" rx="9" fill="#0A2740" stroke="#BFE9FF" stroke-opacity="0.6"/><rect x="618" y="760" width="170" height="52" rx="9" fill="url(#tile)"/>')
a('<circle cx="646" cy="786" r="14" fill="#fff"/><circle cx="646" cy="786" r="14" fill="none" stroke="#0D1117" stroke-width="2"/><path d="M641 797 v-5 c-4 1 -5 -2 -6 -3 M652 797 v-5 c0-2 1-3 1-4 c3 0 5 -2 5 -6 c0-1 0-2 -1-3 c1-2 0-3 0-3 c-2 0-3 1-4 1 c-2 -1 -5 -1 -7 0 c-1 0 -2 -1 -4 -1 c0 0 -1 1 0 3 c-1 1 -1 2 -1 3 c0 4 3 6 6 6 c-1 1 -1 2 -1 3" stroke="#0D1117" stroke-width="1.6" fill="none"/>')
a('<text x="670" y="790" font-size="16" font-weight="600" fill="#fff">GitHub</text>')
a('<text x="800" y="779" font-size="13" fill="#B9DFF5">github.com/viczx1</text>')
a('<text x="800" y="800" font-size="12" fill="#8AC4E6">7 repositories</text>')

# ---------- taskbar ----------
a(f'<rect x="20" y="850" width="960" height="52" rx="10" fill="url(#task)" stroke="#BFE9FF" stroke-opacity="0.5"/>')
a(f'<rect x="21" y="851" width="958" height="22" rx="9" fill="#fff" fill-opacity="0.12"/>')
a('<circle cx="62" cy="876" r="30" fill="url(#orbglow)"><animate attributeName="opacity" values="0.4;1;0.4" dur="3s" repeatCount="indefinite"/></circle>')
a('<circle cx="62" cy="876" r="22" fill="url(#orb)" stroke="#E8FFE8" stroke-width="2"/><ellipse cx="62" cy="868" rx="15" ry="8" fill="#fff" fill-opacity="0.55"/>')
for i, (t, col) in enumerate([("Programs", "#7FD3FF"), ("Toolkit", "#7FD3FF"), ("System", "#7FD3FF")]):
    tx = 110 + i * 140
    a(f'<rect x="{tx}" y="858" width="130" height="36" rx="6" fill="#fff" fill-opacity="0.1" stroke="#BFE9FF" stroke-opacity="0.45"/><rect x="{tx}" y="858" width="130" height="16" rx="6" fill="#fff" fill-opacity="0.14"/>')
    if i == 0:
        a(f'<rect x="{tx}" y="858" width="130" height="36" rx="6" fill="#7FD3FF" fill-opacity="0.25"><animate attributeName="fill-opacity" values="0.1;0.35;0.1" dur="2.6s" repeatCount="indefinite"/></rect>')
    a(f'<text x="{tx+65}" y="881" font-size="14" fill="#fff" text-anchor="middle">{t}</text>')
a('<rect x="860" y="858" width="108" height="36" rx="6" fill="#031521" fill-opacity="0.55" stroke="#BFE9FF" stroke-opacity="0.3"/>')
a('<circle cx="880" cy="876" r="5" fill="#6BE58F"><animate attributeName="opacity" values="1;0.3;1" dur="2s" repeatCount="indefinite"/></circle>')
a('<text x="896" y="881" font-size="14" fill="#E8F6FF">viczx1</text>')
a('</svg>')
open("dashboard.svg", "w", encoding="utf-8").write("\n".join(out))
print(len("\n".join(out)))
