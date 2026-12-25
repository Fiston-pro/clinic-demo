#!/usr/bin/env python3
"""Builds one static page per clinic from template.html. Run: python3 _src/build.py"""
import colorsys, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
D = "dental"; M = "med"
def c(slug, name, accent, dark, font, open_, hours, addr, services, scn, langs=(), kind=D, deep=None, dfont=None, dw=300, gen=None):
    return dict(slug=slug, name=name, accent=accent, dark=dark, font=font, open=open_, hours=hours, addr=addr,
                services=services, scn=scn, langs=list(langs), kind=kind, deep=deep, dfont=dfont or font, dw=dw, gen=gen or name)
imp = lambda lang, p: dict(type="implants", lang=lang, p=p)
con = lambda lang, p, svc: dict(type="consult", lang=lang, p=p, svc=svc)
CLINICS = [
 c("xo-dental","XO Dental Clinic","#82CA8E","#50575C","Lato","9:00",[["mon-fri","9:00–20:00"],["sat","9:00–15:00"]],"ul. Sarmacka 9, lok. 110, Warszawa",
   ["implant","hygiene","endo","kids","prosth","aesthetic","surgery"],imp("de","thomas"),langs=["de","ar"]),
 c("warsaw-dental-center","Warsaw Dental Center","#F0C869","#1F1D1A","Poppins","9:00",[["mon-fri","9:00–21:00"]],"Topiel 11, Warszawa",
   ["endo","hygiene","prosth","aesthetic","ortho","surgery","implant"],imp("en","sarah")),
 c("warsaw-dental-academy","Warsaw Dental Academy","#2E6D33","#1E3A21","Poppins","9:00",[["mon-fri","9:00–20:30"],["sat","9:00–14:00"]],"ul. Strąkowa 48, 01-367 Warszawa",
   ["ortho","aesthetic","endo","prosth","surgery","implant","kids"],imp("en","sarah")),
 c("dr-gajda","Klinika dr Gajda","#00B2B3","#014455","DM Sans","9:00",[["mon-fri","9:00–20:00"],["sat","9:00–13:00"]],"ul. Narutowicza 16a, Szczecin",
   ["kids","aesthetic","endo","surgery","implant","prosth","hygiene"],imp("de","thomas"),langs=["de"],deep="#0B6062",gen="Kliniki dr Gajda"),
 c("hahs","HAHS Dental Clinic","#1B6FA6","#0F3F54","Inter","8:00",[["mon-fri","8:00–20:00"],["sat","8:00–14:00"]],"ul. Czwartaków 3, 70-774 Szczecin",
   ["implant","ortho","prosth","endo","aesthetic"],imp("en","sarah"),langs=["de"],dfont="Marcellus",dw=400),
 c("ars-dentistica","Ars Dentistica","#8FC3C7","#1B444F","Poppins","9:00",None,"ul. Zamknięta 10/3, Kraków",
   ["aesthetic","endo","implant","prosth","ortho"],imp("en","sarah"),deep="#206F7F"),
 c("kcm-clinic","KCM Clinic","#AB1613","#2A2426","Open Sans",None,None,"ul. Bankowa 5-7, 58-500 Jelenia Góra",
   ["bariatric","plastic","spine"],con("en","sarah","bariatric"),langs=["de"],kind=M),
 c("indexmedica","Indexmedica","#0179B6","#111B49","Open Sans","9:00",[["mon-wed","9:00–20:00"],["thu-fri","9:00–16:00"]],"ul. Czapińskiego 2, 30-048 Kraków",
   ["implant","prosth","endo","surgery","aesthetic","hygiene","kids"],imp("no","ingrid"),langs=["no","de"],dfont="Montserrat"),
 c("froe","Dental Implant Aesthetic Clinic","#515390","#2C2D55","Open Sans","9:00",[["mon-fri","9:00–18:00"]],"ul. Panieńska 18, Szczecin",
   ["implant","ortho","prosth","aesthetic","surgery","hygiene"],imp("de","thomas"),langs=["de"],dfont="Jost"),
 c("dentus","Dentus Szczecin","#26AAE1","#1B5E7E","PT Sans","9:00",[["mon-fri","9:00–19:00"],["sat","10:00–14:00"]],"ul. Mickiewicza 116/1, Szczecin",
   ["implant","aesthetic","prosth","ortho","endo","hygiene"],imp("en","sarah"),langs=["de"],dfont="Montserrat"),
 c("noa-clinic","NOA Clinic","#D8B399","#00313B","Palanquin","10:00",[["mon-fri","10:00–18:00"]],"ul. Legnicka 56, 54-204 Wrocław",
   ["lipo","plastic","aestmed"],con("en","emma","lipo"),kind=M,deep="#00313B"),
 c("jurenko-clinic","Jurenko Clinic","#857366","#3A322D","Inter",None,None,"Plac Wolności 20/16, Słubice",
   ["wrinkle","aestmed"],con("de","julia","wrinkle"),langs=["de"],kind=M),
 c("ihre-zahnklinik-polen","Ihre Zahnklinik Polen","#A2208C","#4A1040","Open Sans","9:00",[["mon-fri","9:00–18:00"]],"ul. Piłsudskiego 1, Słubice",
   ["implant","prosth","aesthetic"],imp("de","thomas"),langs=["de"],dfont="Montserrat"),
 c("dentist-in-krakow","Dentist in Krakow","#83327E","#3D173B","Open Sans","9:00",[["mon-fri","9:00–17:00"]],"Plac Matejki 2, Kraków",
   ["aesthetic","implant","endo","surgery","prosth","hygiene"],imp("en","sarah")),
 c("dental-art","Dental Art Szczecin","#D93A3A","#33292A","Quicksand","9:00",[["mon-fri","9:00–19:00"],["sat","9:00–14:00"]],"ul. Śląska 9a, Szczecin",
   ["implant","aesthetic","prosth","endo"],imp("no","ingrid"),langs=["no"],dfont="Montserrat"),
 c("godenta","Dr Koberda Dental Clinic","#0384CE","#24437F","PT Sans","9:00",[["mon-thu","9:00–19:00"],["fri","9:00–15:00"]],"al. Redłowska 52/1, Gdynia",
   ["prosth","implant","endo","aesthetic"],imp("no","ingrid"),langs=["no"],dfont="Montserrat"),
 c("cadent","Cadent","#4183D7","#1E3D69","Lato","8:00",[["mon-fri","8:00–20:00"],["sat","9:00–14:00"]],"ul. Parkowa 6/1E, Gdynia",
   ["implant","aesthetic","surgery","endo","prosth","kids","hygiene"],imp("no","ingrid"),langs=["no"]),
 c("implantis","Implantis","#B59855","#0A3066","Lato","8:00",[["mon-fri","8:00–20:00"]],"al. Daszyńskiego 12/U5, Kraków",
   ["endo","ortho","prosth","aesthetic","surgery","implant"],imp("en","emily"),deep="#0A3066"),
 c("dentineo","Dentineo","#EF7337","#1B344A","Open Sans","9:00",[["mon-fri","9:00–20:00"],["sat","9:00–15:00"]],"ul. Angielska Grobla 35H/u4, Gdańsk",
   ["surgery","implant","endo","aesthetic","prosth"],imp("no","ingrid"),langs=["no"]),
 c("boutique-dental","Boutique Dental","#C7A162","#2B354B","Montserrat","10:00",None,"ul. Hoża 55 lok. 19, Warszawa",
   ["hygiene","aesthetic","ortho","endo","prosth","implant"],imp("en","sarah"),deep="#2B354B"),
 c("otco-clinic","OT.CO Clinic","#E8CBC9","#203B57","Montserrat","9:00",[["mon-fri","9:00–21:00"],["sat","9:00–16:00"]],"ul. Bartycka 24B/U1, Warszawa",
   ["breast","lipo","nose","aestmed","hair","plastic"],con("en","emma","breast"),kind=M,deep="#173B5B",dfont="Tenor Sans",dw=400),
 c("swisslaser","SwissLaser","#FF261C","#16103A","Kumbh Sans","8:00",[["mon-fri","8:00–18:00"]],"ul. Kolejowa 1, 01-217 Warszawa",
   ["lasereye","cataract"],con("de","thomas","lasereye"),langs=["de"],kind=M,deep="#23266A"),
 c("dr-szczyt","Klinika Dr Szczyt","#7D242A","#340C10","Roboto","8:00",[["mon-fri","8:00–20:00"]],"ul. Królewicza Jakuba 37, 02-956 Warszawa",
   ["plastic","hair"],con("en","emma","plastic"),kind=M,dfont="Newsreader",gen="Kliniki Dr Szczyt"),
 c("villa-nova","Villa Nova Dental Clinic","#8A6A4A","#1C1612","Montserrat","9:00",[["mon-fri","9:00–21:00"],["sat","9:00–15:00"]],"ul. Przyczółkowa 219, Warszawa",
   ["endo","hygiene","kids","surgery","implant","ortho","aesthetic","prosth"],imp("en","sarah")),
 c("union-dental","Union Dental","#41BEE0","#223D7B","Raleway","10:00",None,"ul. Górskiego 6 lok. 04A, Warszawa",
   ["hygiene","endo","kids","ortho","prosth","aesthetic","implant"],imp("de","thomas"),langs=["de"],deep="#091B7E"),
 c("td-studio","Tłuczewicz Dental Studio","#1032CF","#0B1A5C","DM Sans","9:00",[["mon-fri","9:00–20:00"]],"ul. Giełdowa 4d/u2, Warszawa",
   ["endo","aesthetic","ortho","implant","prosth","surgery"],imp("en","sarah"),dfont="DM Serif Display",dw=400),
]
CW = {"Marcellus":".86em","DM Serif Display":".64em","Tenor Sans":".66em","Newsreader":".58em"}
FONTW = {"PT Sans":"400;700","Marcellus":"400","DM Serif Display":"400","Tenor Sans":"400"}
def rgb(h): h=h.lstrip("#"); return tuple(int(h[i:i+2],16) for i in (0,2,4))
def hexc(t): return "#%02X%02X%02X" % tuple(max(0,min(255,round(v))) for v in t)
def lum(h):
    def ch(v): v/=255; return v/12.92 if v<=0.03928 else ((v+0.055)/1.055)**2.4
    r,g,b=rgb(h); return 0.2126*ch(r)+0.7152*ch(g)+0.0722*ch(b)
