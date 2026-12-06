# -*- coding: utf-8 -*-
"""Hafta 11 destesinin ortak stili ve yardımcıları (Hafta 10 düzeniyle aynı).

Slaytlar hafta11_builder.py içindedir; bu dosya yalnız görünümü ve HTML parçalarını üretir.
"""
from pathlib import Path
from html import escape as e
import base64, re, sys

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "slaytlar" / "varliklar" / "hafta11"
BASE = (ROOT / "slaytlar" / "hafta07.html").read_text(encoding="utf-8")
base_style = re.search(r"<style>(.*?)</style>", BASE, re.S).group(1)

TEAL, BLUE, RED, GOLD, PURPLE, INK, MUTED, PANEL, LINE = (
    "#5ee6c5", "#8ec5ff", "#ff8f8f", "#e4cf8c", "#ccadff", "#eef4f9", "#aebed0", "#152638", "#35465b")

style = base_style + r'''
/* ---------- Hafta 10 destesinden devralınan düzen ---------- */
.sheet{--accent:#5ee6c5;padding:70px 110px 128px;display:flex;flex-direction:column}
.sheet>header{flex:none}.sheet>.content{flex:1;min-height:0;justify-content:center}
.sheet.fitting>.content{justify-content:flex-start}
.sheet>.content>*{flex-shrink:0}
.a1{--accent:#5ee6c5}.a2{--accent:#ccadff}.a3{--accent:#ff8f8f}.a4{--accent:#e4cf8c}
.footer{left:110px;right:110px}.refs{left:110px;right:110px;bottom:76px;gap:8px 26px}
.refs a{font-size:17px}.refs a:before{content:"↗ ";color:var(--accent)}
header{margin-bottom:30px}
.kicker{font-size:21px;letter-spacing:3.5px;text-transform:uppercase;color:var(--accent);font-weight:700;margin-bottom:14px;display:flex;gap:14px;align-items:center}
.kicker i{font-style:normal;background:var(--accent);color:#0c1724;border-radius:6px;padding:3px 11px;letter-spacing:1.5px}
h2{font-size:56px;margin:0;max-width:1640px}
.content{gap:26px}
b,strong{font-weight:700}.hl{color:var(--accent)}.red{color:#ff8f8f}.green{color:#5ee6c5}.gold{color:#e4cf8c}.blue{color:#8ec5ff}.purple{color:#ccadff}.muted{color:#aebed0}
.split{display:grid;gap:54px;align-items:center}
.s55{grid-template-columns:1fr 1fr}.s64{grid-template-columns:1.45fr 1fr}.s46{grid-template-columns:1fr 1.45fr}.s73{grid-template-columns:2fr 1fr}.s37{grid-template-columns:1fr 2fr}
.top{align-items:start}
figure{margin:0}
figure.paper{background:#fff;border-radius:14px;padding:20px 22px;box-shadow:0 20px 55px rgba(0,0,0,.5)}
figure.paper img{display:block;width:100%;max-height:var(--mh,560px);object-fit:contain}
figure.photo{border-radius:14px;overflow:hidden;border:1.5px solid #35465b;box-shadow:0 20px 55px rgba(0,0,0,.5);background:#0a1320}
figure.photo img{display:block;width:100%;max-height:var(--mh,560px);object-fit:cover}
.cap{font-size:20px;line-height:1.35;color:#97acc2;margin-top:12px}
.cap b{color:#dce7ef;font-weight:500}
.facts{display:flex;flex-direction:column;gap:18px}
.fact{display:grid;grid-template-columns:auto 1fr;gap:22px;align-items:center;background:#152638;border:1.5px solid #35465b;border-left:6px solid var(--accent);border-radius:12px;padding:18px 24px}
.fact>b{font-size:44px;color:var(--accent);line-height:1;white-space:nowrap;font-weight:700}
.fact span{font-size:26px;line-height:1.32;color:#eef4f9}
.fact.t>b{font-size:26px;letter-spacing:1.5px;text-transform:uppercase;min-width:150px}
.lesson{display:flex;gap:22px;align-items:center;background:linear-gradient(90deg,rgba(255,255,255,.07),rgba(255,255,255,.02));border:1.5px solid var(--accent);border-radius:14px;padding:20px 28px;font-size:30px;line-height:1.35;color:#eef4f9}
.lesson:before{content:attr(data-tag);flex:none;font-size:19px;letter-spacing:2.5px;text-transform:uppercase;font-weight:700;color:#0c1724;background:var(--accent);border-radius:7px;padding:6px 12px}
.lesson.notag:before{display:none}
.txt p{font-size:29px;line-height:1.42;margin:0 0 18px}.txt p:last-child{margin:0}
.txt ul{font-size:28px;line-height:1.4;padding-left:30px}.txt li{padding:7px 0}.txt li::marker{color:var(--accent)}
.big{font-size:40px!important;line-height:1.3!important;color:#eef4f9}
/* chat */
.chat{display:flex;flex-direction:column;gap:14px;background:#0a1320;border:1.5px solid #35465b;border-radius:18px;padding:24px 26px}
.chat .hd{font-size:19px;letter-spacing:2px;text-transform:uppercase;color:#97acc2;display:flex;gap:9px;align-items:center;margin-bottom:2px}
.chat .hd:before{content:"";width:11px;height:11px;border-radius:50%;background:#5ee6c5}
.bub{max-width:88%;padding:14px 20px;border-radius:18px;font-size:24px;line-height:1.36}
.bub small{display:block;font-size:16px;letter-spacing:1.6px;text-transform:uppercase;opacity:.75;margin-bottom:4px}
.bub.u{align-self:flex-end;background:#2b5fb8;color:#fff;border-bottom-right-radius:5px}
.bub.b{align-self:flex-start;background:#22364c;color:#eef4f9;border-bottom-left-radius:5px}
.bub.x{align-self:flex-start;background:#3b2530;border:1.5px solid #ff8f8f;color:#ffd9d9;border-bottom-left-radius:5px}
.bub em{font-style:normal;color:#ffe08a;font-weight:700}
/* gazete kupürü */
.clips{display:grid;grid-template-columns:repeat(3,1fr);gap:26px 30px}
.clip{background:#f3eee3;color:#16202c;border-radius:6px;padding:22px 26px 20px;box-shadow:0 16px 40px rgba(0,0,0,.5);transform:rotate(var(--r,0deg));display:flex;flex-direction:column;gap:10px;min-height:215px}
.clip .o{font:700 18px 'Lesson Sans',Arial;letter-spacing:2.5px;text-transform:uppercase;color:#b3261e;display:flex;justify-content:space-between}
.clip .o span{color:#5b6673;letter-spacing:1px;font-weight:400}
.clip .h{font:700 31px/1.2 Georgia,'Times New Roman',serif;color:#16202c}
.clip .t{font-size:20px;line-height:1.35;color:#44505d;margin-top:auto;border-top:1px solid #cfc7b6;padding-top:9px}
.clip.one{min-height:0}.clip.one .h{font-size:34px}
/* terminal / kod */
.term{background:#0a1320;border:1.5px solid #35465b;border-radius:14px;overflow:hidden;box-shadow:0 18px 45px rgba(0,0,0,.45)}
.term .bar{display:flex;gap:9px;align-items:center;padding:13px 18px;background:#16273a;border-bottom:1px solid #35465b;font-size:18px;color:#97acc2}
.term .bar i{width:13px;height:13px;border-radius:50%;background:#ff6b6b}.term .bar i+i{background:#f2c94c}.term .bar i+i+i{background:#5ee6c5}
.term .bar span{margin-left:10px;letter-spacing:.5px}
.term pre{padding:20px 24px;font-size:var(--fs,23px);line-height:1.5;white-space:pre;overflow:hidden;color:#dce7ef}
.term pre.wrap{white-space:pre-wrap;overflow-wrap:anywhere}
.term .c{color:#7f93a8}.term .bad{background:rgba(255,143,143,.16);color:#ffc9c9;display:block;margin:0 -24px;padding:0 24px;border-left:5px solid #ff8f8f}
.term .ok{background:rgba(94,230,197,.13);color:#c9fff0;display:block;margin:0 -24px;padding:0 24px;border-left:5px solid #5ee6c5}
.term .k{color:#8ec5ff}.term .s{color:#e4cf8c}
.vs{display:grid;grid-template-columns:1fr 1fr;gap:30px;align-items:start}
.tag{display:inline-block;font-size:19px;letter-spacing:2px;text-transform:uppercase;font-weight:700;border-radius:7px;padding:5px 12px;margin-bottom:12px}
.tag.bad{background:#ff8f8f;color:#2a1015}.tag.good{background:#5ee6c5;color:#06251d}.tag.n{background:#35465b;color:#eef4f9}
/* bölüm kapağı */
.sec .content{justify-content:center}
.sec .num{font-size:300px;line-height:.8;font-weight:700;color:transparent;-webkit-text-stroke:3px var(--accent);position:absolute;right:110px;top:150px;opacity:.55}
.sec h2{font-size:104px;line-height:1.02;max-width:1250px;letter-spacing:-2px}
.sec .sub{font-size:36px;color:#aebed0;max-width:1150px;line-height:1.35}
.chips{display:flex;flex-wrap:wrap;gap:12px;max-width:1300px}
.chip{font-size:22px;border:1.5px solid var(--accent);color:var(--accent);border-radius:999px;padding:7px 18px}
/* kapak */
.cover{background:radial-gradient(circle at 84% 18%,rgba(255,143,143,.16),transparent 30%),radial-gradient(circle at 70% 85%,rgba(94,230,197,.14),transparent 32%),#0c1724}
.cover h1{font-size:150px;line-height:.95;letter-spacing:-4px;margin:0 0 26px}
.cover .lead{font-size:56px;line-height:1.25;color:#eef4f9;margin:0 0 26px;max-width:800px}
.cover .meta{font-size:27px;line-height:1.5;color:#97acc2;letter-spacing:.5px}
.collage{position:relative;height:640px}
.collage figure{position:absolute;background:#fff;padding:12px;border-radius:10px;box-shadow:0 24px 60px rgba(0,0,0,.6)}
.collage img{display:block;width:100%}
.collage figcaption{font:500 17px 'Lesson Sans';color:#44505d;margin-top:7px}
/* harita */
.acts{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
.act{background:#152638;border:1.5px solid #35465b;border-top:8px solid var(--c);border-radius:14px;padding:24px 24px 22px;display:flex;flex-direction:column;gap:12px;min-height:420px}
.act .n{font-size:66px;font-weight:700;color:var(--c);line-height:1}
.act h3{font-size:32px;line-height:1.18;margin:0;color:#eef4f9}
.act p{font-size:23px;line-height:1.38;color:#aebed0;margin:0}
.act .cs{margin-top:auto;font-size:20px;color:var(--c);line-height:1.4}
/* OWASP listesi */
.top10{display:grid;grid-template-columns:1fr 1fr;gap:10px 28px}
.t10{display:grid;grid-template-columns:104px 1fr;gap:16px;align-items:center;background:#152638;border:1.5px solid #35465b;border-radius:10px;padding:11px 18px}
.t10 b{font:700 22px 'Lesson Mono',monospace;color:var(--accent)}
.t10 span{font-size:25px;line-height:1.2}.t10 small{display:block;font-size:19px;color:#97acc2;margin-top:3px}
/* genel svg */
svg.fig{width:100%;height:auto;max-height:var(--h,none);display:block;font-family:'Lesson Sans',Arial,sans-serif}
.check{display:grid;grid-template-columns:1fr 1fr;gap:14px 26px}
.check div{background:#152638;border:1.5px solid #35465b;border-radius:12px;padding:16px 20px 16px 58px;font-size:25px;line-height:1.34;position:relative}
.check div:before{content:"✓";position:absolute;left:20px;top:13px;color:var(--accent);font-size:28px;font-weight:700}
.tools{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.tool{background:#152638;border:1.5px solid #35465b;border-radius:14px;padding:22px}
.tool b{display:block;font:700 30px 'Lesson Mono',monospace;color:var(--accent);margin-bottom:8px}
.tool small{display:block;font-size:18px;letter-spacing:1.5px;text-transform:uppercase;color:#97acc2;margin-bottom:10px}
.tool p{font-size:22px;line-height:1.36;margin:0;color:#dce7ef}
.final{font-size:74px;line-height:1.14;letter-spacing:-1.5px;font-weight:700;color:#eef4f9;max-width:1500px}
.srcs{display:grid;grid-template-columns:1fr 1fr;gap:6px 50px}
.srcs a{font-size:21px;line-height:1.35;color:#dce7ef;text-decoration:none;padding:6px 0;border-bottom:1px solid #26384c;display:block}
.srcs a b{color:var(--accent);font-weight:500}
.paperdoc{background:#fff;color:#1a1a1a;border-radius:8px;padding:34px 40px;font:20px/1.5 Georgia,'Times New Roman',serif;box-shadow:0 20px 55px rgba(0,0,0,.5)}
.paperdoc h4{font:700 27px/1.25 Georgia,serif;margin:0 0 6px;text-align:center}
.paperdoc .au{text-align:center;color:#555;font-size:17px;margin-bottom:16px}
.paperdoc .hid{background:#2f6fe0;color:#fff;padding:2px 4px}
.paperdoc .ghost{color:#fff}
.pgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:20px}
.pc{background:#152638;border:1.5px solid #35465b;border-top:6px solid var(--accent);border-radius:14px;padding:18px 20px;display:flex;flex-direction:column;gap:11px}
.pc h3{font-size:27px;margin:0;display:flex;justify-content:space-between;align-items:baseline;gap:10px;color:#eef4f9}
.pc h3 small{font-size:17px;color:#97acc2;font-weight:400;white-space:nowrap}
.pc .q{font:19px/1.42 'Lesson Mono',monospace;background:#0a1320;border-left:4px solid #ff8f8f;border-radius:8px;padding:12px 14px;color:#ffd9d9;white-space:pre-wrap;overflow-wrap:anywhere}
.pc p{font-size:21px;line-height:1.35;margin:auto 0 0;color:#dce7ef}
@media print{.sheet{overflow:hidden}.cover{background:#0c1724}}
'''

