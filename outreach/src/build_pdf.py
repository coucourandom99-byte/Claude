# -*- coding: utf-8 -*-
import subprocess, os, re, sys
D = "/home/user/Claude/outreach/src"
sys.path.insert(0, D)
from content import MENU, PACKAGES, pkg_stats
NAME = "Created Here Studio"; WA = "+961 78 753 246"; IG = "@createdherestudio"; WEB = "createdherestudio.com"

def ic(name, size=16, color="currentColor", sw=2, fill="none", extra=""):
    svg = open(f"{D}/icons/{name}.svg", encoding="utf-8").read()
    svg = re.sub(r"<!--.*?-->", "", svg, flags=re.S)
    inner = re.search(r"<svg[^>]*>(.*)</svg>", svg, re.S).group(1)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 24 24" fill="{fill}" stroke="{color}" '
            f'stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round" style="flex:none;display:inline-block;vertical-align:middle;{extra}">{inner}</svg>')

def shade(hexc, f):
    h = hexc.lstrip("#"); r, g, b = [int(h[i:i+2], 16) for i in (0, 2, 4)]
    return "#%02x%02x%02x" % (int(r*f), int(g*f), int(b*f))

FONTFACE = ""
for w in (400, 700, 800):
    FONTFACE += f"@font-face{{font-family:Cairo;font-weight:{w};src:url(fonts/cairo-arabic-{w}-normal.woff2);unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2011,U+204F,U+25CC}}"
    FONTFACE += f"@font-face{{font-family:Cairo;font-weight:{w};src:url(fonts/cairo-latin-{w}-normal.woff2)}}"
for w in (600, 700):
    FONTFACE += f"@font-face{{font-family:'Playfair Display';font-weight:{w};src:url(fonts/playfair-display-latin-{w}-normal.woff2)}}"

CSS = FONTFACE + """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Cairo,sans-serif;color:#1B2A41;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.page{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff;padding:11mm 12mm 14mm}
.top{display:flex;justify-content:space-between;align-items:center;font-size:10px;color:#6B7280;margin-bottom:5px}
.top b{color:#E4572E}
h1{font-size:30px;font-weight:800;line-height:1.15}
.ar{direction:rtl;text-align:right;unicode-bidi:isolate}
.en{direction:ltr;text-align:left;unicode-bidi:isolate}
.bi{unicode-bidi:isolate}
.sub{color:#4B5563;font-size:13px;line-height:1.5}
.pill{display:inline-block;padding:3px 12px;border-radius:99px;background:#E4572E;color:#fff;font-weight:700;font-size:12px}
.svc-head{display:flex;justify-content:space-between;align-items:flex-start;gap:14px;border-bottom:3px solid #E4572E;padding-bottom:6px;margin-bottom:6px}
.svc-head .num{font-size:42px;font-weight:800;color:#E4572E;line-height:1}
.svc-head h2{font-size:21px;font-weight:800;line-height:1.2}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.box{background:#F8FAFC;border:1px solid #E5E7EB;border-radius:12px;padding:7px 10px;font-size:11px;line-height:1.45}
.box li{margin:0 0 1px 15px} .box.ar li{margin:0 15px 1px 0}
.meta{display:flex;gap:8px;margin:5px 0 4px;font-size:10px;font-weight:700;flex-wrap:wrap}
.meta span{background:#EEF2FF;border-radius:8px;padding:3px 10px;display:inline-flex;align-items:center;gap:6px}
.ex-title{font-weight:800;font-size:12px;margin:5px 0 3px;color:#0F766E;display:flex;gap:6px;align-items:center}
.card{border:1px solid #E5E7EB;border-radius:14px;padding:8px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)}
.tag{display:inline-block;font-size:9.5px;font-weight:800;padding:1px 8px;border-radius:99px;color:#fff;line-height:1.5}
.before{background:#9CA3AF} .after{background:#16A34A}
.chip{background:#ECFDF5;border:1px solid #A7F3D0;border-radius:8px;padding:1px 7px;font-size:9.5px;font-weight:700}
/* Instagram profile mock */
.igp{font-family:Cairo,sans-serif;background:#fff;border:1px solid #DBDBDB;border-radius:14px;padding:6px 10px 4px;color:#262626;height:100%;overflow:hidden;position:relative}
.ig-top{display:flex;align-items:center;gap:6px;margin-bottom:4px;font-size:11px;font-weight:700}
.ig-r1{display:flex;align-items:center;gap:12px}
.ig-av{width:46px;height:46px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;overflow:hidden}
.ig-st{display:flex;flex:1;justify-content:space-around;text-align:center;font-size:9px;color:#262626} .ig-st b{display:block;font-size:12px}
.ig-n{font-weight:700;font-size:11px;margin-top:3px;line-height:1.25} .ig-c{color:#737373;font-size:9.5px;line-height:1.2}
.ig-b{font-size:10.5px;line-height:1.3;margin-top:1px} .ig-b div{unicode-bidi:plaintext;text-align:start}
.ig-l{font-size:10px;font-weight:700;color:#00376B;display:flex;gap:3px;align-items:center;margin-top:1px}
.ig-btns{display:flex;gap:4px;margin:4px 0} .ig-btns div{flex:1;background:#EFEFEF;border-radius:7px;text-align:center;font-weight:700;font-size:10px;padding:3px 0}
.hl{display:flex;gap:9px;margin-top:3px} .hlc{text-align:center;font-size:8.5px;line-height:1.15;width:44px;color:#262626}
.cv{width:40px;height:40px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 2px;box-shadow:0 0 0 2px #fff,0 0 0 3px #CFCFCF}
.ig-tabs{display:flex;justify-content:space-around;border-top:1px solid #DBDBDB;margin-top:5px;padding-top:3px;color:#8E8E8E}
/* posts */
.post{position:relative;width:92%;margin:0 auto;aspect-ratio:1/1;overflow:hidden;container-type:inline-size;border-radius:6px;box-shadow:0 1px 4px rgba(0,0,0,.18)}
.post .pm{position:absolute;left:6cqw;top:5cqw;display:flex;align-items:center;gap:2cqw;font-size:3.3cqw;font-weight:800;letter-spacing:.35cqw;z-index:3}
.post .pm i{width:8cqw;height:8cqw;border-radius:50%;display:flex;align-items:center;justify-content:center;font-style:normal;font-family:'Playfair Display',serif;font-size:4.6cqw;font-weight:700}
.post .ic{position:absolute;left:50%;top:16cqw;transform:translateX(-50%);width:25cqw;height:25cqw;border-radius:50%;display:flex;align-items:center;justify-content:center;z-index:2}
.post .tx{position:absolute;left:5cqw;right:5cqw;top:45cqw;text-align:center;z-index:2}
.post .h1{font-size:9cqw;font-weight:800;line-height:1.15} .post .h2{font-size:4.4cqw;font-weight:700;opacity:.92;margin-top:.5cqw;line-height:1.2}
.post .s1{font-size:4.8cqw;font-weight:700;margin-top:2cqw;line-height:1.25} .post .s2{font-size:3.6cqw;opacity:.85;line-height:1.2}
.post .cta{position:absolute;left:0;right:0;bottom:0;height:9cqw;display:flex;align-items:center;justify-content:center;gap:2cqw;font-size:3.6cqw;font-weight:800;z-index:3}
.post .dc{position:absolute;z-index:1}
/* reels */
.rl{position:relative;aspect-ratio:9/16;border-radius:14px;overflow:hidden;color:#fff;container-type:inline-size;box-shadow:0 2px 6px rgba(0,0,0,.3)}
.rl>*{position:absolute}
.foot{position:absolute;left:12mm;right:12mm;bottom:6mm;display:flex;justify-content:space-between;font-size:9px;color:#9CA3AF;border-top:1px solid #E5E7EB;padding-top:4px}
.c3{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}
.sc{font-size:9.5px;color:#6B7280;text-align:center;margin-top:3px;line-height:1.3}
table.cal{width:100%;border-collapse:collapse;font-size:9.5px;table-layout:fixed}
table.cal th{color:#fff;padding:3px 1px;font-weight:700}
table.cal td{border:1px solid #E5E7EB;text-align:center;padding:5px 2px;vertical-align:top;height:50px;line-height:1.25}
"""

