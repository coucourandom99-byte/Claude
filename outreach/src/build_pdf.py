# -*- coding: utf-8 -*-
import subprocess, os, re, sys
sys.path.insert(0,'/home/user/Claude/outreach/src')
from content import MENU, PACKAGES, pkg_stats
D = "/home/user/Claude/outreach/src"
# ---- editable business details (placeholders until the user gives real ones)
NAME = "Created Here Studio"
WA = "+961 78 753 246"
IG = "@createdherestudio"
WEB = "createdherestudio.com"
MD = {m[0]: m for m in MENU}
LADDER = {1:["M02","M03","M01","M04","M05","M06"], 2:["M09","M13","M11"], 3:["M12","M20","M15","M17"], 4:["M14","M16","M18","M29"], 5:["M19"]}
def minp(n): return min(MD[i][6] for i in LADDER[n])
def ladder_html(n):
    return '<div style="display:flex;flex-wrap:wrap;gap:5px;margin:2px 0 6px">'+''.join(f'<span style="background:#ECFDF5;border:1px solid #A7F3D0;border-radius:8px;padding:2px 8px;font-size:10.5px;font-weight:700"><span dir="rtl" class="bi">{MD[i][4]}</span> · <span dir="ltr" class="bi">{MD[i][3]}</span> <b style="color:#E4572E">${MD[i][6]}</b></span>' for i in LADDER[n])+'</div>'


CSS = f"""
@font-face{{font-family:Cairo;font-weight:400;src:url(fonts/cairo-arabic-400-normal.woff2);unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2011,U+204F,U+25CC,U+263A}}
@font-face{{font-family:Cairo;font-weight:700;src:url(fonts/cairo-arabic-700-normal.woff2);unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2011,U+204F,U+25CC,U+263A}}
@font-face{{font-family:Cairo;font-weight:800;src:url(fonts/cairo-arabic-800-normal.woff2);unicode-range:U+0600-06FF,U+0750-077F,U+FB50-FDFF,U+FE70-FEFF,U+200C-200F,U+2010-2011,U+204F,U+25CC,U+263A}}
@font-face{{font-family:Cairo;font-weight:400;src:url(fonts/cairo-latin-400-normal.woff2)}}
@font-face{{font-family:Cairo;font-weight:700;src:url(fonts/cairo-latin-700-normal.woff2)}}
@font-face{{font-family:Cairo;font-weight:800;src:url(fonts/cairo-latin-800-normal.woff2)}}
@page{{size:A4;margin:0}}
*{{box-sizing:border-box;margin:0;padding:0}}
body{{font-family:Cairo,'Noto Color Emoji',sans-serif;color:#1B2A41;-webkit-print-color-adjust:exact;print-color-adjust:exact}}
.page{{width:210mm;height:297mm;position:relative;overflow:hidden;page-break-after:always;background:#fff;padding:12mm 12mm 14mm}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:10px;color:#6B7280;margin-bottom:6px}}
.top b{{color:#E4572E}}
h1{{font-size:30px;font-weight:800;line-height:1.15}}
.ar{{direction:rtl;text-align:right;unicode-bidi:isolate}}
.en{{direction:ltr;text-align:left;unicode-bidi:isolate}}
.bi{{unicode-bidi:isolate}}
.sub{{color:#4B5563;font-size:13px;line-height:1.5}}
.pill{{display:inline-block;padding:3px 12px;border-radius:99px;background:#E4572E;color:#fff;font-weight:700;font-size:12px}}
.svc-head{{display:flex;justify-content:space-between;align-items:flex-start;gap:14px;border-bottom:3px solid #E4572E;padding-bottom:8px;margin-bottom:8px}}
.svc-head .num{{font-size:46px;font-weight:800;color:#E4572E;line-height:1}}
.svc-head h2{{font-size:22px;font-weight:800;line-height:1.2}}
.cols{{display:grid;grid-template-columns:1fr 1fr;gap:12px}}
.box{{background:#F8FAFC;border:1px solid #E5E7EB;border-radius:12px;padding:8px 10px;font-size:11.5px;line-height:1.5}}
.box li{{margin:0 0 1px 15px}} .box.ar li{{margin:0 15px 1px 0}}
.meta{{display:flex;gap:8px;margin:6px 0 8px;font-size:11.5px;font-weight:700;flex-wrap:wrap}}
.meta span{{background:#EEF2FF;border-radius:8px;padding:3px 10px}}
.ex-title{{font-weight:800;font-size:12px;margin:5px 0 3px;color:#0F766E}}
.card{{border:1px solid #E5E7EB;border-radius:14px;padding:8px;background:#fff;box-shadow:0 1px 3px rgba(0,0,0,.08)}}
.tag{{display:inline-block;font-size:10px;font-weight:800;padding:1px 8px;border-radius:99px;color:#fff}}
.before{{background:#9CA3AF}} .after{{background:#16A34A}}
.ig{{font-family:Cairo,sans-serif;font-size:10.5px;line-height:1.35;color:#111827}}
.ig-top{{display:flex;gap:10px;align-items:center}}
.av{{width:42px;height:42px;border-radius:50%;flex:none;display:flex;align-items:center;justify-content:center;font-weight:800;font-size:17px;color:#fff}}
.stats{{display:flex;gap:12px;text-align:center;font-size:9.5px;color:#6B7280}} .stats b{{display:block;font-size:12px;color:#111}}
.ig-name{{font-weight:800;font-size:11.5px;margin-top:3px}} .ig-cat{{color:#6B7280;font-size:9.5px}}
.btnrow{{display:flex;gap:4px;margin:4px 0}} .b{{flex:1;text-align:center;border-radius:6px;font-weight:700;font-size:9.5px;padding:3px 0;background:#EFEFEF}}
.hl{{display:flex;gap:7px;margin-top:4px}} .hl div{{text-align:center;font-size:8.5px;width:36px}} .hl i{{display:flex;width:28px;height:28px;margin:0 auto 1px;border-radius:50%;align-items:center;justify-content:center;font-style:normal;font-size:15px}}
.grid3{{display:grid;grid-template-columns:repeat(3,1fr);gap:2px;margin-top:5px}} .grid3 div{{height:20px;border-radius:2px;display:flex;align-items:center;justify-content:center;font-size:13px}}
.post{{aspect-ratio:1/0.74;border-radius:10px;padding:8px;display:flex;flex-direction:column;justify-content:space-between;color:#fff;overflow:hidden;position:relative}}
.post .logo{{font-size:8px;font-weight:800;opacity:.9;letter-spacing:.5px}} .post .big{{font-size:17px;font-weight:800;line-height:1.15}} .post .small{{font-size:10px;opacity:.95}}
table.cal{{width:100%;border-collapse:collapse;font-size:9.5px;table-layout:fixed}} table.cal th{{background:#1B2A41;color:#fff;padding:3px 1px;font-weight:700}} table.cal td{{border:1px solid #E5E7EB;text-align:center;padding:4px 2px;vertical-align:top;height:44px;line-height:1.25}}
.reel{{width:100%;aspect-ratio:9/16;border-radius:14px;color:#fff;position:relative;overflow:hidden;padding:10px;display:flex;flex-direction:column;justify-content:space-between}}
.reel .hook{{font-weight:800;font-size:15px;line-height:1.2;text-shadow:0 1px 3px rgba(0,0,0,.5)}} .reel .sub-bar{{background:rgba(0,0,0,.55);border-radius:8px;padding:5px;font-size:10px;text-align:center;font-weight:700}} .reel .play{{align-self:center;font-size:30px;opacity:.9}}
.foot{{position:absolute;left:12mm;right:12mm;bottom:6mm;display:flex;justify-content:space-between;font-size:9px;color:#9CA3AF;border-top:1px solid #E5E7EB;padding-top:4px}}
.c3{{display:grid;grid-template-columns:repeat(3,1fr);gap:10px}}
.sc{{font-size:9.5px;color:#6B7280;text-align:center;margin-top:3px;line-height:1.3}}
"""

