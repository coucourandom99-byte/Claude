# -*- coding: utf-8 -*-
import sys, urllib.parse, xlsxwriter
sys.path.insert(0, "/home/user/Claude/outreach/src")
from content import *

N0, N1 = 5, 504            # data rows on Leads (Excel row numbers)
COUNTRIES = [("Lebanon","961"),("Saudi Arabia","966"),("Iraq","964"),("Egypt","20"),("Kuwait","965"),("UAE","971"),
             ("Qatar","974"),("Bahrain","973"),("Oman","968"),("Jordan","962"),("Palestine","970")]
NICHES = [("Restaurant","مطعم"),("Cafe","كافيه"),("Bakery & Sweets","فرن وحلويات"),("Hair Salon","صالون شعر"),
          ("Beauty & Nails","تجميل وأظافر"),("Barbershop","حلاق"),("Clothing Boutique","بوتيك ملابس"),
          ("Perfume & Cosmetics","عطور ومستحضرات"),("Jewelry","مجوهرات"),("Gym / Trainer","جيم / مدرب"),
          ("Clinic (dental/aesthetic)","عيادة"),("Real Estate","عقارات"),("Car Dealer / Rental","سيارات"),
          ("Flowers & Gifts","ورد وهدايا"),("Home-based Food","أكل بيتي"),("Events & Photography","حفلات وتصوير")]
STATUSES = ["New","Researched","Contacted","Replied","Interested","Sent Examples","Negotiating","Won","Lost","No Reply","Do Not Contact"]
SOURCES = ["Google Maps","Instagram hashtag","Instagram search","Google search","Referral","Walk-in","Facebook group","Other"]
OFFERS = ["Profile Makeover","Highlights & Story Structure","Post Templates","30-Day Content Plan","Short Reels Pack","Starter Pack","Full Page Pack","Monthly Growth"]
PAY = ["Unpaid","Deposit","Paid"]
LB_CITIES = ["Beirut","Jounieh / Kesrouan","Tripoli","Saida (Sidon)","Tyre (Sour)","Zahle","Byblos (Jbeil)","Nabatieh"]
OTHER = [("Saudi Arabia","Riyadh"),("Saudi Arabia","Jeddah"),("Saudi Arabia","Dammam"),("Kuwait","Kuwait City"),("Iraq","Baghdad"),
         ("Iraq","Erbil"),("Egypt","Cairo"),("Egypt","Alexandria"),("UAE","Dubai"),("Palestine","Gaza (LOW priority)")]
OTHER_NICHES = ["Restaurant","Cafe","Hair Salon","Beauty & Nails","Clothing Boutique","Perfume & Cosmetics","Flowers & Gifts","Home-based Food"]

def q(s): return urllib.parse.quote_plus(s)
def tagify(s): return "".join(ch for ch in s.lower() if ch.isalnum())

