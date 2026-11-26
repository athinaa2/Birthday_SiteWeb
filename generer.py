"""Génère tulipes.svg : un bouquet de tulipes animé. Lancer :  python generer_tulipes.py"""
import math

# Couleurs : (clair, moyen, foncé)
PAL = [("#ffd9e8", "#f79ac0", "#e0679c"),   # 0 rose
       ("#efe6ff", "#c3acf5", "#9d80e6"),   # 1 lilas
       ("#ffffff", "#ffeaf3", "#f0c6da"),   # 2 blanc
       ("#ffbad4", "#f2709f", "#d44a82")]   # 3 rose profond
# Forme d'une tulipe (origine = base de la fleur, pointe vers le haut)
DOS    = "M-24 -6 C-30 -34 -22 -60 -8 -74 C0 -60 10 -60 8 -74 C22 -60 30 -34 24 -6 C12 6 -12 6 -24 -6Z"
GAUCHE = "M-24 -6 C-30 -34 -24 -58 -12 -70 C-6 -50 -2 -26 0 4 C-12 4 -20 0 -24 -6Z"
DROITE = "M24 -6 C30 -34 24 -58 12 -70 C6 -50 2 -26 0 4 C12 4 20 0 24 -6Z"
CENTRE = "M-15 -4 C-20 -34 -10 -62 0 -78 C10 -62 20 -34 15 -4 C8 6 -8 6 -15 -4Z"
BX, BY = 200, 430   # point où les tiges se rejoignent
# (x, y de la base de la fleur, taille, couleur) — de l'arrière vers l'avant
TULIPES = [(100,222,1.0,0),(300,220,1.0,1),(146,168,1.05,1),(254,166,1.05,2),(200,150,1.15,3),(172,222,.95,2),(228,220,.95,0)]

def tulipe(i, x, y, a, sc, p):
    d = PAL[p][2]
    st = f'stroke="{d}" stroke-opacity=".45" stroke-width=".8"'
    return (f'<g transform="translate({x} {y}) rotate({a:.1f}) scale({sc})"><g class="pousse" style="animation-delay:{1.7+i*.3:.1f}s">'
            f'<g class="sway" style="animation-delay:{-i*.8:.1f}s"><path d="{DOS}" fill="{d}" {st}/>'
            f'<path class="pg" d="{GAUCHE}" fill="url(#s{p})" {st} style="animation-delay:{2.1+i*.3:.1f}s"/>'
            f'<path class="pd" d="{DROITE}" fill="url(#s{p})" {st} style="animation-delay:{2.1+i*.3:.1f}s"/>'
            f'<path d="{CENTRE}" fill="url(#c{p})" {st}/>'
            f'<path d="M0 -76 C-5 -50 -5 -26 0 -2" fill="none" stroke="#fff" stroke-opacity=".5" stroke-width="1.6"/></g></g></g>')

def tige(i, x, y):
    cx, cy = BX + (x - BX) * .35, (BY + y) / 2
    a = math.degrees(math.atan2(x - cx, -(y - cy)))   # inclinaison de la fleur = direction de la tige
    return f'<path class="tige" pathLength="1" d="M{BX} {BY} Q{cx:.0f} {cy:.0f} {x} {y}" style="animation-delay:{i*.2:.1f}s"/>', a

defs = "".join(f'<linearGradient id="c{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{l}"/><stop offset="1" stop-color="{m}"/></linearGradient>'
                f'<linearGradient id="s{i}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{m}"/><stop offset="1" stop-color="{k}"/></linearGradient>'
                for i, (l, m, k) in enumerate(PAL))
defs += ('<linearGradient id="lf" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#6fb88a"/><stop offset="1" stop-color="#a8dcb5"/></linearGradient>'
         '<linearGradient id="pp" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ffe3ee"/></linearGradient>')