def foot(n):
    return f'<div class="foot"><span dir="ltr">{NAME} · WhatsApp {WA} · {IG} · {WEB}</span><span><span dir="rtl" class="bi">نماذج توضيحية: الأسماء والأرقام وهمية</span> · <span dir="ltr" class="bi">Illustrative samples: names are fictional</span> · {n}</span></div>'
def top(label):
    return f'<div class="top"><span><b>INSTAGRAM SERVICES</b> · <span dir="rtl" class="bi">كاتالوج خدمات إنستغرام</span></span><span>{label}</span></div>'

def profile(kind, d):
    """d: dict(handle,name,cat,bio[list],link,color,av,hl[list of (emoji,label,color)],tiles[list of colors+emoji])"""
    if kind=="before":
        av = '<div class="av" style="background:#D1D5DB;filter:blur(1.2px)">?</div>'
        btn = '<div class="btnrow"><div class="b">Follow</div><div class="b">Message</div></div>'
        hl = ''
        tiles = ''.join(f'<div style="background:{c}">{e}</div>' for c,e in d["bt"])
    else:
        av = f'<div class="av" style="background:{d["color"]}">{d["av"]}</div>'
        btn = f'<div class="btnrow"><div class="b" style="background:{d["color"]};color:#fff">{d["cta"]}</div><div class="b">Message</div><div class="b">Follow</div></div>'
        hl = '<div class="hl">'+''.join(f'<div><i style="background:{c}">{e}</i>{l}</div>' for e,l,c in d["hl"])+'</div>'
        tiles = ''.join(f'<div style="background:{d["color"]}{a}">{e}</div>' for a,e in d["at"])
    name = d["bname"] if kind=="before" else d["name"]
    handle = d["bhandle"] if kind=="before" else d["handle"]
    cat = '' if kind=="before" else f'<div class="ig-cat">{d["cat"]}</div>'
    bio = d["bbio"] if kind=="before" else d["bio"]
    link = '' if kind=="before" else f'<div style="color:#1D4ED8;font-weight:700;font-size:9.5px">🔗 {d["link"]}</div>'
    tag = '<span class="tag before">قبل · Before</span>' if kind=="before" else '<span class="tag after">بعد · After</span>'
    return f'''<div class="card ig">{tag}
<div class="ig-top" style="margin-top:4px">{av}<div><div style="font-weight:800;font-size:10px;color:#6B7280">@{handle}</div>
<div class="stats"><div><b>{d["posts"]}</b>posts</div><div><b>{d["fol"]}</b>followers</div><div><b>{d["fing"] if kind=="before" else d["fing2"]}</b>following</div></div></div></div>
<div class="ig-name">{name}</div>{cat}<div style="margin-top:2px">{bio}</div>{link}{btn}{hl}<div class="grid3">{tiles}</div></div>'''