# ---------------- brands (sample brands designed by the studio) ----------------
BR = {
 "rest": dict(en="Zaatar & Co", mono="Z", handle="zaatarco.beirut", cat="Restaurant", p="#8A2B14", a="#E8A33D", c="#FBF1E3", icon="utensils",
   stats=("23","412","988"), bhandle="zaatar_co_1992", bname="zaatar co", bbio=["best food ever!!! dm for order"],
   name="Zaatar & Co | مناقيش بيروت", bio=["مناقيش وفطائر طازجة كل يوم","بيروت - الحمرا | توصيل وطلب عبر واتساب"], link="linktr.ee/zaatarco",
   ttl_ar="مطعم / مناقيش", ttl_en="Restaurant / Bakery", deco="arch",
   hl=[("book-open","المنيو","Menu"),("banknote","الأسعار","Prices"),("star","آراء","Reviews"),("map-pin","موقعنا","Location"),("bike","اطلب","Order"),("gift","عروض","Offers")],
   posts=[dict(k="offer",h_ar="عرض الويكند",h_en="Weekend offer",s_ar="اشترِ 2 والتالتة هدية",s_en="Buy 2, get 1 free",icon="gift"),
          dict(k="product",h_ar="الأكثر طلباً",h_en="Our best seller",s_ar="منقوشة زعتر وجبنة",s_en="Zaatar & cheese manoushe",icon="utensils"),
          dict(k="review",q_ar="أطيب منقوشة جربتها ببيروت",q_en="The best manoushe I've tried in Beirut",who="زبونة سعيدة · Happy customer")],
   cal=[("utensils","منتج","Product"),("lightbulb","نصيحة","Tip"),("clapperboard","ريلز","Reel"),("star","رأي زبون","Review"),("gift","عرض","Offer"),("chef-hat","وراء الكواليس","Behind the scenes"),("message-circle","سؤال","Poll")],
   cap_ar="صباحك أحلى مع مناقيش الزعتر الطازجة. اطلب هلأ عالواتساب.", cap_en="Start your morning with fresh zaatar manoushe. Order now on WhatsApp.",
   reel=dict(h_ar="شو أطيب منقوشة ببيروت؟",h_en="Best manoushe in Beirut?",sub="منقوشة الزعتر عالصاج",shots="Hook · dough close-up · steam shot · order CTA",icon="utensils")),
 "salon": dict(en="Lina Beauty Studio", mono="L", handle="lina.beautystudio", cat="Beauty Salon", p="#7B2D4F", a="#E7B7C2", c="#FFF4F1", icon="scissors",
   stats=("61","1,280","305"), bhandle="lina_salon_77", bname="Lina", bbio=["Hair nails makeup ✨ call me"],
   name="Lina Beauty Studio", bio=["Hair · Nails · Makeup","Jounieh · Book your appointment on WhatsApp"], link="linktr.ee/linabeauty",
   ttl_ar="صالون تجميل", ttl_en="Beauty Salon", deco="circle",
   hl=[("sparkles","أظافر","Nails"),("scissors","شعر","Hair"),("brush","مكياج","Makeup"),("badge-percent","عروض","Offers"),("star","آراء","Reviews"),("calendar-check","احجزي","Book")],
   posts=[dict(k="offer",h_ar="افتتاح جديد",h_en="Grand opening",s_ar="خصم 20% على أول زيارة",s_en="20% off your first visit",icon="sparkles"),
          dict(k="product",h_ar="قبل / بعد",h_en="Before / After",s_ar="تغيير بسيط، فرق كبير",s_en="A small change, a big difference",icon="scissors"),
          dict(k="review",q_ar="أحلى صبغة، وشغل ناعم",q_en="The best colour, and such gentle work",who="زبونة · Client")],
   cal=[("sparkles","قبل/بعد","Before/After"),("lightbulb","نصيحة شعر","Hair tip"),("clapperboard","ريلز","Reel"),("star","رأي","Review"),("badge-percent","عرض","Offer"),("scissors","ستايل","Style"),("calendar-check","احجزي","Book")],
   cap_ar="تغيير بسيط، فرق كبير. احجزي موعدك عبر واتساب.", cap_en="A small change, a big difference. Book your appointment on WhatsApp.",
   reel=dict(h_ar="قبل / بعد خلال 30 دقيقة",h_en="Before / after in 30 minutes",sub="التحول كامل",shots="Before shot · process timelapse · reveal · booking CTA",icon="scissors")),
 "boutique": dict(en="Maison Noor", mono="N", handle="maisonnoor.tripoli", cat="Clothing Store", p="#1F2F4D", a="#C9A25A", c="#F5F1EA", icon="shirt",
   stats=("140","2,950","402"), bhandle="noor.fashion.shop", bname="noor fashion", bbio=["clothes for women dm"],
   name="Maison Noor | Women's Fashion", bio=["New arrivals every week","Tripoli · Delivery all over Lebanon"], link="linktr.ee/maisonnoor",
   ttl_ar="محل ملابس", ttl_en="Boutique", deco="stripe",
   hl=[("sparkles","جديد","New"),("percent","تخفيضات","Sale"),("ruler","القياسات","Sizes"),("truck","التوصيل","Delivery"),("star","آراء","Reviews"),("message-circle","اطلبي","Order")],
   posts=[dict(k="offer",h_ar="وصل جديد",h_en="New arrivals",s_ar="كولكشن الشتاء",s_en="Winter collection",icon="shirt"),
          dict(k="product",h_ar="القياسات S – XL",h_en="Sizes S to XL",s_ar="متوفرة مع التوصيل",s_en="Available with delivery",icon="ruler"),
          dict(k="review",q_ar="جودة ممتازة وتوصيل سريع",q_en="Great quality, fast delivery",who="زبونة · Customer")],
   cal=[("sparkles","وصل جديد","New in"),("shirt","3 إطلالات","3 outfits"),("clapperboard","ريلز","Reel"),("star","رأي","Review"),("percent","تخفيض","Sale"),("ruler","القياسات","Sizes"),("truck","توصيل","Delivery")],
   cap_ar="قطعة وحدة، 3 إطلالات. للطلب: واتساب.", cap_en="One piece, 3 outfits. To order: WhatsApp.",
   reel=dict(h_ar="قطعة وحدة · 3 إطلالات",h_en="One piece · 3 outfits",sub="كيف بتنسّقيها؟",shots="Hook · outfit 1-2-3 quick cuts · sizes · order CTA",icon="shirt")),
}