# ------------------------------------------------------------------ yardımcılar
def img(name):
    data = (ASSETS / name).read_bytes()
    mime = "image/png" if name.endswith(".png") else "image/jpeg"
    return f"data:{mime};base64," + base64.b64encode(data).decode()

def paper(name, cap="", mh=560, alt=""):
    c = f'<figcaption class="cap">{cap}</figcaption>' if cap else ""
    return f'<div><figure class="paper" style="--mh:{mh}px"><img src="{img(name)}" alt="{e(alt or cap)}"></figure>{c}</div>'

def photo(name, cap="", mh=560, alt=""):
    c = f'<figcaption class="cap">{cap}</figcaption>' if cap else ""
    return f'<div><figure class="photo" style="--mh:{mh}px"><img src="{img(name)}" alt="{e(alt or cap)}"></figure>{c}</div>'

def split(a, b, cls="s55"):
    return f'<div class="split {cls}"><div>{a}</div><div>{b}</div></div>'

def facts(*items, t=False):
    return '<div class="facts">' + "".join(
        f'<div class="fact{" t" if t else ""}"><b>{k}</b><span>{v}</span></div>' for k, v in items) + "</div>"

def lesson(text, tag="Ders"):
    return f'<div class="lesson{"" if tag else " notag"}" data-tag="{tag}"><span>{text}</span></div>'