# ---------- sample data (fictional)
S1 = [
 dict(title_ar="مطعم / مناقيش", title_en="Restaurant / Bakery", handle="zaatarco.beirut", bhandle="zaatar_co_1992",
      bname="zaatar co", name="Zaatar &amp; Co | مناقيش بيروت", cat="Restaurant · مطعم", color="#C2410C", av="Z&amp;C", cta="اطلب · Order",
      bbio="🍕🍔🍟 best food ever!!! // dm for order", bio='<div class="ar">🥙 مناقيش وفطائر طازجة كل يوم<br>📍 بيروت - الحمرا · 🕘 من 7 الصبح حتى 10 مساءً<br>🛵 توصيل لكل بيروت - اطلب واتساب 👇</div>',
      link="wa.me/961XXXXXXXX", posts=23, fol="412", fing="988", fing2="214",
      hl=[("📖","المنيو","#FED7AA"),("🛵","توصيل","#FDBA74"),("⭐","آراء","#FED7AA"),("📍","موقعنا","#FDBA74")],
      bt=[("#E5E7EB","📷"),("#D1D5DB","🍕"),("#F3F4F6","📷")],
      at=[("","🥙"),("CC","🧆"),("99","🥙")]),
 dict(title_ar="صالون تجميل", title_en="Beauty Salon", handle="lina.beautystudio", bhandle="lina_salon_77",
      bname="Lina", name="Lina Beauty Studio", cat="Beauty Salon · صالون", color="#BE185D", av="LB", cta="احجزي · Book",
      bbio="Hair nails makeup ✨✨ call me", bio='<div>💇‍♀️ Hair • Nails • Makeup<br>📍 Jounieh · By appointment<br><span class="ar" style="display:block">📅 احجزي موعدك عبر واتساب 👇</span></div>',
      link="wa.me/961XXXXXXXX", posts=61, fol="1,280", fing="1,402", fing2="305",
      hl=[("💅","Nails","#FBCFE8"),("💇‍♀️","Hair","#F9A8D4"),("💄","Makeup","#FBCFE8"),("⭐","Reviews","#F9A8D4")],
      bt=[("#E5E7EB","📷"),("#D1D5DB","💅"),("#F3F4F6","📷")],
      at=[("","💅"),("CC","💇‍♀️"),("99","💄")]),
 dict(title_ar="محل ملابس", title_en="Clothing Boutique", handle="maisonnoor.tripoli", bhandle="noor.fashion.shop",
      bname="noor fashion", name="Maison Noor | Women's Fashion", cat="Clothing Store · محل ملابس", color="#1E3A8A", av="MN", cta="Order · اطلبي",
      bbio="clothes for women 👗👠 dm", bio='<div>👗 Women\'s fashion · new arrivals weekly<br>📍 Tripoli · 🚚 Delivery all Lebanon<br><span class="ar" style="display:block">🛍 للطلب عبر واتساب 👇</span></div>',
      link="wa.me/961XXXXXXXX", posts=140, fol="2,950", fing="1,877", fing2="402",
      hl=[("🆕","New","#BFDBFE"),("🔥","Sale","#93C5FD"),("📏","Sizes","#BFDBFE"),("🚚","Delivery","#93C5FD")],
      bt=[("#E5E7EB","👗"),("#D1D5DB","📷"),("#F3F4F6","👠")],
      at=[("","👗"),("CC","👠"),("99","👜")]),
]
def page_s1():
    rows = ''
    for e in S1:
        rows += f'<div class="ex-title"><span class="ar">{e["title_ar"]}</span> · {e["title_en"]}</div><div class="cols">{profile("before",e)}{profile("after",e)}</div>'
    return rows