# ---------------- components ----------------
def avatar(b, kind):
    if kind == "after":
        return f'<div class="ig-av" style="background:{b["p"]};color:{b["a"]};font-family:\'Playfair Display\',serif;font-weight:700;font-size:22px">{b["mono"]}</div>'
    return f'<div class="ig-av" style="background:linear-gradient(135deg,#D8D8D8,#BDBDBD);filter:blur(.8px)">{ic("user-round",24,"#F3F3F3",2)}</div>'

def cover(b, icon, size=40, isz=20):
    return f'<div class="cv" style="width:{size}px;height:{size}px;background:{b["p"]}">{ic(icon,isz,b["c"],1.8)}</div>'

def hl_row(b, size=40, isz=20, w=44, fs=8.5):
    return '<div class="hl">'+''.join(f'<div class="hlc" style="width:{w}px;font-size:{fs}px">{cover(b,i,size,isz)}<span class="ar" style="text-align:center;display:block">{a}</span></div>' for i,a,e in b["hl"])+'</div>'

def profile(b, kind):
    after = kind == "after"
    st = b["stats"]
    tag = '<span class="tag after">بعد · After</span>' if after else '<span class="tag before">قبل · Before</span>'
    handle = b["handle"] if after else b["bhandle"]
    name = b["name"] if after else b["bname"]
    bio = b["bio"] if after else b["bbio"]
    cat = f'<div class="ig-c">{b["cat"]}</div>' if after else ''
    link = f'<div class="ig-l">{ic("link",10,"#00376B",2.2)}{b["link"]}</div>' if after else ''
    btns = '<div class="ig-btns"><div>Following</div><div>Message</div><div>Contact</div></div>' if after else '<div class="ig-btns"><div>Following</div><div>Message</div></div>'
    hl = hl_row(b, 36, 17, 44, 8.2) if after else ''
    tabs = ''
    return f'''<div class="igp"><div class="ig-top">{tag}<span>{handle}</span>{ic("chevron-down",11)}</div>
<div class="ig-r1">{avatar(b,kind)}<div class="ig-st"><div><b>{st[0]}</b>posts</div><div><b>{st[1]}</b>followers</div><div><b>{st[2]}</b>following</div></div></div>
<div class="ig-n bi">{name}</div>{cat}<div class="ig-b">{''.join(f'<div dir="auto">{x}</div>' for x in bio)}</div>{link}{btns}{hl}{tabs}</div>'''