STYLE = """.tige{fill:none;stroke:#7bbf8e;stroke-width:5;stroke-linecap:round;stroke-dasharray:1;stroke-dashoffset:1;animation:grow 1.6s ease-out forwards}
@keyframes grow{to{stroke-dashoffset:0}}
.lf{fill:url(#lf);transform-origin:200px 430px;animation:lf 1.8s ease-out both}
@keyframes lf{from{transform:scale(.15);opacity:0}to{transform:scale(1);opacity:1}}
.pousse{animation:pousse 1.5s cubic-bezier(.2,.9,.3,1.2) both}
@keyframes pousse{from{transform:scale(.25);opacity:0}to{transform:scale(1);opacity:1}}
.pg{animation:og 1.5s ease-out both}.pd{animation:od 1.5s ease-out both}
@keyframes og{from{transform:rotate(14deg)}to{transform:rotate(0)}}
@keyframes od{from{transform:rotate(-14deg)}to{transform:rotate(0)}}
.sway{animation:sway 5s ease-in-out infinite alternate}
@keyframes sway{from{transform:rotate(-2.5deg)}to{transform:rotate(2.5deg)}}
.fall{opacity:0;transform-box:fill-box;transform-origin:center;animation:fall 8s linear infinite}
@keyframes fall{0%{transform:translate(0,-20px) rotate(0);opacity:0}10%,90%{opacity:.85}100%{transform:translate(40px,520px) rotate(220deg);opacity:0}}
.star{fill:#ffd76a;animation:tw 2.4s ease-in-out infinite}
@keyframes tw{0%,100%{opacity:.2;transform:scale(.5)}50%{opacity:1;transform:scale(1)}}
@media (prefers-reduced-motion:reduce){.sway,.star,.fall{animation:none}}"""

tiges, tetes = "", ""
for i, (x, y, sc, p) in enumerate(TULIPES):
    t, a = tige(i, x, y)
    tiges += t
    tetes += tulipe(i, x, y, a, sc, p)

feuilles_arriere = ('<path class="lf" d="M200 430 C150 380 105 310 92 220 C140 285 190 350 204 430Z"/>'
                    '<path class="lf" d="M200 430 C250 380 295 310 308 220 C260 285 210 350 196 430Z"/>')
feuilles_avant = ('<path class="lf" style="animation-delay:.3s" d="M196 430 C150 400 112 360 82 300 C132 330 178 372 202 430Z"/>'
                  '<path class="lf" style="animation-delay:.3s" d="M204 430 C250 400 288 360 318 300 C268 330 222 372 198 430Z"/>')
papier = ('<polygon points="96,336 304,336 218,500 182,500" fill="#f3eaff" stroke="#d9c8ff"/>'
          '<polygon points="112,360 288,360 214,500 186,500" fill="url(#pp)" stroke="#f3c9dc" stroke-width="1.5"/>'
          '<path d="M160 362 L194 498 M240 362 L206 498" stroke="#f3c9dc" stroke-width="1.5" fill="none" opacity=".7"/>')
ruban = ('<path d="M125 386 Q200 400 275 386 L266 404 Q200 418 134 404Z" fill="#e0679c"/>'
         '<g fill="#e0679c"><ellipse cx="176" cy="396" rx="24" ry="12" transform="rotate(-20 176 396)"/><ellipse cx="224" cy="396" rx="24" ry="12" transform="rotate(20 224 396)"/>'
         '<path d="M196 408 C186 440 176 462 160 480 L176 478 C186 468 196 446 202 412Z M204 408 C214 440 224 462 240 480 L224 478 C214 468 204 446 198 412Z"/></g>'
         '<circle cx="200" cy="402" r="8" fill="#c94a85"/>')
etoile = "M0 -9 L2.5 -2.5 L9 0 L2.5 2.5 L0 9 L-2.5 2.5 L-9 0 L-2.5 -2.5Z"
etoiles = "".join(f'<g transform="translate({x} {y})"><path class="star" d="{etoile}" style="animation-delay:{d}s"/></g>'
                  for x, y, d in [(44,80,0),(358,96,.8),(30,190,1.6),(372,200,2.2)])
petales = "".join(f'<ellipse class="fall" cx="{x}" cy="0" rx="7" ry="4" fill="#f79ac0" style="animation-delay:{d}s"/>' for x, d in [(60,3),(340,5),(220,7)])

svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 400 500"><style>{STYLE}</style><defs>{defs}</defs>'
       + feuilles_arriere + tiges + tetes + feuilles_avant + papier + ruban + petales + etoiles + '</svg>')
open("tulipes.svg", "w", encoding="utf-8").write(svg)
print("OK")