def hl_row(items, color, before=False):
    if before:
        return '<div class="hl" style="gap:12px">'+''.join(f'<div style="width:46px"><i style="background:#D1D5DB;width:42px;height:42px;font-size:18px;filter:blur(.6px)">📷</i>{l}</div>' for l in ("New","Story","","Test","Copy","Story 2"))+'</div>'
    return '<div class="hl" style="gap:12px">'+''.join(f'<div style="width:46px"><i style="background:{c};width:42px;height:42px;font-size:20px;box-shadow:0 0 0 2px {color}">{e}</i><span class="ar">{la}</span><br>{le}</div>' for e,la,le,c in items)+'</div>'
S2 = [
 ("مطعم", "Restaurant", "#C2410C", [("🍽","المنيو","Menu","#FED7AA"),("💰","الأسعار","Prices","#FED7AA"),("⭐","آراء","Reviews","#FED7AA"),("📍","موقعنا","Location","#FED7AA"),("🛵","اطلب","Order","#FED7AA"),("🎁","عروض","Offers","#FED7AA")]),
 ("صالون", "Salon", "#BE185D", [("💅","أظافر","Nails","#FBCFE8"),("💇‍♀️","شعر","Hair","#FBCFE8"),("💄","مكياج","Makeup","#FBCFE8"),("🏷","عروض","Offers","#FBCFE8"),("⭐","آراء","Reviews","#FBCFE8"),("📅","احجزي","Book","#FBCFE8")]),
 ("محل ملابس", "Boutique", "#1E3A8A", [("🆕","جديد","New","#BFDBFE"),("🔥","تخفيضات","Sale","#BFDBFE"),("📏","القياسات","Sizes","#BFDBFE"),("🚚","التوصيل","Delivery","#BFDBFE"),("⭐","آراء","Reviews","#BFDBFE"),("📞","اطلبي","Order","#BFDBFE")]),
]
def page_s2():
    out = ''
    for ar,en,col,items in S2:
        out += f'''<div class="ex-title"><span class="ar">{ar}</span> · {en}</div>
<div class="card" style="margin-bottom:6px"><div style="display:grid;grid-template-columns:1fr 1fr;gap:10px">
<div><span class="tag before">قبل · Before</span><div style="margin-top:6px">{hl_row(None,col,True)}</div><div class="sc">لقطات شاشة عشوائية بدون ترتيب · random screenshots, no order</div></div>
<div><span class="tag after">بعد · After</span><div style="margin-top:6px">{hl_row(items,col)}</div><div class="sc">نفس الألوان والأسلوب · one palette, one style</div></div></div></div>'''
    return out

S3 = [
 ("مطعم","Restaurant",[("linear-gradient(135deg,#C2410C,#F59E0B)","ZAATAR &amp; CO","عرض الويكند 🥙","Weekend Offer — 2 + 1 free"),("linear-gradient(135deg,#7C2D12,#C2410C)","ZAATAR &amp; CO","الأكثر طلباً 🔥","Our best seller"),("linear-gradient(135deg,#FFEDD5,#FDBA74);color:#7C2D12","ZAATAR &amp; CO","⭐⭐⭐⭐⭐ \"أطيب منقوشة\"","Happy customer")]),
 ("صالون","Salon",[("linear-gradient(135deg,#BE185D,#F472B6)","LINA BEAUTY","افتتاح جديد 💅","Opening offer — 20% off"),("linear-gradient(135deg,#831843,#BE185D)","LINA BEAUTY","قبل / بعد ✨","Before / After transformation"),("linear-gradient(135deg,#FCE7F3,#F9A8D4);color:#831843","LINA BEAUTY","⭐⭐⭐⭐⭐ \"ممتازة\"","Verified review")]),
 ("محل ملابس","Boutique",[("linear-gradient(135deg,#1E3A8A,#3B82F6)","MAISON NOOR","وصل جديد 👗","New arrivals this week"),("linear-gradient(135deg,#0F172A,#1E3A8A)","MAISON NOOR","القياسات S – XL 📏","Sizes available"),("linear-gradient(135deg,#DBEAFE,#93C5FD);color:#1E3A8A","MAISON NOOR","توصيل لكل لبنان 🚚","Delivery all Lebanon")]),
]
def page_s3():
    out=''
    for ar,en,posts in S3:
        out += f'<div class="ex-title"><span class="ar">{ar}</span> · {en}</div><div class="c3">'
        for bg,logo,a,e in posts:
            out += f'<div class="post" style="background:{bg}"><div class="logo">{logo}</div><div><div class="big ar">{a}</div><div class="small">{e}</div></div></div>'
        out += '</div>'
    return out