def post(b, p):
    P, A, C = b["p"], b["a"], b["c"]
    def mono(col, bg): return f'<div class="pm" style="color:{col}"><i style="background:{bg};color:{col if bg==A else P}">{b["mono"]}</i><span>{b["en"].upper()}</span></div>'
    deco = ""
    if b["deco"] == "arch": deco = f'<div class="dc" style="left:50%;top:11cqw;transform:translateX(-50%);width:40cqw;height:40cqw;border-radius:50% 50% 0 0;background:{{c}}"></div>'
    elif b["deco"] == "circle": deco = f'<div class="dc" style="left:50%;top:11cqw;transform:translateX(-50%);width:34cqw;height:34cqw;border-radius:50%;border:1.2cqw solid {{c}}"></div>'
    else: deco = f'<div class="dc" style="left:-10cqw;right:-10cqw;top:22cqw;height:12cqw;background:{{c}};transform:rotate(-8deg)"></div>'
    ctab = f'<div class="cta" style="background:{{bg}};color:{{fg}}">{ic("message-circle",11,"currentColor",2.4)}<span class="bi" dir="rtl">اطلب عبر واتساب</span><span>·</span><span>Order on WhatsApp</span></div>'
    k = p["k"]
    if k == "offer":
        return f'''<div class="post" style="background:{P};color:{C}">{deco.format(c=A+"55" if b["deco"]!="circle" else A)}{mono(C,A)}
<div class="ic" style="background:{A}">{ic(p["icon"],"13cqw" if False else 38,P,1.8)}</div>
<div class="tx"><div class="h1 ar" style="text-align:center">{p["h_ar"]}</div><div class="h2">{p["h_en"]}</div><div class="s1 ar" style="text-align:center;color:{A}">{p["s_ar"]}</div><div class="s2">{p["s_en"]}</div></div>{ctab.format(bg=A,fg=P)}</div>'''
    if k == "product":
        return f'''<div class="post" style="background:{C};color:{P};outline:1.4cqw solid {A};outline-offset:-3cqw">{deco.format(c=A+"66")}{mono(P,P)}
<div class="ic" style="background:{P}">{ic(p["icon"],30,A,1.8)}</div>
<div class="tx"><div class="h1 ar" style="text-align:center">{p["h_ar"]}</div><div class="h2">{p["h_en"]}</div><div class="s1 ar" style="text-align:center;color:{A};filter:brightness(.8)">{p["s_ar"]}</div><div class="s2">{p["s_en"]}</div></div>{ctab.format(bg=P,fg=C)}</div>'''
    stars = ''.join(ic("star",15,P,1.4,fill=P) for _ in range(5))
    return f'''<div class="post" style="background:linear-gradient(160deg,{A}66,{C});color:{P}">{mono(P,P)}
<div style="position:absolute;left:50%;top:14cqw;transform:translateX(-50%);opacity:.35">{ic("quote",40,P,1.6)}</div>
<div class="tx" style="top:40cqw"><div style="display:flex;gap:2px;justify-content:center;margin-bottom:2.5cqw">{stars}</div><div class="h1 ar" style="font-size:7.6cqw;text-align:center">“{p["q_ar"]}”</div><div class="h2" style="font-size:4.2cqw;margin-top:2cqw">“{p["q_en"]}”</div><div class="s2" style="margin-top:3cqw;font-weight:700"><span class="bi" dir="rtl">{p["who"]}</span></div></div>{ctab.format(bg=P,fg=C)}</div>'''

def reel(b):
    r = b["reel"]; P, A, C = b["p"], b["a"], b["c"]
    rail = ''.join(f'<div style="margin-bottom:3.5cqw">{ic(n,22,"#fff",1.8)}</div>' for n in ("heart","message-circle","send","ellipsis"))
    return f'''<div class="rl" style="background:linear-gradient(165deg,{P},{shade(P,.55)})">
<div style="left:6cqw;top:5cqw;font-weight:800;font-size:5.5cqw;display:flex;gap:2cqw;align-items:center">Reels</div>
<div style="right:6cqw;top:5cqw">{ic("camera",18,"#fff",1.8)}</div>
<div style="left:50%;top:26cqw;transform:translateX(-50%);width:44cqw;height:44cqw;border-radius:50%;background:{A}33;display:flex;align-items:center;justify-content:center"><div style="width:32cqw;height:32cqw;border-radius:50%;background:{A};display:flex;align-items:center;justify-content:center">{ic(r["icon"],54,P,1.7)}</div></div>
<div style="left:6cqw;right:20cqw;top:76cqw;font-weight:800"><div class="ar" style="font-size:9.5cqw;line-height:1.15;text-shadow:0 1px 4px rgba(0,0,0,.5)">{r["h_ar"]}</div><div style="font-size:5.3cqw;opacity:.9;margin-top:1.5cqw">{r["h_en"]}</div></div>
<div style="right:5cqw;bottom:34cqw;text-align:center">{rail}</div>
<div style="left:6cqw;right:6cqw;bottom:34cqw;background:rgba(0,0,0,.55);border-radius:2cqw;padding:2cqw;text-align:center;font-weight:800;font-size:5cqw;width:auto;right:20cqw" class="ar"><span style="text-align:center;display:block">{r["sub"]}</span></div>
<div style="left:6cqw;right:20cqw;bottom:14cqw;display:flex;align-items:center;gap:2.5cqw;font-size:4.4cqw;font-weight:700"><div style="width:9cqw;height:9cqw;border-radius:50%;background:{A};color:{P};display:flex;align-items:center;justify-content:center;font-family:'Playfair Display';font-weight:700;font-size:5cqw">{b["mono"]}</div>{b["handle"]}</div>
<div style="left:6cqw;right:6cqw;bottom:5cqw;display:flex;align-items:center;gap:2cqw;font-size:4cqw;opacity:.9">{ic("music",11,"#fff",2)} Original audio · {b["en"]}</div></div>'''