def build(path, demo=False):
    wb = xlsxwriter.Workbook(path)
    wb.set_calc_mode("auto")
    NAVY, CORAL, TEAL, GREY = "#1B2A41", "#E4572E", "#0F766E", "#F3F4F6"
    F = lambda **k: wb.add_format({**dict(font_name="Calibri", font_size=11, valign="vcenter"), **k})
    title = F(bold=True, font_size=20, font_color=NAVY)
    sub = F(italic=True, font_color="#555555")
    hdr = F(bold=True, bg_color=NAVY, font_color="white", border=1, text_wrap=True, align="center")
    hdr2 = F(bold=True, bg_color=CORAL, font_color="white", border=1, text_wrap=True, align="center")
    hdr3 = F(bold=True, bg_color=TEAL, font_color="white", border=1, text_wrap=True, align="center")
    sec = F(bold=True, font_size=13, bg_color="#E8EEF7", font_color=NAVY, border=1)
    cell = F(border=1, border_color="#D1D5DB")
    cellw = F(border=1, border_color="#D1D5DB", text_wrap=True, valign="top")
    cellar = F(border=1, border_color="#D1D5DB", text_wrap=True, valign="top", reading_order=2, align="right")
    inp = F(border=1, border_color="#D1D5DB", font_color="#0000CC")
    inp_txt = F(border=1, border_color="#D1D5DB", font_color="#0000CC", num_format="@")
    inp_date = F(border=1, border_color="#D1D5DB", font_color="#0000CC", num_format="yyyy-mm-dd")
    inp_usd = F(border=1, border_color="#D1D5DB", font_color="#0000CC", num_format='"$"#,##0')
    usd = F(border=1, border_color="#D1D5DB", num_format='"$"#,##0')
    pct = F(border=1, border_color="#D1D5DB", num_format="0.0%")
    inp_pct = F(border=1, border_color="#D1D5DB", font_color="#0000CC", num_format="0.0%", bg_color="#FFF9DB")
    inp_num = F(border=1, border_color="#D1D5DB", font_color="#0000CC", bg_color="#FFF9DB")
    num = F(border=1, border_color="#D1D5DB")
    date = F(border=1, border_color="#D1D5DB", num_format="yyyy-mm-dd")
    link = F(border=1, border_color="#D1D5DB", font_color="#0563C1", underline=1)
    bigk = F(bold=True, font_size=22, align="center", border=1, font_color=NAVY, bg_color="#EEF2FF")
    kl = F(bold=True, align="center", border=1, text_wrap=True, bg_color=GREY)
    bigp = F(bold=True, font_size=22, align="center", border=1, font_color=NAVY, bg_color="#EEF2FF", num_format="0.0%")
    bigu = F(bold=True, font_size=22, align="center", border=1, font_color="#166534", bg_color="#ECFDF5", num_format='"$"#,##0')
    wrap = F(text_wrap=True, valign="top")
    warn = F(bold=True, font_color="#B91C1C", text_wrap=True, valign="top")

    # ---- sheet order
    sStart = wb.add_worksheet("START HERE"); sDash = wb.add_worksheet("Dashboard"); sLeads = wb.add_worksheet("Leads")
    sHunt = wb.add_worksheet("Hunt Plan"); sScr = wb.add_worksheet("Scripts"); sPlay = wb.add_worksheet("Playbook")
    sFun = wb.add_worksheet("Funnel"); sPrice = wb.add_worksheet("Pricing"); sLists = wb.add_worksheet("Lists")
    for s, c in ((sStart,NAVY),(sDash,CORAL),(sLeads,TEAL),(sHunt,TEAL),(sScr,"#7C3AED"),(sPlay,"#7C3AED"),(sFun,CORAL),(sPrice,CORAL),(sLists,"#9CA3AF")): s.set_tab_color(c)

    # ---- Lists
    sLists.write_row(0,0,["Country","Dial code"],hdr); sLists.write_row(0,3,["Niche (EN)","Niche (AR)"],hdr)
    sLists.write(0,6,"Status",hdr); sLists.write(0,8,"Source",hdr); sLists.write(0,10,"Dialect",hdr)
    sLists.write(0,12,"Offer",hdr); sLists.write(0,14,"Payment",hdr); sLists.write(0,16,"Mark",hdr)
    for i,(c,code) in enumerate(COUNTRIES): sLists.write_string(i+1,0,c); sLists.write_string(i+1,1,code)
    for i,(e,a) in enumerate(NICHES): sLists.write(i+1,3,e); sLists.write(i+1,4,a)
    for i,v in enumerate(STATUSES): sLists.write(i+1,6,v)
    for i,v in enumerate(SOURCES): sLists.write(i+1,8,v)
    for i,v in enumerate(DIALECTS): sLists.write(i+1,10,v)
    for i,v in enumerate(OFFERS): sLists.write(i+1,12,v)
    for i,v in enumerate(PAY): sLists.write(i+1,14,v)
    sLists.write(1,16,"x")
    sLists.set_column(0,16,22)
    LC = f"Lists!$A$2:$A${len(COUNTRIES)+1}"; LCODE = f"Lists!$A$2:$B${len(COUNTRIES)+1}"
    LN = f"Lists!$D$2:$D${len(NICHES)+1}"; LS = f"Lists!$G$2:$G${len(STATUSES)+1}"; LSRC = f"Lists!$I$2:$I${len(SOURCES)+1}"
    LD = f"Lists!$K$2:$K${len(DIALECTS)+1}"; LO = f"Lists!$M$2:$M${len(OFFERS)+1}"; LP = f"Lists!$O$2:$O${len(PAY)+1}"

    # ---- Scripts (built before Leads so row refs are known)
    sScr.set_column(0,0,6); sScr.set_column(1,1,34); sScr.set_column(2,5,58)
    sScr.write(0,0,"SCRIPTS  |  نصوص الرسائل",title)
    sScr.write(1,0,"Placeholders: {name} = business name, {handle} = @instagram, {problem} = auto-picked from the 'x' marks on Leads, {me} = your name (cell C3). Edit freely - the Leads sheet reads these cells.",sub)
    sScr.write(2,1,"Your name / اسمك  ->",F(bold=True,align="right")); sScr.write(2,2,"[YOUR NAME]",inp)
    sScr.write(3,1,"Your WhatsApp / رقمك  ->",F(bold=True,align="right")); sScr.write(3,2,"[+961 XX XXX XXX]",inp)
    HR = 5  # header row index (Excel row 6)
    for j,d in enumerate(DIALECTS): sScr.write(HR-1,2+j,d,F(font_color="#9CA3AF",font_size=9,align="center"))
    sScr.write(HR-1,1,"(key row used by formulas - do not edit)",F(font_color="#9CA3AF",font_size=9,align="right"))
    sScr.write_row(HR,0,["#","Stage / المرحلة"],hdr)
    for j,d in enumerate(DIALECTS): sScr.write(HR,2+j,d+"  |  "+DIALECT_LABEL[d],hdr)
    sScr.set_row(HR,32)
    r = HR+1; srow = {}
    for key,ten,tar,when,txt in SCRIPTS:
        srow[key] = r+1   # excel row
        sScr.write(r,0,key,F(bold=True,align="center",valign="top",border=1))
        sScr.write_rich_string(r,1,F(bold=True),ten+"\n",F(bold=True,font_color="#B45309"),tar+"\n",F(italic=True,font_color="#555555"),when,cellw)
        for j,d in enumerate(DIALECTS):
            sScr.write(r,2+j,txt[d],cellar if d!="EN" else cellw)
        sScr.set_row(r,150 if key in ("1A","10","11") else 120 if key in ("1B","5","6","7","13") else 95)
        r += 1
    # problem table
    r += 1
    sScr.write(r,0,"PROBLEM PHRASES (auto-used in {problem}) / جمل المشاكل",sec); 
    for c in range(1,6): sScr.write_blank(r,c,None,sec)
    r += 1; sScr.write_row(r,0,["#","Problem (marked x on Leads)"],hdr)
    for j,d in enumerate(DIALECTS): sScr.write(r,2+j,d,hdr)
    prow0 = r+2  # excel row of first problem
    for i in range(6):
        r += 1
        sScr.write(r,0,i+1,F(align="center",border=1))
        sScr.write(r,1,(PROBLEM_NAMES[i] if i<5 else "GENERIC (no x marked)")+(" / "+PROBLEM_AR[i] if i<5 else " / عام"),cellw)
        for j,d in enumerate(DIALECTS): sScr.write(r,2+j,PROBLEMS[d][i],cellar if d!="EN" else cellw)
        sScr.set_row(r,34)
    prow1 = prow0+4; pgen = prow0+5
    sScr.freeze_panes(HR+1,2)
    hdr_row = HR   # excel row of dialect KEY row (plain keys)

    # ---- Leads
    sLeads.write(0,0,"LEADS DATABASE  |  قاعدة الليدز",title)
    sLeads.write(1,0,"Blue = you type. Black = automatic. Fill Business, Niche, Country, IG handle, Phone (with or without 0 / +), Dialect, mark problems with x. Then: click 'Open WhatsApp' and paste from 'Message to copy'.",sub)
    sLeads.write(2,0,"Phone: type exactly as you see it (03 123 456, +966 5x xxx xxxx...). The sheet adds the country code. If no phone -> use Instagram DM (the message column switches to the short DM script automatically).",sub)
    heads = ["ID","Date Added","Business Name\nاسم النشاط","Niche\nالمجال","Country\nالبلد","City\nالمدينة","IG Handle\nيوزر إنستغرام","Followers\nمتابعين","Phone (raw)\nالرقم",
             "Dialect\nاللهجة","Bio\nunclear","Highlights\nmissing","Posts look\nrandom","Irregular\nposting","No order\nbutton","# Problems","Priority","Suggested Offer\nالعرض المقترح",
             "Instagram\nlink","WhatsApp\nlink","Message to copy  |  الرسالة (انسخها)","Status\nالحالة","Source\nالمصدر","Last Contact\nآخر تواصل","Follow-ups\ndone","Next Follow-up\nالمتابعة الجاية",
             "Deal Value $\nقيمة الصفقة","Payment\nالدفع","Notes\nملاحظات","Check\nفحص","(helper) clean","(helper) WA number"]
    widths = [5,11,24,18,13,16,20,10,17,11,8,9,9,9,9,9,8,24,17,15,60,15,16,12,9,13,11,11,30,16,12,15]
    for c,(h,w) in enumerate(zip(heads,widths)):
        f = hdr2 if c in (18,19,20) else hdr3 if c in (9,10,11,12,13,14) else hdr
        sLeads.write(3,c,h,f); sLeads.set_column(c,c,w)
    sLeads.set_row(3,44); sLeads.freeze_panes(4,3)
    sLeads.set_column(30,31,14,None,{"level":1,"hidden":False})
    sLeads.autofilter(3,0,N1-1,len(heads)-1)
    CODE = f"VLOOKUP(E{{r}},{LCODE},2,FALSE)"
    idx_d = lambda r: f"MATCH(J{r},Scripts!$C${hdr_row}:$F${hdr_row},0)"
    demo_rows = [
      ["Sample Bakery","Bakery & Sweets","Lebanon","Beirut","samplebakery.test",1800,"03 123 456","AR-LB","x","x","","","x"],
      ["Sample Salon","Hair Salon","Saudi Arabia","Riyadh","samplesalon.test",5400,"0501234567","AR-GULF","","x","x","",""],
      ["Sample Boutique","Clothing Boutique","Egypt","Cairo","sampleboutique.test",900,"","AR-EG","x","","","x","x"],
    ]
    for i in range(N1-N0+1):
        r = N0+i; ri = r-1
        sLeads.write_formula(ri,0,f'=IF(C{r}="","",ROW()-{N0-1})',num,"")
        sLeads.write_blank(ri,1,None,inp_date)
        for c in (2,3,4,5,6,7,9,10,11,12,13,14,17+0-0): pass
        for c in (2,3,4,5,6): sLeads.write_blank(ri,c,None,inp)
        sLeads.write_blank(ri,7,None,inp); sLeads.write_blank(ri,8,None,inp_txt); sLeads.write_blank(ri,9,None,inp)
        for c in range(10,15): sLeads.write_blank(ri,c,None,F(border=1,border_color="#D1D5DB",font_color="#0000CC",align="center"))
        sLeads.write_formula(ri,15,f'=IF(C{r}="","",COUNTIF(K{r}:O{r},"x"))',F(border=1,border_color="#D1D5DB",align="center"),"")
        sLeads.write_formula(ri,16,f'=IF(C{r}="","",IF(AND(P{r}>=3,N(H{r})>=300),"A",IF(P{r}>=2,"B",IF(P{r}=1,"C","D"))))',F(border=1,border_color="#D1D5DB",align="center",bold=True),"")
        sLeads.write_formula(ri,17,f'=IF(C{r}="","",IF(P{r}=0,"-",IF(P{r}>=4,"Full Page Pack",IF(AND(K{r}="x",L{r}="x"),"Starter Pack",IF(K{r}="x","Profile Makeover",IF(L{r}="x","Highlights & Story Structure",IF(M{r}="x","Post Templates",IF(N{r}="x","30-Day Content Plan","Profile Makeover"))))))))',cell,"")
        sLeads.write_formula(ri,18,f'=IF(G{r}="","",HYPERLINK("https://www.instagram.com/"&SUBSTITUTE(G{r},"@","")&"/","@"&SUBSTITUTE(G{r},"@","")))',link,"")
        sLeads.write_formula(ri,19,f'=IF(AF{r}="","",IF(ISERROR(VALUE(AF{r})),"",HYPERLINK("https://wa.me/"&AF{r},"Open WhatsApp")))',link,"")
        prob = (f'IFERROR(INDEX(Scripts!$C${prow0}:$F${prow1},MATCH("x",K{r}:O{r},0),{idx_d(r)}),INDEX(Scripts!$C${pgen}:$F${pgen},{idx_d(r)}))')
        tmpl = f'SUBSTITUTE(IF(AF{r}="",INDEX(Scripts!$C${srow["1B"]}:$F${srow["1B"]},{idx_d(r)}),INDEX(Scripts!$C${srow["1A"]}:$F${srow["1A"]},{idx_d(r)})),CHAR(10)," ")'
        msg = (f'=IF(C{r}="","",IFERROR(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE({tmpl},"{{name}}",C{r}),"{{handle}}","@"&SUBSTITUTE(G{r},"@","")),'
               f'"{{problem}}",{prob}),"{{me}}",Scripts!$C$3),"<-- choose Dialect (column J)"))')
        sLeads.write_formula(ri,20,msg,F(border=1,border_color="#D1D5DB"),"")
        sLeads.write_blank(ri,21,None,inp); sLeads.write_blank(ri,22,None,inp); sLeads.write_blank(ri,23,None,inp_date)
        sLeads.write_blank(ri,24,None,inp)
        sLeads.write_formula(ri,25,f'=IF(OR(X{r}="",N(Y{r})>=3),"",IF(OR(V{r}="Won",V{r}="Lost",V{r}="Do Not Contact",V{r}="New",V{r}="Researched",V{r}="No Reply"),"",X{r}+IF(N(Y{r})=0,2,IF(Y{r}=1,4,7))))',date,"")
        sLeads.write_blank(ri,26,None,inp_usd); sLeads.write_blank(ri,27,None,inp); sLeads.write_blank(ri,28,None,inp)
        sLeads.write_formula(ri,29,f'=IF(C{r}="","",IF(AND(G{r}="",I{r}=""),"⚠ No contact",IF(AND(G{r}<>"",COUNTIF($G${N0}:$G${N1},G{r})>1),"⚠ Duplicate IG",IF(AF{r}="","OK (DM only)",IF(ISERROR(VALUE(AF{r})),"⚠ Check country",IF(OR(LEN(AF{r})<10,LEN(AF{r})>14),"⚠ Check phone","OK"))))))',cell,"")
        sLeads.write_formula(ri,30,f'=IF(I{r}="","",SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(SUBSTITUTE(I{r},"+","")," ",""),"-",""),"(",""),")",""))',cell,"")
        sLeads.write_formula(ri,31,f'=IF(AE{r}="","",IFERROR(IF(LEFT(AE{r},2)="00",MID(AE{r},3,20),IF(LEFT(AE{r},1)="0",{CODE.format(r=r)}&MID(AE{r},2,20),IF(LEFT(AE{r},LEN({CODE.format(r=r)}))={CODE.format(r=r)},AE{r},{CODE.format(r=r)}&AE{r}))),"CHECK COUNTRY"))',cell,"")
        if demo and i < len(demo_rows):
            d = demo_rows[i]
            sLeads.write(ri,1,"2026-12-02",inp_date); 
            for c,v in zip((2,3,4,5,6,7),d[:6]): sLeads.write(ri,c,v,inp)
            sLeads.write_string(ri,8,d[6],inp_txt); sLeads.write(ri,9,d[7],inp)
            for c,v in zip(range(10,15),d[8:13]): sLeads.write(ri,c,v,inp)
            if i==0: sLeads.write(ri,21,"Contacted",inp); sLeads.write_datetime(ri,23,__import__("datetime").datetime(2026,11,30),inp_date); sLeads.write(ri,24,0,inp)
    rng = f"A{N0}:AF{N1}"
    dv = lambda col,src,et="stop": sLeads.data_validation(f"{col}{N0}:{col}{N1}",{"validate":"list","source":"="+src,"error_type":et})
    dv("D",LN,"information"); dv("E",LC); dv("J",LD); dv("V",LS); dv("W",LSRC,"information"); dv("AB",LP)
    for col in "KLMNO": sLeads.data_validation(f"{col}{N0}:{col}{N1}",{"validate":"list","source":["x"],"error_type":"stop"})
    # conditional formats
    cf = sLeads.conditional_format
    for st,colr in (("Won","#BBF7D0"),("Lost","#FECACA"),("Do Not Contact","#E5E7EB"),("No Reply","#E5E7EB"),("Interested","#FEF08A"),("Negotiating","#FDE68A"),("Replied","#BFDBFE"),("Sent Examples","#DDD6FE"),("Contacted","#E0F2FE")):
        cf(f"V{N0}:V{N1}",{"type":"cell","criteria":"==","value":f'"{st}"',"format":wb.add_format({"bg_color":colr})})
    cf(f"Q{N0}:Q{N1}",{"type":"cell","criteria":"==","value":'"A"',"format":wb.add_format({"bg_color":"#86EFAC","bold":True})})
    cf(f"Q{N0}:Q{N1}",{"type":"cell","criteria":"==","value":'"D"',"format":wb.add_format({"font_color":"#9CA3AF"})})
    cf(f"AD{N0}:AD{N1}",{"type":"text","criteria":"begins with","value":"⚠","format":wb.add_format({"font_color":"#B91C1C","bold":True})})
    cf(f"Z{N0}:Z{N1}",{"type":"formula","criteria":f'=AND(ISNUMBER(Z{N0}),Z{N0}<=TODAY())',"format":wb.add_format({"bg_color":"#FDBA74","bold":True})})

    # ---- Dashboard
    L = lambda col: f"Leads!${col}${N0}:${col}${N1}"
    sDash.set_column(0,0,3); sDash.set_column(1,8,17)
    sDash.write(0,1,"DASHBOARD  |  لوحة المتابعة",title); sDash.write(1,1,"Everything here is automatic from the Leads sheet.",sub)
    contacted = "+".join(f'COUNTIF({L("V")},"{s}")' for s in ("Contacted","Replied","Interested","Sent Examples","Negotiating","Won","Lost","No Reply"))
    replied = "+".join(f'COUNTIF({L("V")},"{s}")' for s in ("Replied","Interested","Sent Examples","Negotiating","Won"))
    kp = [("Total leads\nإجمالي الليدز",f'=COUNTA({L("C")})',bigk),
          ("Contacted\nتم التواصل",f'={contacted}',bigk),
          ("Replied (any)\nردّوا",f'={replied}',bigk),
          ("Won clients\nزباين",f'=COUNTIF({L("V")},"Won")',bigk),
          ("Follow-ups due today\nمتابعات اليوم",f'=COUNTIF({L("Z")},"<="&TODAY())',bigk),
          ("Reply rate\nنسبة الردود",f'=IFERROR(({replied})/({contacted}),0)',bigp),
          ("Close rate (of replies)\nنسبة الإغلاق",f'=IFERROR(COUNTIF({L("V")},"Won")/({replied}),0)',bigp),
          ("Revenue (Won) $\nالمبيعات",f'=SUMIFS({L("AA")},{L("V")},"Won")',bigu)]
    for i,(lab,fm,fmt) in enumerate(kp):
        row = 3 if i<4 else 6; col = 1+ (i%4)*2
        sDash.merge_range(row,col,row,col+1,lab,kl); sDash.merge_range(row+1,col,row+1,col+1,"",fmt); sDash.write_formula(row+1,col,fm,fmt,0)
        sDash.set_row(row,34); sDash.set_row(row+1,38)
    sDash.merge_range(9,1,9,2,"Collected $ (Paid)",kl); sDash.write_formula(9,3,f'=SUMIFS({L("AA")},{L("V")},"Won",{L("AB")},"Paid")',usd,0)
    sDash.merge_range(10,1,10,2,"Lebanon share (target 80%)",kl); sDash.write_formula(10,3,f'=IFERROR(COUNTIF({L("E")},"Lebanon")/COUNTA({L("C")}),0)',pct,0)
    sDash.merge_range(11,1,11,2,"Priority A leads",kl); sDash.write_formula(11,3,f'=COUNTIF({L("Q")},"A")',num,0)
    sDash.write(13,1,"Pipeline by status",hdr); sDash.write(13,2,"Count",hdr)
    for i,s in enumerate(STATUSES):
        sDash.write(14+i,1,s,cell); sDash.write_formula(14+i,2,f'=COUNTIF({L("V")},"{s}")',num,0)
    sDash.write(13,4,"Leads by country",hdr); sDash.write(13,5,"Count",hdr); sDash.write(13,6,"Share",hdr)
    for i,(c,_) in enumerate(COUNTRIES):
        sDash.write(14+i,4,c,cell); sDash.write_formula(14+i,5,f'=COUNTIF({L("E")},"{c}")',num,0)
        sDash.write_formula(14+i,6,f'=IFERROR(F{15+i}/COUNTA({L("C")}),0)',pct,0)
    ch = wb.add_chart({"type":"bar"}); ch.add_series({"name":"Leads","categories":f"=Dashboard!$B$15:$B${14+len(STATUSES)}","values":f"=Dashboard!$C$15:$C${14+len(STATUSES)}","fill":{"color":CORAL}})
    ch.set_title({"name":"Pipeline"}); ch.set_legend({"none":True}); ch.set_y_axis({"reverse":True}); ch.set_size({"width":520,"height":330})
    sDash.insert_chart("H4",ch,{"x_offset":120,"y_offset":0}) if False else sDash.insert_chart("I4",ch)
    sDash.set_column(8,8,3)

    # ---- Hunt Plan
    sHunt.write(0,0,"HUNT PLAN  |  خطة الصيد - 208 مهمة بحث جاهزة",title)
    sHunt.write(1,0,"Each row = a 15-minute search task. Click the links, find pages with problems, copy name + handle + phone into Leads. Mark Done. Lebanon rows target 10 leads, other countries 4 (= 80% / 20%).",sub)
    hh = ["#","Region","Country","City","Niche (EN)","المجال","Google Maps\n(phone + website)","Instagram hashtag","Google: site:instagram","Target\nleads","Found","Done?"]
    for c,(h,w) in enumerate(zip(hh,[5,10,13,20,24,16,17,17,17,8,8,9])): sHunt.write(3,c,h,hdr); sHunt.set_column(c,c,w)
    sHunt.set_row(3,34); sHunt.freeze_panes(4,0)
    rows = []
    for city in LB_CITIES:
        for en,ar in NICHES: rows.append(("Lebanon","Lebanon",city,en,ar,10))
    ar_of = dict(NICHES)
    for country,city in OTHER:
        for en in OTHER_NICHES: rows.append(("Other",country,city,en,ar_of[en],4))
    # Lebanon first, Gaza last (already so)
    for i,(reg,country,city,en,ar,tgt) in enumerate(rows):
        ri = 4+i; r = ri+1
        cname = city.split(" (")[0].split(" / ")[0]
        place = f"{en.split(' (')[0].split(' / ')[0]} in {cname}, {country}"
        sHunt.write(ri,0,i+1,num); sHunt.write(ri,1,reg,cell); sHunt.write(ri,2,country,cell); sHunt.write(ri,3,city,cell); sHunt.write(ri,4,en,cell); sHunt.write(ri,5,ar,cell)
        sHunt.write_url(ri,6,"https://www.google.com/maps/search/"+q(place).replace("+","%20"),link,"Open Maps")
        tag = tagify(cname)+tagify(en.split(" (")[0].replace("&","").replace("/",""))
        sHunt.write_url(ri,7,f"https://www.instagram.com/explore/tags/{tag}/",link,"#"+tag[:14]+"…")
        sHunt.write_url(ri,8,"https://www.google.com/search?q="+q(f'site:instagram.com "{cname}" "{en.split(" (")[0]}" WhatsApp'),link,"Open Google")
        sHunt.write(ri,9,tgt,num); sHunt.write_blank(ri,10,None,inp); sHunt.write_blank(ri,11,None,inp)
    last = 4+len(rows)
    sHunt.data_validation(4,11,last-1,11,{"validate":"list","source":["Done","Skip"]})
    sHunt.write(2,8,"TOTAL target:",F(bold=True,align="right")); sHunt.write_formula(2,9,f"=SUM(J5:J{last})",F(bold=True,border=1),0)
    sHunt.write(2,10,"Found:",F(bold=True,align="right")); sHunt.write_formula(2,11,f"=SUM(K5:K{last})",F(bold=True,border=1),0)
    sHunt.write(2,4,"Lebanon target:",F(bold=True,align="right")); sHunt.write_formula(2,5,f'=SUMIFS(J5:J{last},B5:B{last},"Lebanon")',F(bold=True,border=1),0)
    sHunt.write(2,6,"Other target:",F(bold=True,align="right")); sHunt.write_formula(2,7,f'=SUMIFS(J5:J{last},B5:B{last},"Other")',F(bold=True,border=1),0)
    sHunt.autofilter(3,0,last-1,len(hh)-1)
    sHunt.conditional_format(4,0,last-1,11,{"type":"formula","criteria":'=$L5="Done"',"format":wb.add_format({"bg_color":"#DCFCE7"})})

    # ---- Playbook
    sPlay.set_column(0,0,3); sPlay.set_column(1,1,78); sPlay.set_column(2,2,78)
    sPlay.write(0,1,"PLAYBOOK  |  خطة العمل - وين بتبعت وشو بتبعت",title)
    r = 2
    for secname,items in PLAYBOOK:
        sPlay.merge_range(r,1,r,2,secname,sec); r += 1
        for en,lb in items:
            sPlay.write(r,1,en,cellw); sPlay.write(r,2,lb,cellar)
            sPlay.set_row(r,max(34,16*(max(len(en),len(lb))//62+1))); r += 1
        r += 1
    sPlay.merge_range(r,1,r,2,"9. 30-DAY SPRINT / خطة 30 يوم",sec); r += 1
    sPlay.write_row(r,1,["Week - focus  |  الأسبوع - التركيز","Targets"],hdr); r += 1
    sprint = [("Week 1 - Setup + proof / تجهيز وإثبات","Set up WhatsApp Business + your own IG portfolio; fix 3 proof pages; research 60 leads; send ~100 messages (ramp 10->20/day)."),
              ("Week 2 - First real outreach / أول حملة","Research 150 leads; send ~150 first messages (25/day) + follow-ups; collect first replies; close first paid clients."),
              ("Week 3 - Scale routine / ثبّت الروتين","Research 180; send ~210 (35/day) + follow-ups; add 2 new before/after to your portfolio; ask every client for a referral."),
              ("Week 4 - Referrals + monthly plans / ترشيحات واشتراكات","Research 180; send ~210 + follow-ups; pitch 'Monthly Growth' to every delivered client; review Dashboard and cut what does not reply.")]
    for a,b in sprint:
        sPlay.write(r,1,a,cellw); sPlay.write(r,2,b,cellw); sPlay.set_row(r,48); r += 1
    sPlay.write(r+1,1,"Base-case clients from ~670 messages (Funnel assumptions):",F(bold=True,align="right")); sPlay.write_formula(r+1,2,"=ROUND(670*Funnel!$C$15,0)",F(bold=True,border=1,align="left"),0)

    # ---- Funnel
    sFun.set_column(0,0,3); sFun.set_column(1,1,46); sFun.set_column(2,5,18)
    sFun.write(0,1,"FUNNEL CALCULATOR  |  حاسبة الأرقام",title)
    sFun.write(1,1,"Yellow cells are MY ASSUMPTIONS, not facts. After ~100 real messages replace them with your Dashboard numbers.",warn)
    rows_f = [("Messages sent per day",35,inp_num),("Working days per month",26,inp_num),("Reply rate (replies / messages)",0.12,inp_pct),
              ("Interested rate (interested / replies)",0.5,inp_pct),("Close rate (paid / interested)",0.35,inp_pct),("Average deal value $",60,inp_num),("Target clients",200,inp_num)]
    for i,(lab,v,f) in enumerate(rows_f):
        sFun.write(3+i,1,lab,cell); sFun.write(3+i,2,v,f)
    sFun.write(11,1,"RESULTS (base case)",sec); sFun.write_blank(11,2,None,sec)
    sFun.write(12,1,"Messages per month",cell); sFun.write_formula(12,2,"=C4*C5",num,0)
    sFun.write(13,1,"Replies per month",cell); sFun.write_formula(13,2,"=C13*C6",num,0)
    sFun.write(14,1,"Message -> paid client conversion",cell); sFun.write_formula(14,2,"=C6*C7*C8",F(border=1,num_format="0.00%"),0)
    sFun.write(15,1,"New clients per month",cell); sFun.write_formula(15,2,"=C13*C15",F(border=1,num_format="0.0"),0)
    sFun.write(16,1,"Revenue per month $",cell); sFun.write_formula(16,2,"=C16*C9",usd,0)
    sFun.write(17,1,"Months to reach target clients (cold outreach only)",cell); sFun.write_formula(17,2,'=IFERROR(C10/C16,"-")',F(border=1,num_format="0.0"),0)
    sFun.write(18,1,"Messages needed for target clients",cell); sFun.write_formula(18,2,'=IFERROR(C10/C15,"-")',F(border=1,num_format="#,##0"),0)
    sFun.write(20,1,"YOUR REAL NUMBERS (from Dashboard)",sec); sFun.write_blank(20,2,None,sec)
    sFun.write(21,1,"Reply rate",cell); sFun.write_formula(21,2,"=Dashboard!D8",pct,0)
    sFun.write(22,1,"Close rate of replies",cell); sFun.write_formula(22,2,"=Dashboard!F8",pct,0)
    sFun.write(24,1,"SCENARIOS",sec); sFun.write_blank(24,2,None,sec); sFun.write_blank(24,3,None,sec); sFun.write_blank(24,4,None,sec)
    sFun.write_row(25,1,["","Pessimistic","Base","Optimistic"],hdr)
    sc = [("Reply rate",[0.06,0.12,0.2]),("Interested / replies",[0.4,0.5,0.6]),("Close / interested",[0.2,0.35,0.45])]
    for i,(lab,vals) in enumerate(sc):
        sFun.write(26+i,1,lab,cell)
        for j,v in enumerate(vals): sFun.write(26+i,2+j,v,inp_pct)
    sFun.write(29,1,"Clients per month at your daily volume",cell)
    sFun.write(30,1,"Months to target",cell)
    for j,col in enumerate("CDE"):
        sFun.write_formula(29,2+j,f"=$C$13*{col}27*{col}28*{col}29",F(border=1,num_format="0.0",bold=True),0)
        sFun.write_formula(30,2+j,f'=IFERROR($C$10/{col}30,"-")',F(border=1,num_format="0.0"),0)

    # ---- Pricing
    sPrice.set_column(0,0,3); sPrice.set_column(1,1,32); sPrice.set_column(2,2,22); sPrice.set_column(3,3,60); sPrice.set_column(4,4,14); sPrice.set_column(5,5,12)
    sPrice.write(0,1,"PRICING  |  الأسعار (اقتراح - انت بتقرّر)",title)
    sPrice.write(1,1,"Suggested starting prices for Lebanon / Arab SMEs. Change the blue cells; the catalogue PDF uses the same numbers - tell me and I regenerate it.",warn)
    sPrice.write_row(3,1,["Service","بالعربي","Includes","Delivery","Price $"],hdr)
    sv = [("Profile Makeover","تظبيط البروفايل","Bio, name keyword, profile picture, WhatsApp button + link, category","24-48h",25),
          ("Highlights & Story Structure","أيقونات الهايلايت","6-8 custom covers + what to put in each highlight","24h",15),
          ("Post Templates","قوالب البوستات","12 branded editable templates (offer, product, review, announcement)","2-3 days",40),
          ("30-Day Content Plan","خطة محتوى 30 يوم","30 post ideas + captions + hashtags + best times","3 days",35),
          ("Short Reels Pack","ريلز قصيرة","4 edited reels (15-30s) with captions and music from the client's clips","4-5 days",45)]
    for i,(a,b,c,d,p) in enumerate(sv):
        sPrice.write(4+i,1,a,cell); sPrice.write(4+i,2,b,cell); sPrice.write(4+i,3,c,cellw); sPrice.write(4+i,4,d,cell); sPrice.write(4+i,5,p,inp_usd)
    sPrice.write_row(10,1,["Package","بالعربي","Includes","Value if bought separately","Price $"],hdr3)
    sPrice.write(11,1,"Starter Pack",cell); sPrice.write(11,2,"باقة الانطلاقة",cell); sPrice.write(11,3,"Profile Makeover + Highlights",cellw); sPrice.write_formula(11,4,"=F5+F6",usd,0); sPrice.write(11,5,35,inp_usd)
    sPrice.write(12,1,"Full Page Pack",cell); sPrice.write(12,2,"باقة الصفحة الكاملة",cell); sPrice.write(12,3,"Starter + 12 Post Templates + 30-Day Content Plan",cellw); sPrice.write_formula(12,4,"=F5+F6+F7+F8",usd,0); sPrice.write(12,5,95,inp_usd)
    sPrice.write(13,1,"Monthly Growth",cell); sPrice.write(13,2,"باقة النمو الشهرية",cell); sPrice.write(13,3,"Per month: 12 designed posts + captions + 4 reels + monthly report",cellw); sPrice.write(13,4,"monthly",cell); sPrice.write(13,5,120,inp_usd)
    sPrice.write(15,1,"Rule: 50% deposit before starting. 2 free revisions. Extra revisions at your own price.",wrap)
    sPrice.write(16,1,"Saving shown to the client on Full Page Pack:",cell); sPrice.write_formula(16,5,"=E13-F13",usd,0)

    # ---- START HERE
    sStart.set_column(0,0,3); sStart.set_column(1,1,70); sStart.set_column(2,2,70)
    sStart.write(0,1,"START HERE  |  ابدأ من هون",title)
    sStart.write(1,1,"Instagram leads CRM + outreach machine  -  Lebanon 80% / Arab countries 20%",sub)
    steps = [("1. Open 'Scripts' -> type YOUR name in C3. Check the texts once (they are editable).","1. افتح 'Scripts' ← اكتب اسمك بالخانة C3. راجع النصوص مرة (فيك تعدّلها)."),
             ("2. Open 'Hunt Plan' -> pick a row -> click Google Maps / hashtag / Google link -> find pages with weak bios, no highlights, random posts.","2. افتح 'Hunt Plan' ← اختار صف ← اضغط رابط Maps / الهاشتاغ / Google ← دوّر على صفحات بايو ضعيف، ما في هايلايت، بوستات عشوائية."),
             ("3. Copy each lead into 'Leads' (blue cells). Mark 1-3 problems with x. Choose Dialect. Everything else fills itself.","3. انقل كل ليد لـ'Leads' (الخانات الزرقا). حط x على 1-3 مشاكل. اختار اللهجة. الباقي بيتعبّى لحاله."),
             ("4. Click 'Open WhatsApp', Ctrl+C the cell in 'Message to copy' (it is one line, so no quotes), paste, send. No phone? Use Instagram DM (the message switches to the short DM text).","4. اضغط 'Open WhatsApp'، الصق النص من 'Message to copy'، ابعت. ما في رقم؟ DM على إنستغرام (الرسالة بتتبدّل لنسخة الـDM القصيرة)."),
             ("5. Set Status + Last Contact. The sheet tells you the next follow-up date (orange = due). Dashboard shows reply and close rates.","5. حدّد الـStatus و Last Contact. الملف بيعطيك تاريخ المتابعة الجاية (برتقالي = مستحق). الداشبورد بيعرض نسبة الردود والإغلاق."),
             ("6. When someone says yes -> send the catalogue PDF (script 5). Take 50% deposit. Deliver. Ask for a referral (script 12).","6. لما حدا يقول أكيد ← ابعت الكاتالوج PDF (نص 5). خود 50% مقدّم. سلّم. اطلب ترشيح (نص 12).")]
    sStart.write_row(3,1,["English","لبناني"],hdr)
    for i,(a,b) in enumerate(steps):
        sStart.write(4+i,1,a,cellw); sStart.write(4+i,2,b,cellar); sStart.set_row(4+i,46)
    sStart.merge_range(11,1,11,2,"HONEST NOTES  |  ملاحظات صريحة",sec)
    notes = [("This file contains NO real phone numbers. I did not invent any: fake numbers waste your time and can get your WhatsApp banned. The Hunt Plan gives 208 ready search tasks (target 1,600 leads).","هالملف ما فيه أي رقم حقيقي. ما اخترعت أرقام: الأرقام الوهمية بتضيّع وقتك وبتعرّض واتساب للحظر. الـHunt Plan فيه 208 مهمة بحث جاهزة (هدف 1,600 ليد)."),
             ("Funnel numbers are assumptions until you have your own data (~100 messages).","أرقام الـFunnel افتراضات لحد ما يصير عندك داتا حقيقية (~100 رسالة)."),
             ("Prices in 'Pricing' are suggestions. You decide.","الأسعار بصفحة 'Pricing' اقتراحات. القرار إلك.")]
    for i,(a,b) in enumerate(notes):
        sStart.write(12+i,1,a,cellw); sStart.write(12+i,2,b,cellar); sStart.set_row(12+i,48)
    sStart.activate()
    wb.close()

if __name__ == "__main__":
    build("/home/user/Claude/outreach/Leads_Database_Instagram_CRM.xlsx")
    build("/tmp/claude-0/-home-user-Claude/9e23ebc9-f802-5d6a-a1d3-ef62ce50146d/scratchpad/test_demo.xlsx", demo=True)
    print("built")
