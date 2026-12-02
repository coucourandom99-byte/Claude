# -*- coding: utf-8 -*-
import sys, urllib.parse, xlsxwriter
sys.path.insert(0, "/home/user/Claude/outreach/src")
from content import *

O0, O1 = 5, 304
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
    sOrd = wb.add_worksheet("Orders"); sTask = wb.add_worksheet("Tasks")
    sHunt = wb.add_worksheet("Hunt Plan"); sScr = wb.add_worksheet("Scripts"); sPlay = wb.add_worksheet("Playbook")
    sMenu = wb.add_worksheet("Menu"); sPack = wb.add_worksheet("Packages"); sFin = wb.add_worksheet("Finance")
    sFun = wb.add_worksheet("Funnel"); sLists = wb.add_worksheet("Lists")
    for sh, c in ((sStart,NAVY),(sDash,CORAL),(sLeads,TEAL),(sOrd,"#16A34A"),(sTask,"#16A34A"),(sHunt,TEAL),(sScr,"#7C3AED"),(sPlay,"#7C3AED"),(sMenu,CORAL),(sPack,CORAL),(sFin,"#16A34A"),(sFun,CORAL),(sLists,"#9CA3AF")): sh.set_tab_color(c)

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
    sLists.write(0,18,"Orderable item",hdr); sLists.write(0,19,"List price",hdr); sLists.write(0,20,"Est. minutes",hdr)
    NM, NP = len(MENU), len(PACKAGES)
    for i in range(NM):
        sLists.write_formula(i+1,18,f"=Menu!C{6+i}",None,MENU[i][3]); sLists.write_formula(i+1,19,f"=Menu!F{6+i}",None,MENU[i][6]); sLists.write_formula(i+1,20,f"=Menu!G{6+i}",None,MENU[i][7])
    for j in range(NP):
        sLists.write_formula(NM+1+j,18,f"=Packages!B{6+j}",None,PACKAGES[j][1]); sLists.write_formula(NM+1+j,19,f"=Packages!R{6+j}",None,PACKAGES[j][7]); sLists.write_formula(NM+1+j,20,f"=Packages!U{6+j}",None,pkg_stats(PACKAGES[j])[1])
    ORD_LAST = NM+NP+1
    sLists.set_column(0,16,22)
    LC = f"Lists!$A$2:$A${len(COUNTRIES)+1}"; LCODE = f"Lists!$A$2:$B${len(COUNTRIES)+1}"
    LN = f"Lists!$D$2:$D${len(NICHES)+1}"; LS = f"Lists!$G$2:$G${len(STATUSES)+1}"; LSRC = f"Lists!$I$2:$I${len(SOURCES)+1}"
    LORD = f"Lists!$S$2:$S${len(MENU)+len(PACKAGES)+1}"; LORDT = f"Lists!$S$2:$U${len(MENU)+len(PACKAGES)+1}"
    LD = f"Lists!$K$2:$K${len(DIALECTS)+1}"; LO = f"Lists!$M$2:$M${len(OFFERS)+1}"; LP = f"Lists!$O$2:$O${len(PAY)+1}"

    # ---- Scripts (built before Leads so row refs are known)
    sScr.set_column(0,0,6); sScr.set_column(1,1,34); sScr.set_column(2,5,58)
    sScr.write(0,0,"SCRIPTS  |  نصوص الرسائل",title)
    sScr.write(1,0,"Placeholders: {name} = business name, {handle} = @instagram, {problem} = auto-picked from the 'x' marks on Leads, {me} = your name (cell C3). Edit freely - the Leads sheet reads these cells.",sub)
    sScr.write(2,1,"Your name / اسمك  ->",F(bold=True,align="right")); sScr.write(2,2,"Created Here Studio",inp)
    sScr.write(3,1,"Your WhatsApp / رقمك  ->",F(bold=True,align="right")); sScr.write(3,2,"+961 78 753 246",inp)
    HR = 5  # header row index (Excel row 6)
    for j,d in enumerate(DIALECTS): sScr.write(HR-1,2+j,d,F(font_color="#9CA3AF",font_size=9,align="center"))
    sScr.write(HR-1,1,"(key row used by formulas - do not edit)",F(font_color="#9CA3AF",font_size=9,align="right"))
    sScr.write_row(HR,0,["#","Stage / المرحلة"],hdr)
    for j,d in enumerate(DIALECTS): sScr.write(HR,2+j,d+"  |  "+DIALECT_LABEL[d],hdr)
    sScr.set_row(HR,32)
    r = HR+1; srow = {}
    for key,ten,tar,when,txt in sorted(SCRIPTS,key=lambda t:(int(''.join(ch for ch in t[0] if ch.isdigit())),t[0])):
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
        sLeads.write_formula(ri,17,f'=IF(C{r}="","",IF(P{r}=0,"-",IF(P{r}>=4,"Business from Zero",IF(P{r}=3,"Ready to Launch",IF(AND(K{r}="x",L{r}="x"),"Start Me Up",IF(K{r}="x","Instagram bio makeover",IF(L{r}="x","5 highlight covers",IF(M{r}="x","Brand colors & fonts",IF(N{r}="x","1-week content ideas","WhatsApp Business setup")))))))))',cell,"")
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

    # business tracker block on Dashboard
    OL = lambda col: f"Orders!${col}${O0}:${col}${O1}"
    sDash.merge_range(27,1,27,6,"BUSINESS TRACKER  |  تتبّع البزنس",sec)
    bt = [("Orders (not cancelled)",f'=COUNTA({OL("C")})-COUNTIF({OL("K")},"Cancelled")',num),
          ("Revenue charged $",f'=SUMIFS({OL("I")},{OL("K")},"<>Cancelled")',usd),
          ("Collected so far $",f'=SUM({OL("L")})',usd),
          ("Outstanding balance $",f'=SUMIFS({OL("M")},{OL("K")},"<>Cancelled")',usd),
          ("Average order $",f'=IFERROR(SUMIFS({OL("I")},{OL("K")},"<>Cancelled")/(COUNTA({OL("C")})-COUNTIF({OL("K")},"Cancelled")),0)',F(border=1,border_color="#D1D5DB",num_format='"$"0.0')),
          ("Real $ / hour (orders with minutes)",f'=IFERROR(SUMIFS({OL("I")},{OL("Q")},">0",{OL("K")},"<>Cancelled")/(SUMIFS({OL("Q")},{OL("K")},"<>Cancelled")/60),0)',F(border=1,border_color="#D1D5DB",num_format='"$"0.0')),
          ("Orders needing action",f'=COUNTIF({OL("V")},"⚠*")+COUNTIF({OL("V")},"Offer upsell")+COUNTIF({OL("V")},"Ask referral")',num),
          ("Tasks done %",f'=IFERROR(COUNTIF(Tasks!$I$5:$I$80,"Done")/COUNTA(Tasks!$C$5:$C$80),0)',pct),
          ("Tasks overdue",f'=COUNTIFS(Tasks!$F$5:$F$80,"<"&TODAY(),Tasks!$I$5:$I$80,"<>Done",Tasks!$I$5:$I$80,"<>Skipped",Tasks!$C$5:$C$80,"<>")',num),
          ("Net profit (Finance) $",f'=Finance!$L$17',usd)]
    for i,(lab,fm,fmt) in enumerate(bt):
        sDash.merge_range(28+i,1,28+i,3,lab,kl); sDash.write_formula(28+i,4,fm,fmt,0)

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
              ("Interested rate (interested / replies)",0.5,inp_pct),("Close rate (paid / interested)",0.35,inp_pct),("Average deal value $ (mix of $5 micro jobs and packages)",15,inp_num),("Target clients",200,inp_num)]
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

    # ---- Menu
    sMenu.set_column(0,0,6); sMenu.set_column(1,1,11); sMenu.set_column(2,2,36); sMenu.set_column(3,3,32); sMenu.set_column(4,4,52); sMenu.set_column(5,6,9); sMenu.set_column(7,7,9); sMenu.set_column(8,9,10)
    sMenu.write(0,0,"SERVICE MENU  |  قائمة الخدمات - من 3$",title)
    sMenu.write(1,0,"Blue = prices you can change (they flow to Orders, Packages and Dashboard). Minutes are MY ESTIMATES with templates ready (low confidence) - replace with your real time after 10 orders.",warn)
    sMenu.write(2,0,"Advertise: 'starting $5'. Keep the full detail here, in the catalogue PDF and in a 'Prices' highlight.",sub)
    sMenu.write_row(4,0,["ID","Category","Service","بالعربي","Limits / what is included","Price $","Est. min","$ / hour","Delivery","Tier"],hdr)
    for i,m in enumerate(MENU):
        r = 5+i; x = r+1
        sMenu.write(r,0,m[0],cell); sMenu.write(r,1,m[1],cell); sMenu.write(r,2,m[3],cell); sMenu.write(r,3,m[4],cell); sMenu.write(r,4,m[5],cellw)
        sMenu.write(r,5,m[6],inp_usd); sMenu.write(r,6,m[7],inp)
        sMenu.write_formula(r,7,f'=IFERROR(F{x}/(G{x}/60),"")',F(border=1,border_color="#D1D5DB",num_format='"$"0.0'),0)
        sMenu.write(r,8,m[8],cell); sMenu.write(r,9,m[9],cell)
    ML = 5+len(MENU)
    sMenu.conditional_format(5,7,ML-1,7,{"type":"cell","criteria":"<","value":10,"format":wb.add_format({"bg_color":"#FECACA"})})
    sMenu.conditional_format(5,7,ML-1,7,{"type":"cell","criteria":">=","value":15,"format":wb.add_format({"bg_color":"#BBF7D0"})})
    sMenu.write(ML+1,2,"Red = under $10/hour (fix template or raise price). Green = $15+/hour.",sub)
    sMenu.autofilter(4,0,ML-1,9); sMenu.freeze_panes(5,3)
    MID = f"Menu!$A$6:$A${ML}"; MPR = f"Menu!$F$6:$F${ML}"; MMN = f"Menu!$G$6:$G${ML}"

    # ---- Packages
    sPack.set_column(0,0,5); sPack.set_column(1,1,20); sPack.set_column(2,2,18); sPack.set_column(3,3,50); sPack.set_column(4,11,6); sPack.set_column(12,12,8)
    sPack.set_column(13,17,11); sPack.set_column(18,21,11)
    sPack.write(0,0,"PACKAGES  |  الباقات",title)
    sPack.write(1,0,"Fill the Menu IDs each package contains (D..K area). Value, saving, minutes and $/hour are automatic. Change the price in blue.",warn)
    heads2 = ["ID","Package","بالعربي","What you get","Item 1","Item 2","Item 3","Item 4","Item 5","Item 6","Item 7","Item 8","Extra min","","","","","Price $","Separate value $","You save","Total min","$ / hour","Billing"]
    # layout: A ID, B name, C ar, D desc, E..L items(8), M extra min, R price, S value, T save, U minutes, V $/h, W billing
    for c,h in enumerate(heads2):
        if h!="": sPack.write(4,c,h,hdr)
    sPack.set_column(17,17,10); sPack.set_column(18,22,12)
    for j,pk in enumerate(PACKAGES):
        r = 5+j; x = r+1
        sPack.write(r,0,pk[0],cell); sPack.write(r,1,pk[1],cell); sPack.write(r,2,pk[2],cell); sPack.write(r,3,pk[3]+"  |  "+pk[4],cellw)
        for k in range(8): sPack.write(r,4+k,pk[5][k] if k<len(pk[5]) else "",inp)
        sPack.write(r,12,pk[6],inp); sPack.write(r,17,pk[7],inp_usd)
        sPack.write_formula(r,18,f'=SUMPRODUCT(SUMIF({MID},E{x}:L{x},{MPR}))',usd,pkg_stats(pk)[0])
        sPack.write_formula(r,19,f'=IF(R{x}>=S{x},"-",1-R{x}/S{x})',pct,0)
        sPack.write_formula(r,20,f'=SUMPRODUCT(SUMIF({MID},E{x}:L{x},{MMN}))+M{x}',num,pkg_stats(pk)[1])
        sPack.write_formula(r,21,f'=IFERROR(R{x}/(U{x}/60),"")',F(border=1,border_color="#D1D5DB",num_format='"$"0.0'),0)
        sPack.write(r,22,pk[8],cell); sPack.set_row(r,42)
    sPack.write(5+len(PACKAGES)+1,1,"Quick Fix: value shown for the cheapest item only (you pick one). Monthly packages are priced on their own - 'You save' shows - when the price is above the sum.",sub)
    sPack.write(5+len(PACKAGES)+2,1,"Honest check: Business from Zero and Ready to Launch only pay ~$10-12/hour. They work as hooks if every piece comes from a template. Watch the $/hour column.",warn)

    # ---- Orders
    sOrd.write(0,0,"ORDERS  |  الطلبات والتتبّع",title)
    sOrd.write(1,0,"One row per order. Pick the item from the dropdown (price fills itself). Deposit rule: up to $15 = 100% upfront, above $15 = 50%. Track minutes to see your real $/hour.",sub)
    oh = ["Order #","Date","Client / Business","WhatsApp / IG","Item / Package","Qty","List price $","Discount $","Price charged $","Deposit due $","Status","Paid so far $","Balance $","Due date","Delivered","Revisions used","Minutes spent","$ / hour","Upsell offered?","Referral / review asked?","Notes","Check"]
    ow = [8,11,24,20,34,6,10,10,12,11,15,11,10,11,11,10,10,9,11,13,28,16]
    for c,(h,w) in enumerate(zip(oh,ow)): sOrd.write(3,c,h,hdr if c not in (8,12,17) else hdr2); sOrd.set_column(c,c,w)
    sOrd.set_row(3,36); sOrd.freeze_panes(4,3); sOrd.autofilter(3,0,O1-1,len(oh)-1)
    ORD_STAT = ["Quoted","Deposit paid","In progress","Preview sent","Revision","Delivered","Paid in full","Cancelled"]
    for i in range(O1-O0+1):
        r = O0+i; ri = r-1
        sOrd.write_formula(ri,0,f'=IF(C{r}="","","O-"&TEXT(ROW()-{O0-1},"000"))',cell,"")
        sOrd.write_blank(ri,1,None,inp_date)
        for c in (2,3,4): sOrd.write_blank(ri,c,None,inp)
        sOrd.write(ri,5,"",inp)
        sOrd.write_formula(ri,6,f'=IF(E{r}="","",IFERROR(VLOOKUP(E{r},{LORDT},2,FALSE)*IF(F{r}="",1,F{r}),"pick from list"))',usd,"")
        sOrd.write_blank(ri,7,None,inp_usd)
        sOrd.write_formula(ri,8,f'=IF(ISNUMBER(G{r}),G{r}-N(H{r}),"")',usd,"")
        sOrd.write_formula(ri,9,f'=IF(I{r}="","",IF(I{r}<=15,I{r},ROUND(I{r}/2,0)))',usd,"")
        sOrd.write_blank(ri,10,None,inp); sOrd.write_blank(ri,11,None,inp_usd)
        sOrd.write_formula(ri,12,f'=IF(OR(I{r}="",K{r}="Cancelled"),"",I{r}-N(L{r}))',usd,"")
        sOrd.write_blank(ri,13,None,inp_date); sOrd.write_blank(ri,14,None,inp_date); sOrd.write_blank(ri,15,None,inp); sOrd.write_blank(ri,16,None,inp)
        sOrd.write_formula(ri,17,f'=IF(AND(ISNUMBER(I{r}),N(Q{r})>0,K{r}<>"Cancelled"),I{r}/(Q{r}/60),"")',F(border=1,border_color="#D1D5DB",num_format='"$"0.0'),"")
        sOrd.write_blank(ri,18,None,inp); sOrd.write_blank(ri,19,None,inp); sOrd.write_blank(ri,20,None,inp)
        sOrd.write_formula(ri,21,f'=IF(C{r}="","",IF(K{r}="Cancelled","-",IF(AND(K{r}="Delivered",N(M{r})>0),"⚠ Collect balance",IF(AND(N{r}<>"",K{r}<>"Paid in full",N{r}<TODAY()),"⚠ Overdue",IF(AND(K{r}="Paid in full",S{r}=""),"Offer upsell",IF(AND(K{r}="Paid in full",T{r}=""),"Ask referral","OK"))))))',cell,"")
    sOrd.data_validation(f"E{O0}:E{O1}",{"validate":"list","source":"="+LORD,"error_type":"stop"})
    sOrd.data_validation(f"K{O0}:K{O1}",{"validate":"list","source":ORD_STAT})
    sOrd.data_validation(f"S{O0}:T{O1}",{"validate":"list","source":["Yes","No"]})
    sOrd.conditional_format(f"V{O0}:V{O1}",{"type":"text","criteria":"begins with","value":"⚠","format":wb.add_format({"font_color":"#B91C1C","bold":True})})
    sOrd.conditional_format(f"K{O0}:K{O1}",{"type":"cell","criteria":"==","value":'"Paid in full"',"format":wb.add_format({"bg_color":"#BBF7D0"})})
    sOrd.conditional_format(f"K{O0}:K{O1}",{"type":"cell","criteria":"==","value":'"Cancelled"',"format":wb.add_format({"bg_color":"#E5E7EB"})})
    sOrd.conditional_format(f"R{O0}:R{O1}",{"type":"cell","criteria":"between","minimum":0.01,"maximum":9.99,"format":wb.add_format({"bg_color":"#FECACA"})})
    if demo:
        sOrd.write(4,1,"2026-12-03",inp_date); sOrd.write(4,2,"Sample Bakery",inp); sOrd.write(4,4,"Start Me Up",inp); sOrd.write(4,10,"Paid in full",inp); sOrd.write(4,11,15,inp_usd); sOrd.write(4,16,60,inp)
        sOrd.write(5,2,"Sample Salon",inp); sOrd.write(5,4,"Ready to Launch",inp); sOrd.write(5,10,"Delivered",inp); sOrd.write(5,11,15,inp_usd); sOrd.write(5,16,150,inp); sOrd.write(5,13,"2026-12-01",inp_date)

    # ---- Tasks
    sTask.write(0,0,"TASKS  |  المهام - ابدأ اليوم",title)
    sTask.write(1,0,"Start date (Day 0 = today):",F(bold=True)); sTask.write_datetime(1,3,__import__("datetime").datetime(2026,12,2),inp_date)
    sTask.write(2,0,"Change Status to Done as you finish. Due dates recalc from the start date. Dashboard shows % done and overdue.",sub)
    th = ["#","Phase","Task","Why / done when","Day","Due","Priority","Min","Status","Done date","Notes"]
    tw = [5,16,58,52,6,11,9,6,10,11,22]
    for c,(h,w) in enumerate(zip(th,tw)): sTask.write(3,c,h,hdr); sTask.set_column(c,c,w)
    T = [
     ("TODAY",0,"High",30,"Fix the flyer: the Instagram handle is garbled (@createdhere.:tudio). Regenerate it with the exact handle @createdherestudio and website createdherestudio.com","A wrong handle on an ad = lost clients. Done when the handle is clean and you re-export."),
     ("TODAY",0,"High",15,"Check your job contract for a side-work / conflict-of-interest clause. Keep business phone, email and Instagram separate from your employer","Protects your main income. Not legal advice - ask a professional if unsure."),
     ("TODAY",0,"High",20,"Confirm you have FULL control of the 'Created Here Studio' business portfolio (your Page-access screen showed no people with direct access)","If you cannot admin it you cannot run ads, delete, or transfer the Page."),
     ("TODAY",0,"High",30,"WhatsApp Business app on the business number: profile photo, description, hours, greeting, away message, 5 quick replies, catalog link","Cold messages from an empty profile get reported."),
     ("TODAY",0,"High",10,"Open Menu and Packages sheets, confirm every price and time estimate. Edit anything you disagree with","These feed Orders, Dashboard and the PDF."),
     ("TODAY",0,"High",10,"Scripts sheet: type your name in C3 and your WhatsApp in C4","Messages use your name automatically."),
     ("TODAY",0,"High",45,"Research 25 leads from Hunt Plan (Lebanon first) and fill Leads. Mark 1-3 problems with x","Starts the pipeline today."),
     ("TODAY",0,"High",20,"Send the first 10 messages (copy from 'Message to copy'). 10 only - warm-up","Starts the reply clock. Do not exceed 10 today."),
     ("TODAY",0,"Med",15,"Post the corrected flyer on your Instagram feed and add a highlight called 'Prices'","Your page is your first salesperson."),
     ("BUILD",1,"High",120,"Build templates once: 10 post templates, 3 highlight sets, price-list and catalog layouts in Canva","This is what makes a $5 job take ~15 minutes."),
     ("BUILD",1,"High",90,"Make 3 proof pages for friends/family (free or $5). Keep real before/after screenshots","Without proof, strangers will not buy - especially in the Gulf."),
     ("BUILD",1,"Med",20,"Create a Drive folder per client: Brief / Assets / Drafts / Final / Invoice-receipts","Saves hours when you reach 30+ clients."),
     ("BUILD",1,"Med",20,"Write your 5-line terms (scope, 1 revision, payment rule, delivery time, files after payment) and keep it as a WhatsApp quick reply","Stops scope creep on $5 jobs."),
     ("BUILD",1,"Med",15,"List the payment methods you will really use (cash USD, Whish, OMT, bank) and test one small transfer","Fees and limits change - test first."),
     ("BUILD",1,"Med",20,"Open a separate wallet/account for business income if possible","Makes the Finance sheet and any tax conversation simple."),
     ("LAUNCH",2,"High",25,"Send the catalogue PDF to 3 warm contacts (not cold) and ask for honest feedback","Fix confusing parts before cold outreach."),
     ("LAUNCH",2,"High",60,"Research 25 more leads. Send 15 messages (WhatsApp where a number is public, DM otherwise)","Ramp: 10, 15, 20."),
     ("LAUNCH",3,"High",90,"Daily routine (see Playbook): follow-ups, 25-30 new leads, 20 messages, replies under 10 min","Consistency beats intensity."),
     ("LAUNCH",4,"High",90,"Daily routine. Close the first paid orders. Log each in Orders with minutes spent","You need real $/hour numbers by day 7."),
     ("LAUNCH",5,"High",90,"Daily routine. After each delivery send script 14 (upsell) and script 12 (referral)","The $5 job is the hook; the package is the business."),
     ("LAUNCH",6,"Med",60,"Post 1 before/after on your own Instagram (with permission)","Social proof for the next 100 leads."),
     ("REVIEW",7,"High",45,"Weekly review: reply rate, close rate, $/hour by service (Dashboard + Orders). KEEP / KILL / SCALE each service","Cut services under $10/hour. Scale the ones over $15/hour."),
     ("REVIEW",7,"Med",30,"Decide next week's targets from real numbers, not from the Funnel guesses","Replace the yellow assumptions."),
     ("SCALE",9,"Med",45,"Pitch Monthly Care ($45) to every delivered client","Recurring income is what builds a stable business."),
     ("SCALE",10,"Med",45,"Start Gulf / Iraq outreach via Instagram DM (20% of volume), Arabic first","Keep the 80/20 split."),
     ("SCALE",11,"Low",60,"Contact 3 partners (photographer, printing shop, web developer) and offer 15-20% commission per client","Partners meet shop owners every day."),
     ("SCALE",12,"Low",30,"Check Khamsat / Mostaql / Fiverr rules and fees; list ONE gig only if the numbers work","Fiverr takes 20% - a $5 gig nets $4."),
     ("REVIEW",14,"High",60,"Day-14 review: orders, revenue, $/hour, messages sent, replies. Decide: keep the $5 hook or change it","Honest numbers decide the next 30 days."),
    ]
    TL = 5+len(T)
    for i,(ph,day,pri,mins,task,why) in enumerate(T):
        r = 4+i; x = r+1
        sTask.write(r,0,i+1,cell); sTask.write(r,1,ph,cell); sTask.write(r,2,task,cellw); sTask.write(r,3,why,cellw); sTask.write(r,4,day,inp)
        sTask.write_formula(r,5,f"=$D$2+E{x}",date,0); sTask.write(r,6,pri,cell); sTask.write(r,7,mins,cell); sTask.write(r,8,"Todo",inp); sTask.write_blank(r,9,None,inp_date); sTask.write_blank(r,10,None,inp); sTask.set_row(r,44)
    for r in range(4+len(T),4+len(T)+40):
        x=r+1
        sTask.write_blank(r,0,None,cell); sTask.write_blank(r,1,None,inp); sTask.write_blank(r,2,None,inp); sTask.write_blank(r,3,None,inp); sTask.write_blank(r,4,None,inp)
        sTask.write_formula(r,5,f'=IF(E{x}="","",$D$2+E{x})',date,""); sTask.write_blank(r,6,None,inp); sTask.write_blank(r,7,None,inp); sTask.write_blank(r,8,None,inp); sTask.write_blank(r,9,None,inp_date); sTask.write_blank(r,10,None,inp)
    TLAST = 4+len(T)+40
    sTask.data_validation(4,8,TLAST-1,8,{"validate":"list","source":["Todo","Doing","Done","Skipped"]})
    sTask.data_validation(4,6,TLAST-1,6,{"validate":"list","source":["High","Med","Low"]})
    sTask.conditional_format(4,0,TLAST-1,10,{"type":"formula","criteria":'=$I5="Done"',"format":wb.add_format({"bg_color":"#DCFCE7","font_color":"#6B7280"})})
    sTask.conditional_format(4,5,TLAST-1,5,{"type":"formula","criteria":'=AND(ISNUMBER($F5),$F5<TODAY(),$I5<>"Done",$I5<>"Skipped")',"format":wb.add_format({"bg_color":"#FCA5A5","bold":True})})
    sTask.freeze_panes(4,3); sTask.autofilter(3,0,TLAST-1,10)

    # ---- Finance
    sFin.write(0,0,"FINANCE  |  المصاري",title)
    sFin.write(1,0,"Log every dollar in and out. Net profit feeds the Dashboard. Not tax advice - ask an accountant about registration/tax rules for freelancers in your country.",sub)
    fh = ["Date","Type","Category","Amount $","Method","Order #","Note"]
    fw = [11,10,22,11,12,10,32]
    for c,(h,w) in enumerate(zip(fh,fw)): sFin.write(3,c,h,hdr); sFin.set_column(c,c,w)
    F0, F1 = 5, 304
    for r in range(F0-1,F1):
        sFin.write_blank(r,0,None,inp_date); sFin.write_blank(r,1,None,inp); sFin.write_blank(r,2,None,inp); sFin.write_blank(r,3,None,inp_usd); sFin.write_blank(r,4,None,inp); sFin.write_blank(r,5,None,inp); sFin.write_blank(r,6,None,inp)
    sFin.data_validation(f"B{F0}:B{F1}",{"validate":"list","source":["Income","Expense"]})
    sFin.data_validation(f"C{F0}:C{F1}",{"validate":"list","source":["Client payment","Referral commission","Tools (Canva/CapCut/etc.)","Internet / phone","Ads","Payment fees","Marketplace fees","Other"],"error_type":"information"})
    sFin.data_validation(f"E{F0}:E{F1}",{"validate":"list","source":["Cash","Whish","OMT","Bank transfer","Other"],"error_type":"information"})
    sFin.set_column(8,8,24); sFin.set_column(9,11,13)
    sFin.write(3,8,"Month starting",hdr); sFin.write(3,9,"Income $",hdr); sFin.write(3,10,"Expenses $",hdr); sFin.write(3,11,"Net $",hdr)
    sFin.write_datetime(4,8,__import__("datetime").datetime(2026,12,1),inp_date)
    for k in range(12):
        r = 4+k; x = r+1
        if k>0: sFin.write_formula(r,8,f"=EDATE(I{x-1},1)",date,0)
        sFin.write_formula(r,9,f'=SUMIFS($D${F0}:$D${F1},$B${F0}:$B${F1},"Income",$A${F0}:$A${F1},">="&I{x},$A${F0}:$A${F1},"<"&EDATE(I{x},1))',usd,0)
        sFin.write_formula(r,10,f'=SUMIFS($D${F0}:$D${F1},$B${F0}:$B${F1},"Expense",$A${F0}:$A${F1},">="&I{x},$A${F0}:$A${F1},"<"&EDATE(I{x},1))',usd,0)
        sFin.write_formula(r,11,f"=J{x}-K{x}",usd,0)
    sFin.write(16,8,"TOTAL",F(bold=True,border=1)); sFin.write_formula(16,9,"=SUM(J5:J16)",usd,0); sFin.write_formula(16,10,"=SUM(K5:K16)",usd,0); sFin.write_formula(16,11,"=SUM(L5:L16)",usd,0)
    sFin.freeze_panes(4,0)

    # ---- START HERE
    sStart.set_column(0,0,3); sStart.set_column(1,1,70); sStart.set_column(2,2,70)
    sStart.write(0,1,"START HERE  |  ابدأ من هون",title)
    sStart.write(1,1,"Instagram leads CRM + outreach machine  -  Lebanon 80% / Arab countries 20%",sub)
    steps = [("TODAY: open 'Tasks' - 28 tasks with due dates. Do all the 'TODAY' ones first (about 3 hours).","اليوم: افتح 'Tasks' - 28 مهمة بتواريخها. خلّص مهام 'TODAY' أول (حوالي 3 ساعات)."),
             ("1. 'Menu' + 'Packages': confirm prices (from $3, ad says 'starting $5'). 'Scripts': type your name in C3.","1. 'Menu' و 'Packages': وكّد الأسعار (من 3$، والإعلان 'ابتداءً من 5$'). 'Scripts': اكتب اسمك بالخانة C3."),
             ("2. 'Hunt Plan' -> find pages with weak bios / no highlights / random posts -> copy into 'Leads' (blue cells), mark 1-3 problems with x, choose Dialect.","2. 'Hunt Plan' ← دوّر على صفحات بايو ضعيف / ما في هايلايت / بوستات عشوائية ← انقلها لـ'Leads'، حط x على 1-3 مشاكل، واختار اللهجة."),
             ("3. Click 'Open WhatsApp', Ctrl+C the cell in 'Message to copy' (one line = no quotes), paste, send. No phone? Use Instagram DM (the text switches automatically).","3. اضغط 'Open WhatsApp'، Ctrl+C للخانة بعمود 'Message to copy'، الصق وابعت. ما في رقم؟ DM (النص بيتبدّل لحاله)."),
             ("4. When someone orders: log it in 'Orders' (pick the item from the dropdown - price fills itself). Orders up to $15 = 100% upfront, above = 50%.","4. لما حدا يطلب: سجّله بـ'Orders' (اختار الخدمة من اللائحة - السعر بيتعبّى لحاله). حتى 15$ = دفع كامل مقدّم، فوق = 50%."),
             ("5. Log minutes spent per order. 'Orders' shows your real $/hour. Under $10/hour = fix the template or raise the price.","5. سجّل الدقايق لكل طلب. 'Orders' بيعرض الـ$/ساعة الحقيقي. تحت 10$/ساعة = حسّن القالب أو ارفع السعر."),
             ("6. Every payment / expense goes in 'Finance'. 'Dashboard' shows leads, orders, collected cash, $/hour, tasks done and net profit.","6. كل مصروف وكل دفعة بـ'Finance'. 'Dashboard' بيعرض الليدز، الطلبات، المقبوض، $/ساعة، المهام والربح الصافي."),
             ("7. After each delivery: send script 14 (upsell to a package), then script 12 (referral).","7. بعد كل تسليم: ابعت نص 14 (باقة) وبعدين نص 12 (ترشيح).")]
    sStart.write_row(3,1,["English","لبناني"],hdr)
    for i,(a_,b_) in enumerate(steps):
        sStart.write(4+i,1,a_,cellw); sStart.write(4+i,2,b_,cellar); sStart.set_row(4+i,46)
    sStart.merge_range(13,1,13,2,"HONEST NOTES  |  ملاحظات صريحة",sec)
    notes = [("This file has NO real phone numbers. I did not invent any: fake numbers waste your time and can get your WhatsApp banned. The Hunt Plan gives 208 ready search tasks (target 1,600 leads).","هالملف ما فيه أي رقم حقيقي. ما اخترعت أرقام: الأرقام الوهمية بتضيّع وقتك وبتعرّض واتساب للحظر. الـHunt Plan فيه 208 مهمة بحث جاهزة (هدف 1,600 ليد)."),
             ("$5 is a hook, not a business: one deliverable, one revision, ~15-20 minutes, paid upfront, then upsell. Real money = packages + monthly plans.","5$ طُعم مش بزنس: شغلة وحدة، تعديل واحد، 15-20 دقيقة، دفع مقدّم، وبعدها عرض باقة. المصاري الحقيقية بالباقات والاشتراكات الشهرية."),
             ("Funnel numbers and the minute estimates in Menu are assumptions until you have your own data (~100 messages, ~10 orders).","أرقام الـFunnel وتقدير الدقايق بـMenu افتراضات لحد ما يصير عندك داتا حقيقية (~100 رسالة، ~10 طلبات).")]
    for i,(a_,b_) in enumerate(notes):
        sStart.write(14+i,1,a_,cellw); sStart.write(14+i,2,b_,cellar); sStart.set_row(14+i,48)
    sStart.activate()
    wb.close()

if __name__ == "__main__":
    build("/home/user/Claude/outreach/Leads_Database_Instagram_CRM.xlsx")
    build("/tmp/claude-0/-home-user-Claude/9e23ebc9-f802-5d6a-a1d3-ef62ce50146d/scratchpad/test_demo.xlsx", demo=True)
    print("built")