def txt(*paras):
    return '<div class="txt">' + "".join(x if x.startswith("<ul") else f"<p>{x}</p>" for x in paras) + "</div>"

def ul(*items):
    return "<ul>" + "".join(f"<li>{x}</li>" for x in items) + "</ul>"

def chat(title, *bubs):
    return f'<div class="chat"><div class="hd">{title}</div>' + "".join(
        f'<div class="bub {k}">{("<small>"+who+"</small>") if who else ""}{text}</div>' for k, who, text in bubs) + "</div>"

def clip(outlet, date, head, tail="", r=0, one=False):
    t = f'<div class="t">{tail}</div>' if tail else ""
    return (f'<div class="clip{" one" if one else ""}" style="--r:{r}deg"><div class="o">{outlet}<span>{date}</span></div>'
            f'<div class="h">{head}</div>{t}</div>')

def pcard(name, src, prompt, why):
    return f'<div class="pc"><h3>{name}<small>{src}</small></h3><div class="q">{prompt}</div><p>{why}</p></div>'

def term(title, code, fs=23, wrap=False):
    out = []
    for line in code.strip("\n").split("\n"):
        cls = ""
        if line.startswith("!! "): cls, line = "bad", line[3:]
        elif line.startswith("++ "): cls, line = "ok", line[3:]
        h = e(line)
        h = re.sub(r"(#.*)$", r'<span class="c">\1</span>', h) if "#" in h and "&#" not in h else h
        out.append(f'<span class="{cls}">{h or " "}</span>@@NL@@' if cls else h)
    body = "\n".join(out).replace('@@NL@@\n', '').replace('@@NL@@', '')
    return (f'<div class="term"><div class="bar"><i></i><i></i><i></i><span>{title}</span></div>'
            f'<pre class="{"wrap" if wrap else ""}" style="--fs:{fs}px">{body}</pre></div>')