def lamp(ar, en):
    return f'<div class="box" style="margin-top:6px;background:#FFF7ED;border-color:#FED7AA"><div class="ar" style="display:flex;gap:6px;align-items:center;flex-direction:row-reverse;justify-content:flex-start">{ic("lightbulb",13,"#E4572E")}<span>{ar}</span></div><div class="en" style="display:flex;gap:6px;align-items:center">{ic("lightbulb",13,"#E4572E")}<span>{en}</span></div></div>'

def foot(n):
    return (f'<div class="foot"><span dir="ltr">{NAME} · WhatsApp {WA} · {IG} · {WEB}</span>'
            f'<span><span dir="rtl" class="bi">نماذج تصميم من استوديو Created Here</span> · <span dir="ltr" class="bi">Sample designs by Created Here Studio</span> · {n}</span></div>')
def top(label):
    return f'<div class="top"><span><b>INSTAGRAM SERVICES</b> · <span dir="rtl" class="bi">كاتالوج خدمات إنستغرام</span></span><span>{label}</span></div>'

MD = {m[0]: m for m in MENU}
LADDER = {1:["M02","M03","M01","M04","M06"], 2:["M09","M13","M11"], 3:["M12","M20","M15","M17"], 4:["M14","M16","M18","M29"], 5:["M19"]}
def minp(n): return min(MD[i][6] for i in LADDER[n])
def ladder_html(n):
    return '<div style="display:flex;flex-wrap:wrap;gap:5px;margin:2px 0 5px">'+''.join(f'<span class="chip"><span dir="rtl" class="bi">{MD[i][4]}</span> · <span dir="ltr" class="bi">{MD[i][3]}</span> <b style="color:#E4572E">${MD[i][6]}</b></span>' for i in LADDER[n])+'</div>'

def etitle(b): return f'<div class="ex-title"><span class="ar bi">{b["ttl_ar"]}</span> · <span>{b["ttl_en"]}</span></div>'

# ---------------- page bodies ----------------
def body_s1():
    out = ''
    for k in ("rest","salon","boutique"):
        b = BR[k]
        out += etitle(b)+f'<div class="cols" style="gap:10px;height:240px">{profile(b,"before")}{profile(b,"after")}</div>'
    return out

def body_s2():
    out = ''
    for k in ("rest","salon","boutique"):
        b = BR[k]
        sw = ''.join(f'<span style="display:inline-block;width:13px;height:13px;border-radius:50%;background:{c};border:1px solid #D1D5DB"></span>' for c in (b["p"],b["a"],b["c"]))
        before = '<div class="hl" style="gap:10px">'+''.join(f'<div class="hlc" style="width:50px;font-size:9px"><div class="cv" style="width:46px;height:46px;background:{g}">{ic("image",18,"#fff",1.6)}</div><span style="color:#9CA3AF">{t}</span></div>' for g,t in [("linear-gradient(135deg,#9CA3AF,#6B7280)","New"),("linear-gradient(135deg,#C4B5A5,#8B7B6B)","Story"),("linear-gradient(135deg,#9AA5B1,#6B7C8F)","Test"),("linear-gradient(135deg,#B8A9B8,#7D6B7D)","Copy")])+'</div>'
        out += f'''<div class="ex-title"><span class="ar bi">{b["ttl_ar"]}</span> · <span>{b["ttl_en"]}</span><span style="margin-left:auto;display:flex;gap:4px;align-items:center;font-weight:600;color:#6B7280;font-size:10px">Palette {sw}</span></div>
<div class="card" style="padding:8px 10px"><div style="display:grid;grid-template-columns:34% 66%;gap:10px">
<div><span class="tag before">قبل · Before</span><div style="margin-top:6px">{before}</div><div class="sc" style="text-align:left">Random screenshots, no order, no style</div></div>
<div><span class="tag after">بعد · After</span><div style="margin-top:6px">{hl_row(b,56,26,62,10)}</div><div class="sc" style="text-align:left">One palette, one icon style, clear names</div></div></div></div>'''
    return out

def body_s3():
    out = ''
    for k in ("rest","salon","boutique"):
        b = BR[k]
        out += etitle(b)+'<div class="c3">'+''.join(post(b,p) for p in b["posts"])+'</div>'
    return out