def contrast(a,b="#FFFFFF"): la,lb=lum(a),lum(b); return (max(la,lb)+0.05)/(min(la,lb)+0.05)
def set_l(h, f):
    r,g,b=[v/255 for v in rgb(h)]; hh,l,s=colorsys.rgb_to_hls(r,g,b); l=max(0,min(1,f(l)))
    return hexc([v*255 for v in colorsys.hls_to_rgb(hh,l,s)])
def darken_to(h, target):
    out=h; n=0
    while contrast(out)<target and n<60: out=set_l(out, lambda l:l-0.02); n+=1
    return out
def mix(a,b,t): A,B=rgb(a),rgb(b); return hexc([A[i]+(B[i]-A[i])*t for i in range(3)])
def wash(h):
    r,g,b=[v/255 for v in rgb(h)]; hh,l,s=colorsys.rgb_to_hls(r,g,b)
    return hexc([v*255 for v in colorsys.hls_to_rgb(hh,0.945,min(s,0.5))])
def theme(cl):
    acc=cl["accent"]; deep=darken_to(cl["deep"] or acc, 5.0); mid=darken_to(acc,3.2); word=darken_to(acc,2.1)
    nA=darken_to(cl["dark"],8.0); nB=darken_to(set_l(nA, lambda l:l+0.17),3.9)
    v={"--accent":acc,"--deep":deep,"--mid":mid,"--word":word,"--wash":wash(deep if contrast(acc)<1.5 else acc),"--ink":"#3F474B",
       "--nightA":nA,"--nightB":nB,"--dayA":mix("#FFFFFF",acc,0.05),"--dayB":mix("#FFFFFF",acc,0.2),
       "--glow":",".join(map(str,rgb(acc))),"--deeprgb":",".join(map(str,rgb(deep))),
       "--cw":CW.get(cl["dfont"],".6em"),"--font":'"%s"'%cl["font"],"--dfont":'"%s"'%cl["dfont"],"--dw":str(cl["dw"])}
    return "".join("%s:%s;"%kv for kv in v.items())
def fonts(cl):
    fams=[cl["font"]]+([cl["dfont"]] if cl["dfont"]!=cl["font"] else [])
    q="&".join("family=%s:wght@%s"%(f.replace(" ","+"),FONTW.get(f,"300;400;700")) for f in fams)
    return "https://fonts.googleapis.com/css2?%s&display=swap"%q
def main():
    tpl=open(os.path.join(HERE,"template.html"),encoding="utf-8").read()
    for cl in CLINICS:
        cfg={k:cl[k] for k in ("slug","name","gen","open","hours","addr","services","scn","langs","kind")}
        html=(tpl.replace("__TITLE__","Demo asystenta po godzinach dla "+cl["gen"]).replace("__FONTS__",fonts(cl))
                 .replace("__THEME__",theme(cl)).replace("__CONFIG__",json.dumps(cfg,ensure_ascii=False)))
        assert "__" not in html.split("<script>")[0], cl["slug"]
        d=os.path.join(ROOT,cl["slug"]); os.makedirs(d,exist_ok=True)
        open(os.path.join(d,"index.html"),"w",encoding="utf-8").write(html)
    print("built",len(CLINICS),"pages")
if __name__=="__main__": main()