S4 = [
 ("مطعم","Restaurant",[("📸","منتج<br>Product"),("💡","نصيحة<br>Tip"),("🎬","ريلز<br>Reel"),("⭐","رأي زبون<br>Review"),("🎁","عرض<br>Offer"),("👨‍🍳","وراء الكواليس<br>Behind scenes"),("🗳","سؤال<br>Poll")],
  "كابشن: \"صباحك أحلى مع مناقيش الزعتر الطازجة 🥙 اطلب هلأ عالواتساب 👇\"|Caption: \"Start your morning with fresh zaatar manakish 🥙 Order on WhatsApp 👇\""),
 ("صالون","Salon",[("✨","قبل/بعد<br>Before/After"),("💡","نصيحة شعر<br>Hair tip"),("🎬","ريلز<br>Reel"),("⭐","رأي<br>Review"),("🏷","عرض<br>Offer"),("💅","موديل<br>Style"),("📅","احجزي<br>Book")],
  "كابشن: \"تغيير بسيط، فرق كبير ✨ احجزي موعدك عبر واتساب 📅\"|Caption: \"Small change, big difference ✨ Book your appointment on WhatsApp 📅\""),
 ("محل ملابس","Boutique",[("🆕","وصل جديد<br>New in"),("👗","3 إطلالات<br>3 outfits"),("🎬","ريلز<br>Reel"),("⭐","رأي<br>Review"),("🔥","تخفيض<br>Sale"),("📏","القياسات<br>Sizes"),("🚚","توصيل<br>Delivery")],
  "كابشن: \"قطعة وحدة، 3 إطلالات 👗 للطلب: واتساب 🛍\"|Caption: \"One piece, 3 outfits 👗 To order: WhatsApp 🛍\""),
]
DAYS = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]; DAYS_AR=["الإثنين","الثلاثاء","الأربعاء","الخميس","الجمعة","السبت","الأحد"]
def page_s4():
    out=''
    for ar,en,days,cap in S4:
        th = ''.join(f'<th>{a}<br>{e}</th>' for a,e in zip(DAYS_AR,DAYS))
        td = ''.join(f'<td><div style="font-size:15px">{em}</div>{t}</td>' for em,t in days)
        out += f'<div class="ex-title"><span class="ar">{ar}</span> · {en} <span style="color:#6B7280;font-weight:600">— <span dir="ltr" class="bi">week 1 of 4</span> · <span dir="rtl" class="bi">الأسبوع 1 من 4</span></span></div><table class="cal"><tr>{th}</tr><tr>{td}</tr></table><div class="box" style="margin-top:4px;font-size:10.5px"><div class="ar">{cap.split("|")[0]}</div><div class="en">{cap.split("|")[1]}</div></div>'
    return out

S5 = [
 ("مطعم","Restaurant","linear-gradient(160deg,#7C2D12,#F59E0B)","شو أطيب منقوشة ببيروت؟ 🥙","منقوشة الزعتر عالصاج...","Hook · close-up of dough · steam shot · order CTA","🥙"),
 ("صالون","Salon","linear-gradient(160deg,#831843,#F472B6)","قبل ← بعد في 30 دقيقة ✨","التحول كامل","Before shot · process timelapse · after reveal · booking CTA","💇‍♀️"),
 ("محل ملابس","Boutique","linear-gradient(160deg,#0F172A,#3B82F6)","قطعة وحدة · 3 إطلالات 👗","كيف تنسّقيها؟","Hook · outfit 1-2-3 quick cuts · sizes · order CTA","👗"),
]
def page_s5():
    out='<div class="c3">'
    for ar,en,bg,hook,subt,shots,em in S5:
        out += f'''<div><div class="ex-title"><span class="ar">{ar}</span> · {en}</div>
<div class="reel" style="background:{bg}"><div class="hook ar">{hook}</div><div class="play">{em} ▶</div><div class="sub-bar ar">{subt}</div></div>
<div class="sc" style="text-align:left;direction:ltr">Storyboard: {shots} · 15–25 sec</div></div>'''
    out += '</div>'
    return out

