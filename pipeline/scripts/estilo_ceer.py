"""Pasa el tablero de Presupuesto CABA a la estética del CEER (skill ceer-estetica, sección 7).
Uso: python3 estilo_ceer.py archivo.html [...]  (modifica en el lugar; es idempotente)."""
import sys, re, base64

LOGO_PATH = "M60.5 110Q31.6 110 15.8 95.8Q0 81.5 0 54.8Q0 28.8 14.4 14.4Q28.8 0 55.5 0Q71.9 0 83.7 6.4Q95.4 12.8 100.3 24.5L80.7 40.1Q76.3 33.2 69.5 29.4Q62.8 25.7 54.7 25.7Q42 25.7 34.9 33Q27.7 40.3 27.7 53.8Q27.7 68.7 36.9 76.5Q46 84.3 62.9 84.3Q70.1 84.3 77.2 83.6Q84.4 82.9 91.2 81.7L94 107Q85.9 108.8 77.3 109.4Q68.7 110 60.5 110ZM156.5 110Q129 110 114 95.8Q99 81.5 99 54.8Q99 28.8 111.8 14.4Q124.5 0 147.7 0Q170.4 0 182.8 13.3Q195.2 26.6 195.2 52Q195.2 59.2 194.6 65.7H116.8V46.9H168.6Q168.6 36.2 163.1 30.5Q157.7 24.8 147.9 24.8Q137.3 24.8 131.4 32.3Q125.6 39.9 125.6 53.8Q125.6 68.8 134.2 76.6Q142.9 84.4 158.9 84.4Q166.1 84.4 173.1 83.7Q180.1 82.9 187.4 81.6L190 107.2Q179.8 109 171.4 109.5Q163 110 156.5 110ZM255.5 110Q228 110 213 95.8Q198 81.5 198 54.8Q198 28.8 210.8 14.4Q223.5 0 246.7 0Q269.4 0 281.8 13.3Q294.2 26.6 294.2 52Q294.2 59.2 293.6 65.7H215.8V46.9H267.6Q267.6 36.2 262.1 30.5Q256.7 24.8 246.9 24.8Q236.3 24.8 230.4 32.3Q224.6 39.9 224.6 53.8Q224.6 68.8 233.2 76.6Q241.9 84.4 257.9 84.4Q265.1 84.4 272.1 83.7Q279.1 82.9 286.4 81.6L289 107.2Q278.8 109 270.4 109.5Q262 110 255.5 110ZM345.8 62.4 339.6 25.9H348.7Q350.3 0 375.8 0Q390.9 0 399 11.1Q407 22.2 407 43.1H380Q380 33.7 376.6 29.6Q373.1 25.5 365.5 25.5Q355.6 25.5 350.7 35.1Q345.8 44.7 345.8 62.4ZM296.4 108V84.8H370.6V108ZM318.8 108V2H341.8L345.8 32.4V108ZM300.4 25.2V2H340.4L342.4 25.2Z"
def svg(color, cursor):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 469 110" width="100%" height="100%" aria-hidden="true"><path fill="{color}" d="{LOGO_PATH}"/><rect fill="{cursor}" x="417" y="87" width="52" height="21"/></svg>'
LOGO_PNG_URI = "data:image/svg+xml;base64," + base64.b64encode(
    f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 469 110" width="469" height="110"><path fill="#2840a5" d="{LOGO_PATH}"/><rect fill="#d6810c" x="417" y="87" width="52" height="21"/></svg>'.encode()).decode()

FUENTES = '''<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/cascadia-code@5.3.0/index.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/cascadia-code@5.3.0/600.css">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/@fontsource/cascadia-code@5.3.0/700.css">'''

CSS = r'''
/* ===== CEER: estética de marca (skill ceer-estetica, sección 7). Va al final y pisa lo anterior. ===== */
:root:not(#ceer),:root:not(#ceer)[data-theme="dark"],:root:not(#ceer)[data-theme="light"]{
  --bg:#f6f7f9; --panel:#ffffff; --panel2:#f6f7f9; --line:#dfe1e5; --line2:#c4c7ce;
  --fg:#171a24; --fg2:#5d6069; --muted:#5d6069;
  --accent:#2840a5; --accent2:#2840a5; --accentbg:rgba(40,64,165,.08);
  --pos:#138282; --neg:#af3e30; --warn:#915c08;
  --proj:#d6810c; --proj2:#f2c78f; --hist1:#2840a5; --hist2:#c0d0f9; --hist3:#152461;
  --m1:#2840a5; --m2:#d6810c; --m3:#138282; --m4:#473a9a; --m5:#9c9ea5; --m6:#3c59c0; --m7:#a7a8df;
  --i1:#2840a5; --i2:#138282; --i3:#d6810c; --i4:#473a9a; --i5:#152461; --i6:#af3e30; --i7:#9c9ea5;
  --c1:#2840a5; --c2:#d6810c; --c3:#138282; --c4:#473a9a; --c5:#9c9ea5; --c6:#3c59c0; --c7:#915c08; --c8:#5d6069;
  --mono:"Cascadia Code","Cascadia Mono",Consolas,monospace;
  --font:"Inter",system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif;
  color-scheme:light;
}
body{margin:0;min-height:100vh;display:flex;flex-direction:column;background:#f6f7f9;color:#171a24;font-size:16px;line-height:1.5}
main{flex:1 0 auto;width:100%;padding-block:0 64px}
#themebtn{display:none!important}
.lead,.sub,.prom p,.conc li,.method p,.unitnote,.card .cap,.lupatxt,.eq p,.ctxt{text-align:left;hyphens:manual;-webkit-hyphens:manual}
/* cabecera */
.top{background:#fff;border-bottom:1px solid #dfe1e5}
.topin{min-height:64px;padding-block:0;gap:24px}
.marca-ceer{display:flex;align-items:baseline;gap:14px;text-decoration:none;color:#171a24;flex-shrink:0}
.marca-ceer .lg{display:block;width:102px;height:24px}
.marca-ceer .sp{align-self:center;width:1px;height:24px;background:#dfe1e5}
.marca-ceer .pr{font:600 20px/1 var(--font);white-space:nowrap}
.tabs button{font:400 14px var(--font);color:#5d6069;padding:21px 12px 19px;border-bottom:2px solid transparent}
.tabs button:hover{color:#171a24}
.tabs button[aria-selected="true"]{color:#171a24;font-weight:600;border-bottom-color:#2840a5}
.subbar{border-top:1px solid #dfe1e5;background:#fff}
.seg{border-color:#dfe1e5;background:#fff}
.seg button{color:#5d6069;border-right-color:#dfe1e5}
.seg button[aria-pressed="true"]{background:#2840a5;color:#fff}
select,input[type=search]{background:#fff;border-color:#dfe1e5;color:#171a24}
/* títulos: Cascadia Code Bold, descriptivos */
h1{font-family:var(--mono);font-weight:700;font-size:clamp(32px,4vw,44px);line-height:1.18;letter-spacing:-.01em;text-wrap:balance}
h1 em{font-style:normal}
h2{font-family:var(--mono);font-weight:700;font-size:26px;line-height:32px;letter-spacing:0;border-top:0;padding-top:0;margin-bottom:8px}
.card h3{font-family:var(--mono);font-weight:700;font-size:16px;line-height:22px;letter-spacing:0;border-bottom:0;padding-bottom:0;margin-bottom:2px}
.prom q{font-family:var(--mono);font-weight:700;font-size:17px;line-height:1.35;letter-spacing:0}
.lead{font-size:18px;line-height:28px;color:#5d6069;max-width:none}
.sub{font-size:16px;color:#5d6069}
/* recuadros blancos, sin bordes grises */
.card,.prom,.eq,.conc li{background:#fff;border:0}
.card{padding:24px}
.card .cap{font-size:14px;color:#5d6069}
.card .src{font-size:12px;color:#5d6069;margin-top:24px;display:flex;justify-content:space-between;align-items:baseline;gap:16px}
.card .src::after{content:"";flex-shrink:0;width:38px;height:9px;background:url("__LOGO_URI__") no-repeat center/contain}
/* indicadores grandes */
.kpis{gap:16px;border-top:0;background:transparent}
.kpi,.kpi:nth-child(odd),.kpi:nth-child(even){background:#fff;border:0;border-top:3px solid #171a24;padding:20px}
.kpi span{font-size:15px;line-height:22px;color:#5d6069;min-height:44px}
.kpi b{font-family:var(--mono);font-weight:600;font-size:clamp(24px,2.3vw,30px);line-height:1.2;margin-top:12px}
.kpi .ksub,.kpi small{font-family:var(--mono);font-size:13px}
.up{color:#2840a5}.dn{color:#af3e30}
.pill.ok{color:#138282;border-color:#138282}.pill.mid{color:#915c08;border-color:#915c08}.pill.bad{color:#af3e30;border-color:#af3e30}
.prom{border-top:3px solid #9c9ea5}
.prom.ok{border-top-color:#138282}.prom.mid{border-top-color:#d6810c}.prom.bad{border-top-color:#af3e30}
.eq{border-top:3px solid #171a24}
.conc li::before{color:#2840a5}
.minikpis,.tstrip,.pcap,.prom .facts{background:#dfe1e5;border-color:#dfe1e5}
.minikpis div,.tstrip div,.prom .facts div{background:#f6f7f9}
.dlbtn{color:#5d6069;border-color:#dfe1e5}
.dlbtn:hover{color:#2840a5;border-color:#2840a5}
.playbar button{background:#2840a5;color:#fff}
tr:hover td{background:#f6f7f9}
a{color:#2840a5}
.hero{border-bottom:0}
/* pie del sitio */
.banner{background:#2840a5;color:#fff;border-top:0;margin-top:0;flex-shrink:0}
.bl{flex-direction:row;align-items:baseline;gap:12px}
.bl .lg{display:block;width:119px;height:28px}
.bl span{font:400 15px var(--font);color:#fff}
.social a{color:#c0d0f9;border-color:#3c59c0}
.social a:hover{color:#fff;border-color:#fff}
@media (max-width:700px){.marca-ceer .pr{font-size:16px}.tabs button{padding:10px}}
'''

def transformar(s):
    if 'ceer-estetica' in s and 'marca-ceer' in s:
        return s, False
    # fuentes
    s = s.replace('<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=Cascadia+Code:wght@400;600;700&display=swap">',
                  '<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap">\n' + FUENTES, 1)
    # CSS al final del primer <style> grande (el que tiene :root)
    i = s.find('</style>', s.find('--bg:'))
    s = s[:i] + CSS.replace('__LOGO_URI__', LOGO_PNG_URI) + s[i:]
    # cabecera: logo + separador + producto
    s, n = re.subn(r'<img class="logo d" alt="CEER" src="[^"]*">\s*<img class="logo l" alt="CEER" src="[^"]*">',
        '<a class="marca-ceer" href="https://estudiosrenovacion.com/pages/ceer" aria-label="CEER"><span class="lg">' + svg('#2840a5', '#d6810c') +
        '</span><span class="sp" aria-hidden="true"></span><span class="pr">__PRODUCTO__</span></a>', s, count=1)
    # pie
    s, m = re.subn(r'<img class="blogo" alt="CEER" src="[^"]*">', '<span class="lg">' + svg('#ffffff', '#f7ac4d') + '</span>', s, count=1)
    # exportación PNG: usa el logo del CEER en vez de las imágenes de la cabecera
    s = s.replace("const logo=[...document.querySelectorAll('img.logo')].find(i=>i.offsetParent!==null);",
                  "const logo=window.CEER_LOGO||(window.CEER_LOGO=Object.assign(new Image(),{src:'" + LOGO_PNG_URI + "'}));")
    s = s.replace('<script id="data"', "<script>window.CEER_LOGO=Object.assign(new Image(),{src:'" + LOGO_PNG_URI + "'});</script>\n<script id=\"data\"", 1)
    s = s.replace('<style>', '<style>/* ceer-estetica */', 1)
    return s, (n, m)

if __name__ == '__main__':
    producto = {'seguridad': 'Seguridad CABA'}
    for f in sys.argv[1:]:
        s = open(f, encoding='utf-8').read()
        s2, info = transformar(s)
        pr = 'Seguridad CABA' if 'seg' in f else 'Presupuesto CABA 2027'
        s2 = s2.replace('__PRODUCTO__', pr)
        open(f, 'w', encoding='utf-8').write(s2)
        print(f, info, s2.count('—'))