# --- SVG yardımcıları
def box(x, y, w, h, label, sub="", c=LINE, fill=PANEL, fs=24, tc=INK, r=12, sw=2):
    t = f'<text x="{x+w/2}" y="{y+h/2+(fs*0.34 if not sub else -4)}" text-anchor="middle" font-size="{fs}" fill="{tc}" font-weight="700">{label}</text>'
    if sub:
        t += f'<text x="{x+w/2}" y="{y+h/2+fs*0.95}" text-anchor="middle" font-size="{fs*0.74:.0f}" fill="{MUTED}">{sub}</text>'
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{c}" stroke-width="{sw}"/>{t}'

def arrow(x1, y1, x2, y2, c=MUTED, w=3, dash=""):
    d = f' stroke-dasharray="{dash}"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{w}" marker-end="url(#ah-{c[1:]})"{d}/>'

def svg(w, h, body, colors=(MUTED, TEAL, RED, GOLD, BLUE, PURPLE), mh=None):
    defs = "".join(
        f'<marker id="ah-{c[1:]}" viewBox="0 0 10 10" refX="8.5" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0L10 5L0 10z" fill="{c}"/></marker>'
        for c in colors)
    st = f' style="--h:{mh}px"' if mh else ""
    return f'<svg class="fig"{st} viewBox="0 0 {w} {h}" role="img"><defs>{defs}</defs>{body}</svg>'

def T(x, y, s, fs=22, c=MUTED, a="middle", w="400"):
    return f'<text x="{x}" y="{y}" text-anchor="{a}" font-size="{fs}" fill="{c}" font-weight="{w}">{s}</text>'

S = []
def add(title, body, refs=(), theme="", kicker="", badge="", note=""):
    S.append(dict(title=title, body=body, refs=refs, theme=theme, kicker=kicker, badge=badge, note=note))

def section(num, title, sub, chips, theme):
    body = (f'<div class="num">{num}</div><p class="sub">{sub}</p>'
            '<div class="chips">' + "".join(f'<span class="chip">{c}</span>' for c in chips) + "</div>")
    add(title, body, theme="sec " + theme, kicker=f"Bölüm {num}")