def svc_page(n, ar_t, en_t, ar_d, en_d, ar_items, en_items, deliv_ar, deliv_en, price, body, tip_ar, tip_en):
    return f'''<section class="page">{top(f'<span dir="ltr" class="bi">Service {n} of 5</span> · <span dir="rtl" class="bi">الخدمة {n} من 5</span>')}
<div class="svc-head"><div class="num">0{n}</div><div style="flex:1"><h2 class="ar">{ar_t}</h2><h2 class="en" style="color:#E4572E;font-size:17px">{en_t}</h2></div><div style="text-align:center"><div class="pill">من / From ${minp(n)}</div></div></div>
<div class="cols"><div class="box ar"><div style="font-weight:800">شو بتاخد؟</div><p>{ar_d}</p><ul>{''.join(f"<li>{x}</li>" for x in ar_items)}</ul></div>
<div class="box en"><div style="font-weight:800">What you get</div><p>{en_d}</p><ul>{''.join(f"<li>{x}</li>" for x in en_items)}</ul></div></div>
<div class="meta"><span>⏱ <span dir="rtl" class="bi">التسليم: {re.sub(r"(\d+-\d+)", r'<bdi dir="ltr">\1</bdi>', deliv_ar)}</span> · <span dir="ltr" class="bi">Delivery: {deliv_en}</span></span><span>✏️ <span dir="rtl" class="bi">تعديل مجاني واحد (تعديلان للباقات)</span> · <span dir="ltr" class="bi">1 free revision (2 on packages)</span></span></div>
{ladder_html(n)}<div style="zoom:{0.68 if n==1 else 1}">{body}</div>
<div class="box" style="margin-top:6px;background:#FFF7ED;border-color:#FED7AA"><span class="ar" style="display:block">💡 {tip_ar}</span><span class="en" style="display:block">💡 {tip_en}</span></div>
{foot(n+2)}</section>'''