def body_s4():
    out = ''
    DAYS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]; DAR = ["الإثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]
    for k in ("rest","salon","boutique"):
        b = BR[k]
        th = ''.join(f'<th style="background:{b["p"]}">{a}<br>{e}</th>' for a,e in zip(DAR,DAYS))
        td = ''.join(f'<td><div style="margin-bottom:2px">{ic(i,17,b["p"],1.9)}</div><span class="ar bi" style="display:block;text-align:center;font-weight:700">{a}</span>{e}</td>' for i,a,e in b["cal"])
        out += f'<div class="ex-title"><span class="ar bi">{b["ttl_ar"]}</span> · <span>{b["ttl_en"]}</span><span style="color:#6B7280;font-weight:600;font-size:10px">— <span dir="ltr" class="bi">week 1 of 4</span> · <span dir="rtl" class="bi">الأسبوع 1 من 4</span></span></div><table class="cal"><tr>{th}</tr><tr>{td}</tr></table><div class="box" style="margin-top:4px;font-size:10.5px"><div class="ar">{b["cap_ar"]}</div><div class="en">{b["cap_en"]}</div></div>'
    return out

def body_s5():
    out = '<div class="c3" style="gap:14px;padding:0 10px">'
    for k in ("rest","salon","boutique"):
        b = BR[k]
        out += f'<div><div class="ex-title"><span class="ar bi">{b["ttl_ar"]}</span> · <span>{b["ttl_en"]}</span></div>{reel(b)}<div class="sc" style="text-align:left;direction:ltr"><b>Storyboard:</b> {b["reel"]["shots"]} · 15–25 sec</div></div>'
    return out+'</div>'

def svc_page(n, ar_t, en_t, ar_d, en_d, ar_items, en_items, deliv_ar, deliv_en, body, tip_ar, tip_en, compact=False):
    d_ar = '' if compact else f'<p>{ar_d}</p>'; d_en = '' if compact else f'<p>{en_d}</p>'
    if compact:
        summary = f'<div class="box" style="font-size:10.5px"><div class="ar"><b>شو بتاخد؟</b> {" · ".join(ar_items)}</div><div class="en"><b>What you get:</b> {" · ".join(en_items)}</div></div>'
    else:
        summary = f'''<div class="cols"><div class="box ar"><div style="font-weight:800">شو بتاخد؟</div>{d_ar}<ul>{''.join(f"<li>{x}</li>" for x in ar_items)}</ul></div>
<div class="box en"><div style="font-weight:800">What you get</div>{d_en}<ul>{''.join(f"<li>{x}</li>" for x in en_items)}</ul></div></div>'''
    dl = re.sub(r"(\d+-\d+)", r'<bdi dir="ltr">\1</bdi>', deliv_ar)
    return f'''<section class="page">{top(f'<span dir="ltr" class="bi">Service {n} of 5</span> · <span dir="rtl" class="bi">الخدمة {n} من 5</span>')}
<div class="svc-head"><div class="num">0{n}</div><div style="flex:1"><h2 class="ar">{ar_t}</h2><h2 class="en" style="color:#E4572E;font-size:16px">{en_t}</h2></div><div class="pill">من / From ${minp(n)}</div></div>
{summary}
<div class="meta"><span>{ic("clock",12,"#4338CA")} <span dir="rtl" class="bi">التسليم: {dl}</span> · <span dir="ltr" class="bi">Delivery: {deliv_en}</span></span><span>{ic("pencil",12,"#4338CA")} <span dir="rtl" class="bi">تعديل مجاني</span> · <span dir="ltr" class="bi">1 free revision (2 on packages)</span></span></div>
{ladder_html(n)}{body}{lamp(tip_ar,tip_en) if tip_ar else ''}{foot(n+2)}</section>'''

def build_html():
    tiles = [("user-round","تظبيط البروفايل","Profile Makeover"),("circle-dashed","أيقونات الهايلايت","Highlight Covers"),("layout-grid","تصاميم البوستات","Post Designs"),("calendar","خطة محتوى","Content Plan"),("clapperboard","ريلز قصيرة","Short Reels")]
    cover_html = f'''<section class="page" style="background:linear-gradient(160deg,#1B2A41 0%,#3B2A6B 55%,#E4572E 130%);color:#fff;padding:18mm 16mm">
<div style="font-size:12px;letter-spacing:3px;opacity:.8">CREATED HERE STUDIO · INSTAGRAM SERVICES CATALOGUE</div>
<div class="ar" style="font-size:46px;font-weight:800;margin-top:26mm;line-height:1.25">منظبّطلك صفحتك<br><span style="color:#FDBA74">لتصير واجهة محلّك الحقيقية</span></div>
<div class="en" style="font-size:24px;font-weight:700;margin-top:10px;opacity:.95">Make your Instagram page work for your business</div>
<div style="display:inline-block;margin-top:14px;background:#FDBA74;color:#7C2D12;border-radius:99px;padding:5px 18px;font-weight:800;font-size:20px"><span dir="rtl" class="bi">ابتداءً من 5$</span> · <span dir="ltr" class="bi">Starting $5</span></div>
<div class="ar" style="font-size:15px;margin-top:12px;opacity:.9;line-height:1.7">أكتر من 30 خدمة بسيطة وسريعة · أمثلة قبل/بعد · تسليم خلال أيام</div>
<div class="en" style="font-size:13px;margin-top:2px;opacity:.85">30+ simple, fast services · before/after examples · delivered in days</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:20mm">
{''.join(f'<div style="background:rgba(255,255,255,.12);border-radius:14px;padding:12px 6px;text-align:center"><div style="display:flex;justify-content:center">{ic(i,28,"#fff",1.6)}</div><div class="ar" style="text-align:center;font-weight:800;font-size:12px;margin-top:6px">{a}</div><div style="font-size:10px;opacity:.85">{b}</div></div>' for i,a,b in tiles)}</div>
<div style="position:absolute;left:16mm;right:16mm;bottom:16mm;display:flex;justify-content:space-between;align-items:flex-end;font-size:12px">
<div><div style="font-weight:800;font-size:15px">{NAME}</div><div>WhatsApp {WA} · Instagram {IG} · {WEB}</div></div>
<div class="ar" style="font-size:10px;opacity:.75;max-width:70mm">نماذج تصميم من استوديو Created Here<br>Sample designs by Created Here Studio</div></div></section>'''
    steps = [("اتفاق على المطلوب","We agree the scope"),("مقدّم ثم نبدأ","Payment, then we start"),("معاينة وتعديل","Preview + revision"),("تسليم الملفات","Final files delivered")]
    why = f'''<section class="page">{top("Why it matters · ليش مهم")}
<h1 class="ar">أول ما الزبون يشوف صفحتك<br>بيقرر بـ5 ثواني</h1><h1 class="en" style="font-size:20px;color:#E4572E;margin-top:4px">A customer decides in about 5 seconds</h1>
<div class="cols" style="margin-top:10px"><div class="box ar" style="font-size:13px"><b>شو بيشوف الزبون؟</b><ul><li>اسم وبايو واضحين؟ شو بتقدموا وين؟</li><li>صورة نظيفة وهايلايت مرتبة؟</li><li>بوستات شكلها موحّد؟</li><li>كيف بيطلب؟ زر واتساب واضح؟</li></ul></div>
<div class="box en" style="font-size:13px"><b>What does the customer see?</b><ul><li>A clear name and bio: what, where?</li><li>A clean picture and organised highlights?</li><li>Posts with one consistent look?</li><li>How do I order? A clear WhatsApp button?</li></ul></div></div>
<div class="ex-title" style="margin-top:12px;font-size:14px"><span class="ar bi">كيف منشتغل</span> · How we work</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">
{''.join(f'<div class="card" style="text-align:center"><div style="width:30px;height:30px;border-radius:50%;background:#E4572E;color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;margin:0 auto 4px">{i+1}</div><div class="ar" style="text-align:center;font-weight:800;font-size:12px">{a}</div><div style="font-size:10.5px;color:#4B5563">{b}</div></div>' for i,(a,b) in enumerate(steps))}</div>
<div class="ex-title" style="margin-top:12px;font-size:14px"><span class="ar bi">الأسعار</span> · Prices (USD)</div>
<table style="width:100%;border-collapse:collapse;font-size:12px"><tr style="background:#1B2A41;color:#fff"><th style="padding:5px"><span class="bi" dir="rtl">الخدمة</span> · Service</th><th>التسليم · Delivery</th><th>السعر · Price</th></tr>
{''.join(f'<tr style="border-bottom:1px solid #E5E7EB"><td style="padding:5px"><span class="ar bi" style="display:inline">{a}</span> · {b}</td><td style="text-align:center">{c}</td><td style="text-align:center;font-weight:800">من / from ${minp(n)}</td></tr>' for a,b,c,n in [("التجهيز والبروفايل","Setup & Profile","same day - 48h",1),("الهوية والهايلايت","Highlights & Brand","24h",2),("تصاميم البوستات","Post & Story Designs","24h - 3 days",3),("المحتوى والكابشنز","Content & Captions","24h - 3 days",4),("ريلز","Reels","48h",5)])}</table>
<p class="sc" style="text-align:center"><span dir="rtl" class="bi">الأسعار حسب حجم الشغل</span> · Prices depend on scope</p>
{foot(2)}</section>'''
    s1 = svc_page(1,"تظبيط البروفايل","Profile Makeover","", "", ["بايو واضح بـ3 أسطر + اسم فيه كلمة بحث","صورة بروفايل نظيفة","رابط وزر تواصل + تجهيز الصفحة والتصنيف"],
      ["Clear 3-line bio + searchable name keyword","Clean profile picture","Link, contact button, page setup and category"],"24-48 ساعة","24-48 hours",body_s1(),
      "","",compact=True)
    s2 = svc_page(2,"أيقونات الهايلايت وترتيب الستوريز","Highlight Covers & Story Structure","هايلايت مرتبة بأيقونات موحّدة: منيو، أسعار، آراء، توصيل...","Organised highlights with matching covers: menu, prices, reviews, delivery…",
      ["6-8 أيقونات بتصميم مخصّص","ملفات PNG جاهزة للرفع","اقتراح شو نحط بكل هايلايت","ألوان الصفحة نفسها"],["6-8 custom covers","Ready-to-upload PNG files","What to put in each highlight","Matched to your brand colours"],"24 ساعة","24 hours",body_s2(),
      "الأفضل مع الخدمة 1 ضمن باقة Start Me Up بـ15$.","Best bought with Service 1 inside the Start Me Up package ($15).")
    s3 = svc_page(3,"تصاميم البوستات","Branded Post Designs","بوستات جاهزة بألوان وخطوط صفحتك: من بوست واحد لحد باقة 8 بوستات.","Posts in your colours and fonts: from a single post up to an 8-post pack.",
      ["بوست واحد، عرض، أو بوست إطلاق","باقة 8 بوستات (عرض · منتج · رأي زبون)","ألوان وخطوط موحّدة","كابشن جاهز على كل بوست"],["Single post, offer, or launch post","8-post pack (offer · product · review)","Consistent colours and fonts","Ready caption for every post"],"2-3 أيام","2-3 days",body_s3(),
      "","",compact=True)
    s4 = svc_page(4,"خطة محتوى 30 يوم + كابشنز","30-Day Content Plan + Captions","ما عاد تسأل 'شو بنزّل اليوم؟': خطة كاملة جاهزة.","No more 'what do I post today?': a complete plan, ready to use.",
      ["30 فكرة بوست وريلز","كابشن جاهز لكل بوست (عربي/إنكليزي)","هاشتاغات مناسبة لمنطقتك","أوقات النشر المقترحة"],["30 post and reel ideas","Ready caption for every post (AR/EN)","Hashtags for your area","Suggested posting times"],"3 أيام","3 days",body_s4(),
      "المعروض: أسبوع واحد من أصل 4 لكل نشاط.","Shown: week 1 of 4 for each business.")
    s5 = svc_page(5,"ريلز قصيرة","Short Reels Pack","منعمل مونتاج لريلز 15-25 ثانية من فيديوهاتك: عنوان، ترجمة، موسيقى.","We edit 15-25 second reels from your own clips: hook, subtitles, music.",
      ["مونتاج ريل احترافي","ترجمة مكتوبة على الفيديو","غلاف (Cover) لكل ريل","كابشن جاهز"],["Professionally edited reel","On-screen subtitles","Cover image for each reel","Ready caption"],"48 ساعة","48 hours",body_s5(),
      "المعروض: ستوري بورد للشكل النهائي. الفيديو الفعلي بيتركّب من كليباتك.","Shown: storyboards of the final look. The real reel is edited from your own clips.")
    def pk_card(pk, color):
        v, m = pkg_stats(pk); monthly = pk[8] == "Monthly"
        save = (f'<div style="font-size:10.5px;color:#15803D;font-weight:800;margin-top:3px"><span dir="rtl" class="bi">القيمة منفصلة {v}$ · بتوفّر {v-pk[7]}$</span> · <span dir="ltr" class="bi">Value separately ${v} · save ${v-pk[7]}</span></div>' if v > pk[7] and pk[0] != "P1" else '')
        return f'''<div class="card" style="border:2px solid {color};padding:10px"><div class="pill" style="background:{color}">{'شهري · Monthly' if monthly else 'مرة وحدة · One-time'}</div>
<div class="ar" style="font-weight:800;font-size:15px;margin-top:5px">{pk[2]}</div><div style="font-weight:800;font-size:14px">{pk[1]}</div>
<div style="font-size:28px;font-weight:800;margin:3px 0">${pk[7]}<span style="font-size:11px;font-weight:600">{' / شهر · month' if monthly else ''}</span></div>
<div class="ar" style="font-size:10.5px;line-height:1.45">{pk[4]}</div><div class="en" style="font-size:10.5px;line-height:1.45;margin-top:3px;color:#374151">{pk[3]}</div>{save}</div>'''
    cols = ["#0F766E","#0F766E","#E4572E","#E4572E","#7C3AED","#7C3AED"]
    packs = f'''<section class="page">{top("Packages & contact · الباقات والتواصل")}
<h1 class="ar">باقات أوفر</h1><h1 class="en" style="font-size:20px;color:#E4572E">Better-value packages</h1>
<div class="c3" style="margin-top:10px">{''.join(pk_card(pk,c) for pk,c in zip(PACKAGES,cols))}</div>
<div class="cols" style="margin-top:12px"><div class="box ar"><b>شروط بسيطة</b><ul><li>طلبات لحد 15$: دفع كامل قبل البدء. فوق 15$: 50% مقدّم والباقي عند التسليم</li><li>تعديل واحد مجاناً للخدمات الصغيرة، تعديلان للباقات</li><li>صفحتك بتضل ملكك ونحنا ما منطلب كلمة السر أبداً</li></ul></div>
<div class="box en"><b>Simple terms</b><ul><li>Orders up to $15: full payment before we start. Above $15: 50% upfront, rest on delivery</li><li>1 free revision on small services, 2 on packages</li><li>You keep ownership of your page: we never need your password</li></ul></div></div>
<div class="card" style="margin-top:12px;background:#1B2A41;color:#fff;text-align:center;padding:14px">
<div class="ar" style="text-align:center;font-size:20px;font-weight:800">منبلّش سوا؟ واتساب:</div>
<div style="font-size:15px;margin-top:2px">Ready to start? Message us on WhatsApp</div>
<div style="font-size:22px;font-weight:800;margin-top:8px;color:#FDBA74" dir="ltr">{WA}</div><div style="font-size:13px;margin-top:2px">Instagram {IG} · {WEB}</div></div>
{foot(9)}</section>'''
    cats = []
    for m in MENU:
        if not cats or cats[-1][0] != m[1]: cats.append((m[1], m[2], []))
        cats[-1][2].append(m)
    rows = ''
    for ce, ca, items in cats:
        rows += f'<tr><td colspan="4" style="background:#1B2A41;color:#fff;font-weight:800;padding:2px 8px"><span dir="ltr" class="bi">{ce}</span> · <span dir="rtl" class="bi">{ca}</span></td></tr>'
        for m in items:
            rows += f'<tr style="border-bottom:1px solid #E5E7EB"><td style="padding:1px 8px;width:36%"><span dir="ltr" class="bi">{m[3]}</span></td><td style="width:40%" dir="rtl"><span class="bi">{m[4]}</span></td><td style="text-align:center;font-weight:800;color:#E4572E;width:12%">${m[6]}</td><td style="text-align:center;color:#6B7280;font-size:10px;width:12%">{m[8]}</td></tr>'
    menu = f'''<section class="page">{top("Full menu · القائمة الكاملة")}
<h1 class="ar" style="font-size:24px">قائمة الخدمات كاملة · من 3$</h1><h1 class="en" style="font-size:16px;color:#E4572E">Full service menu · from $3</h1>
<table style="width:100%;border-collapse:collapse;font-size:10px;margin-top:4px;line-height:1.15"><tr style="background:#F3F4F6;font-weight:800"><td style="padding:3px 8px">Service</td><td dir="rtl">الخدمة</td><td style="text-align:center">Price</td><td style="text-align:center">Delivery</td></tr>{rows}</table>
<p class="sc" style="text-align:center;margin-top:4px"><span dir="rtl" class="bi">كل سعر لشغلة محددة وتعديل واحد</span> · <span dir="ltr" class="bi">Each price covers one defined deliverable and one revision · Prices in USD</span></p>
{foot(8)}</section>'''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cover_html}{why}{s1}{s2}{s3}{s4}{s5}{menu}{packs}</body></html>'

if __name__ == "__main__":
    open(f"{D}/catalogue.html", "w", encoding="utf-8").write(build_html())
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{D}/catalogue.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(600);
await p.pdf({{path:'/home/user/Claude/outreach/Catalogue_Instagram_Services_AR_EN.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
    open(f"{D}/render.js", "w").write(js)
    r = subprocess.run(["node", f"{D}/render.js"], capture_output=True, text=True, cwd=D); print(r.returncode, r.stderr[:300])