def build_html():
    cover = f'''<section class="page" style="background:linear-gradient(160deg,#1B2A41 0%,#3B2A6B 55%,#E4572E 130%);color:#fff;padding:18mm 16mm">
<div style="font-size:12px;letter-spacing:3px;opacity:.8">INSTAGRAM SERVICES CATALOGUE</div>
<div class="ar" style="font-size:46px;font-weight:800;margin-top:28mm;line-height:1.25">منظبّطلك صفحتك<br><span style="color:#FDBA74">لتصير واجهة محلّك الحقيقية</span></div>
<div class="en" style="font-size:24px;font-weight:700;margin-top:10px;opacity:.95">Make your Instagram page work for your business</div>
<div style="display:inline-block;margin-top:14px;background:#FDBA74;color:#7C2D12;border-radius:99px;padding:5px 18px;font-weight:800;font-size:20px"><span dir="rtl" class="bi">ابتداءً من 5$</span> · <span dir="ltr" class="bi">Starting $5</span></div>
<div class="ar" style="font-size:15px;margin-top:12px;opacity:.9;line-height:1.7">أكتر من 30 خدمة بسيطة وسريعة · أمثلة قبل/بعد · تسليم خلال أيام</div>
<div class="en" style="font-size:13px;margin-top:2px;opacity:.85">30+ simple, fast services · before/after examples · delivered in days</div>
<div style="display:grid;grid-template-columns:repeat(5,1fr);gap:8px;margin-top:22mm">
{''.join(f'<div style="background:rgba(255,255,255,.12);border-radius:14px;padding:10px 6px;text-align:center"><div style="font-size:26px">{e}</div><div class="ar" style="text-align:center;font-weight:800;font-size:12px;margin-top:4px">{a}</div><div style="font-size:10px;opacity:.85">{b}</div></div>' for e,a,b in [("👤","تظبيط البروفايل","Profile Makeover"),("⭕","أيقونات الهايلايت","Highlight Covers"),("🖼","قوالب البوستات","Post Templates"),("📅","خطة محتوى 30 يوم","30-Day Plan"),("🎬","ريلز قصيرة","Short Reels")])}</div>
<div style="position:absolute;left:16mm;right:16mm;bottom:16mm;display:flex;justify-content:space-between;align-items:flex-end;font-size:12px">
<div><div style="font-weight:800;font-size:15px">{NAME}</div><div>WhatsApp {WA} · Instagram {IG} · {WEB}</div></div>
<div class="ar" style="font-size:10px;opacity:.75;max-width:70mm">الأمثلة في هالكاتالوج نماذج توضيحية بأسماء وهمية<br>Examples are illustrative samples with fictional names</div></div></section>'''
    why = f'''<section class="page">{top("Why it matters · ليش مهم")}
<h1 class="ar">أول ما الزبون يشوف صفحتك<br>بيقرر بـ5 ثواني</h1><h1 class="en" style="font-size:20px;color:#E4572E;margin-top:4px">A customer decides in about 5 seconds</h1>
<div class="cols" style="margin-top:10px"><div class="box ar" style="font-size:13px"><b>شو بيشوف الزبون؟</b><ul><li>اسم وبايو واضحين؟ شو بتقدموا وين؟</li><li>صورة نظيفة وهايلايت مرتبة؟</li><li>بوستات شكلها موحّد؟</li><li>كيف بيطلب؟ زر واتساب واضح؟</li></ul></div>
<div class="box en" style="font-size:13px"><b>What does the customer see?</b><ul><li>A clear name and bio: what, where?</li><li>A clean picture and organised highlights?</li><li>Posts with one consistent look?</li><li>How do I order? A clear WhatsApp button?</li></ul></div></div>
<div class="ex-title" style="margin-top:12px;font-size:14px">كيف منشتغل · How we work</div>
<div style="display:grid;grid-template-columns:repeat(4,1fr);gap:8px">
{''.join(f'<div class="card" style="text-align:center"><div style="font-size:26px">{e}</div><div class="ar" style="text-align:center;font-weight:800;font-size:12px">{a}</div><div style="font-size:10.5px;color:#4B5563">{b}</div></div>' for e,a,b in [("1️⃣","منحكي ونحدد المطلوب","We talk & agree the scope"),("2️⃣","مقدّم 50% ونبدأ","50% deposit, we start"),("3️⃣","معاينة وتعديلان مجاناً","Preview + 2 free revisions"),("4️⃣","تسليم والباقي 50%","Delivery, then the final 50%")])}</div>
<div class="ex-title" style="margin-top:12px;font-size:14px">الأسعار · Prices (USD)</div>
<table style="width:100%;border-collapse:collapse;font-size:12px"><tr style="background:#1B2A41;color:#fff"><th style="padding:5px">الخدمة · Service</th><th>التسليم · Delivery</th><th>السعر · Price</th></tr>
{''.join(f'<tr style="border-bottom:1px solid #E5E7EB"><td style="padding:5px"><span class="ar" style="display:inline">{a}</span> · {b}</td><td style="text-align:center">{c}</td><td style="text-align:center;font-weight:800">من / from ${minp(n)}</td></tr>' for a,b,c,n in [("التجهيز والبروفايل","Setup & Profile","same day - 48h",1),("الهوية والهايلايت","Highlights & Brand","24h",2),("تصاميم البوستات","Post & Story Designs","24h - 3 days",3),("المحتوى والكابشنز","Content & Captions","24h - 3 days",4),("ريلز","Reels","48h",5)])}</table>
<p class="sc" style="text-align:center">الأسعار حسب حجم الشغل · Prices depend on scope</p>
{foot(2)}</section>'''
    s1 = svc_page(1,"تظبيط البروفايل","Profile Makeover","منظبّطلك كل شي بيشوفه الزبون أول ما يفتح صفحتك.","We fix everything a customer sees when they open your page.",
      ["بايو واضح بـ3 أسطر","اسم فيه كلمة بحث (شو بتقدموا)","صورة بروفايل نظيفة","زر واتساب ورابط الطلب","تصنيف الصفحة وإعدادات التواصل"],
      ["Clear 3-line bio","Searchable name keyword","Clean profile picture","WhatsApp button + order link","Category and contact settings"],"24-48 ساعة","24-48 hours",0,page_s1(),
      "النتيجة: الزبون بيفهم شو بتقدموا وبيحكيك بضغطة وحدة.","Result: customers understand what you offer and can reach you in one tap.")
    s2 = svc_page(2,"أيقونات الهايلايت وترتيب الستوريز","Highlight Covers &amp; Story Structure","هايلايت مرتبة بأيقونات موحّدة: منيو، أسعار، آراء، توصيل...","Organised highlights with matching covers: menu, prices, reviews, delivery…",
      ["6-8 أيقونات بتصميم مخصّص","ملفات PNG جاهزة للرفع","اقتراح شو نحط بكل هايلايت","ألوان الصفحة نفسها"],
      ["6-8 custom covers","Ready-to-upload PNG files","What to put in each highlight","Matched to your brand colours"],"24 ساعة","24 hours",0,page_s2(),
      "الأفضل مع الخدمة 1 ضمن باقة Start Me Up بـ15$.","Best bought with Service 1 inside the Start Me Up package ($15).")
    s3 = svc_page(3,"قوالب البوستات","Branded Post Templates","بوستات جاهزة بألوان وخطوط صفحتك: من بوست واحد لحد باقة 8 بوستات.","Posts in your colours and fonts: from a single post up to an 8-post pack.",
      ["بوست واحد، عرض، أو بوست إطلاق","باقة 8 بوستات (عرض · منتج · رأي زبون)","ألوان وخطوط موحّدة","كابشن جاهز على كل بوست"],
      ["Single post, offer, or launch post","8-post pack (offer · product · review)","Consistent colours and fonts","Ready caption for every post"],"2-3 أيام","2-3 days",0,page_s3(),
      "الأمثلة: 3 بوستات من كل نشاط.","Examples: 3 posts from each business.")
    s4 = svc_page(4,"خطة محتوى 30 يوم + كابشنز","30-Day Content Plan + Captions","ما عاد تسأل 'شو بنزّل اليوم؟': خطة كاملة جاهزة.","No more 'what do I post today?': a complete plan, ready to use.",
      ["30 فكرة بوست وريلز","كابشن جاهز لكل بوست (عربي/إنكليزي)","هاشتاغات مناسبة لمنطقتك","أوقات النشر المقترحة"],
      ["30 post and reel ideas","Ready caption for every post (AR/EN)","Hashtags for your area","Suggested posting times"],"3 أيام","3 days",0,page_s4(),
      "المعروض: أسبوع واحد من أصل 4 لكل نشاط.","Shown: week 1 of 4 for each business.")
    s5 = svc_page(5,"ريلز قصيرة","Short Reels Pack","منعمل مونتاج لريلز 15-25 ثانية من فيديوهاتك: عنوان، ترجمة، موسيقى.","We edit 15-25 second reels from your own clips: hook, subtitles, music.",
      ["4 ريلز مونتاج احترافي","ترجمة مكتوبة على الفيديو","غلاف (Cover) لكل ريل","كابشن جاهز"],
      ["4 professionally edited reels","On-screen subtitles","Cover image for each reel","Ready caption"],"4-5 أيام","4-5 days",0,page_s5(),
      "المعروض: ستوري بورد توضيحي (مش فيديو فعلي).","Shown: illustrative storyboards (not real videos). You supply the raw clips.")
    def pk_card(pk, color):
        v,m = pkg_stats(pk)
        monthly = pk[8]=="Monthly"
        save = (f'<div style="font-size:10.5px;color:#15803D;font-weight:800;margin-top:3px"><span dir="rtl" class="bi">القيمة منفصلة ${v} · بتوفّر ${v-pk[7]}</span> · <span dir="ltr" class="bi">Value separately ${v} · save ${v-pk[7]}</span></div>' if v>pk[7] and pk[0]!="P1" else '')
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
<div class="ar" style="text-align:center;font-size:20px;font-weight:800">منبلّش سوا؟ 👇 واتساب</div>
<div style="font-size:15px;margin-top:2px">Ready to start? Message us on WhatsApp</div>
<div style="font-size:20px;font-weight:800;margin-top:8px;color:#FDBA74">WhatsApp {WA}</div><div style="font-size:13px;margin-top:2px">Instagram {IG} · {WEB}</div></div>
{foot(9)}</section>'''
    cats = []
    for m in MENU:
        if not cats or cats[-1][0]!=m[1]: cats.append((m[1],m[2],[]))
        cats[-1][2].append(m)
    rows = ''
    for ce,ca,items in cats:
        rows += f'<tr><td colspan="4" style="background:#1B2A41;color:#fff;font-weight:800;padding:2px 8px"><span dir="ltr" class="bi">{ce}</span> · <span dir="rtl" class="bi">{ca}</span></td></tr>'
        for m in items:
            rows += f'<tr style="border-bottom:1px solid #E5E7EB"><td style="padding:1px 8px;width:36%"><span dir="ltr" class="bi">{m[3]}</span></td><td style="width:40%" dir="rtl"><span class="bi">{m[4]}</span></td><td style="text-align:center;font-weight:800;color:#E4572E;width:12%">${m[6]}</td><td style="text-align:center;color:#6B7280;font-size:10px;width:12%">{m[8]}</td></tr>'
    menu = f'''<section class="page">{top("Full menu · القائمة الكاملة")}
<h1 class="ar" style="font-size:24px">قائمة الخدمات كاملة · من 3$</h1><h1 class="en" style="font-size:16px;color:#E4572E">Full service menu · from $3</h1>
<table style="width:100%;border-collapse:collapse;font-size:10px;margin-top:4px;line-height:1.15"><tr style="background:#F3F4F6;font-weight:800"><td style="padding:3px 8px">Service</td><td dir="rtl">الخدمة</td><td style="text-align:center">Price</td><td style="text-align:center">Delivery</td></tr>{rows}</table>
<p class="sc" style="text-align:center;margin-top:4px"><span dir="rtl" class="bi">كل سعر لشغلة محددة وتعديل واحد</span> · <span dir="ltr" class="bi">Each price covers one defined deliverable and one revision · Prices in USD</span></p>
{foot(8)}</section>'''
    return f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{cover}{why}{s1}{s2}{s3}{s4}{s5}{menu}{packs}</body></html>'

if __name__ == "__main__":
    open(f"{D}/catalogue.html","w",encoding="utf-8").write(build_html())
    js = f"""const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage();await p.goto('file://{D}/catalogue.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(500);
await p.pdf({{path:'/home/user/Claude/outreach/Catalogue_Instagram_Services_AR_EN.pdf',format:'A4',printBackground:true,preferCSSPageSize:true}});await b.close();}})();"""
    open(f"{D}/render.js","w").write(js)
    print(subprocess.run(["node",f"{D}/render.js"],capture_output=True,text=True,cwd=D))
