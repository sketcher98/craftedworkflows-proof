#!/usr/bin/env python3
"""Render the 3 proof receipt assets as PNG (brand tokens from DESIGN.md).
Draws at Kx scale for anti-aliasing, then downscales to target size."""
import os
from PIL import Image, ImageDraw, ImageFont

OUT = "/data/data/com.termux/files/home/.hermes/kanban/workspaces/t_11d8e6d9/proof/assets"
FONTS = "/data/data/com.termux/files/usr/share/fonts/TTF"
REG = os.path.join(FONTS, "DejaVuSans.ttf")
BOLD = os.path.join(FONTS, "DejaVuSans-Bold.ttf")

BG = (10,10,10); ELEV=(17,24,39); LINE=(31,41,55)
T1=(250,250,249); T2=(212,212,216); T3=(161,161,170)
ACC=(249,115,22); GOOD=(34,197,94)

def F(path, size): return ImageFont.truetype(path, size)

def wrap(s, f, maxw):
    words = s.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if f.getlength(trial) <= maxw:
            cur = trial
        else:
            if cur: lines.append(cur)
            cur = wd
    if cur: lines.append(cur)
    return lines

def render(target_w, target_h, k, fn):
    im = Image.new("RGB", (target_w*k, target_h*k), BG)
    fn(ImageDraw.Draw(im), k)
    return im.resize((target_w, target_h), Image.LANCZOS)

def render_gumroad(d, k):
    W,H = 1600*k, 900*k
    cx0,cy0,cx1,cy1 = 240*k,150*k,1360*k,750*k
    d.rounded_rectangle([cx0,cy0,cx1,cy1], radius=48*k, fill=ELEV)
    d.text((cx0+64*k, cy0+56*k), "Crafted", font=F(BOLD,44*k), fill=T1)
    w = d.textlength("Crafted", font=F(BOLD,44*k))
    d.text((cx0+64*k+w, cy0+56*k), "Workflows", font=F(BOLD,44*k), fill=ACC)
    pill = "VERIFIED  ·  LIVE AUDIT 2026-11-20"
    pf = F(REG,22*k); pw = d.textlength(pill, font=pf)
    px0, px1 = cx1-64*k-pw-48*k, cx1-64*k
    d.rounded_rectangle([px0, cy0+44*k, px1, cy0+100*k], radius=30*k, outline=LINE, width=2*k)
    d.text(((px0+px1-pw)/2, cy0+60*k), pill, font=pf, fill=T3)
    d.line([cx0+64*k, cy0+148*k, cx1-64*k, cy0+148*k], fill=LINE, width=2*k)
    cols = [
        ("LIFETIME REVENUE", "$841.46", ACC, "All-time gross revenue on Gumroad"),
        ("ALL-TIME SALES", "2,005", T1, "Overwhelmingly free resource downloads"),
        ("AUDIENCE", "2,700+", T1, "Opted-in buyers and subscribers on the store list"),
    ]
    colw = (cx1-cx0-128*k)/3
    x = cx0+64*k
    for i,(lbl,num,nc,sub) in enumerate(cols):
        xx = x + i*colw
        d.text((xx, cy0+196*k), lbl, font=F(REG,24*k), fill=T3)
        d.text((xx, cy0+248*k), num, font=F(BOLD,96*k), fill=nc)
        sf = F(REG,26*k)
        lines = wrap(sub, sf, colw-8*k)[:2]
        yy = cy0+392*k
        for ln in lines:
            d.text((xx, yy), ln, font=sf, fill=T3)
            yy += 36*k
        if i < 2:
            d.line([xx+colw-32*k, cy0+196*k, xx+colw-32*k, cy0+500*k], fill=LINE, width=2*k)
    d.line([cx0+64*k, cy1-104*k, cx1-64*k, cy1-104*k], fill=LINE, width=2*k)
    d.text((cx0+64*k, cy1-76*k), "Source: Gumroad dashboard · officialnotionnaija.gumroad.com",
           font=F(REG,18*k), fill=T3)
    s = "craftedworkflows.com"; sf=F(REG,18*k)
    sw = d.textlength(s, font=sf)
    d.text((cx1-64*k-sw, cy1-76*k), s, font=sf, fill=T2)

def render_vivid(d, k):
    W,H = 1200*k, 675*k
    cx0,cy0,cx1,cy1 = 60*k,40*k,1140*k,635*k
    d.rounded_rectangle([cx0,cy0,cx1,cy1], radius=40*k, fill=ELEV)
    d.text((cx0+56*k, cy0+40*k), "Crafted", font=F(BOLD,38*k), fill=T1)
    w = d.textlength("Crafted", font=F(BOLD,38*k))
    d.text((cx0+56*k+w, cy0+40*k), "Workflows", font=F(BOLD,38*k), fill=ACC)
    pill="CASE STUDY  ·  VERIFIED"; pf=F(REG,20*k); pw=d.textlength(pill,font=pf)
    px0,px1 = cx1-56*k-pw-36*k, cx1-56*k
    d.rounded_rectangle([px0,cy0+32*k,px1,cy0+80*k], radius=24*k, outline=LINE, width=2*k)
    d.text(((px0+px1-pw)/2, cy0+46*k), pill, font=pf, fill=T3)
    d.line([cx0+56*k, cy0+112*k, cx1-56*k, cy0+112*k], fill=LINE, width=2*k)
    t0 = "Vivid Digital — "
    t1 = "2X client base in 6 months"
    t2 = "on a lead system that never forgets"
    tf = F(BOLD,32*k)
    d.text((cx0+56*k, cy0+136*k), t0, font=tf, fill=T1)
    w0 = d.textlength(t0, font=tf)
    d.text((cx0+56*k+w0, cy0+136*k), t1, font=tf, fill=ACC)
    d.text((cx0+56*k, cy0+182*k), t2, font=F(REG,28*k), fill=T2)
    rows = [
        ("Client base", "12 →  24 retainer clients", T1),
        ("Lead conversion", "42% →  89%", GOOD),
        ("High-intent leads lost", "~37% →  0", T1),
        ("Revenue leak", "~$220k/yr →  stopped", T1),
        ("Lead qualification speed", "80% faster", ACC),
    ]
    ry = cy0+252*k
    for m,v,vc in rows:
        d.text((cx0+56*k, ry), m, font=F(REG,27*k), fill=T3)
        vf = F(BOLD,27*k); vw = d.textlength(v, font=vf)
        d.text((cx1-56*k-vw, ry), v, font=vf, fill=vc)
        ry += 60*k
        d.line([cx0+56*k, ry-30*k, cx1-56*k, ry-30*k], fill=LINE, width=2*k)
    d.line([cx0+56*k, cy1-108*k, cx1-56*k, cy1-108*k], fill=LINE, width=2*k)
    d.text((cx0+56*k, cy1-86*k), "Source: craftedworkflows.com — \"Our Recent Work\" §7",
           font=F(REG,19*k), fill=T3)
    d.text((cx0+56*k, cy1-62*k), "Client-reported outcomes · no revenue guarantee",
           font=F(REG,19*k), fill=T3)

def render_email(d, k):
    W,H = 1080*k, 1080*k
    cx0,cy0,cx1,cy1 = 60*k,80*k,1020*k,1000*k
    d.rounded_rectangle([cx0,cy0,cx1,cy1], radius=48*k, fill=ELEV)
    d.text((cx0+64*k, cy0+56*k), "Crafted", font=F(BOLD,42*k), fill=T1)
    w = d.textlength("Crafted", font=F(BOLD,42*k))
    d.text((cx0+64*k+w, cy0+56*k), "Workflows", font=F(BOLD,42*k), fill=ACC)
    pill="EMAIL AUDIENCE  ·  VERIFIED"; pf=F(REG,20*k); pw=d.textlength(pill,font=pf)
    px0,px1 = cx1-64*k-pw-36*k, cx1-64*k
    d.rounded_rectangle([px0,cy0+44*k,px1,cy0+92*k], radius=24*k, outline=LINE, width=2*k)
    d.text(((px0+px1-pw)/2, cy0+58*k), pill, font=pf, fill=T3)
    d.line([cx0+64*k, cy0+128*k, cx1-64*k, cy0+128*k], fill=LINE, width=2*k)
    big = "27–51%"; bf = F(BOLD,128*k)
    bw = d.textlength(big, font=bf)
    d.text(((cx0+cx1-bw)/2, cy0+220*k), big, font=bf, fill=T1)
    lbl = "OPEN RATE ACROSS PAST BROADCAST BLASTS"; lf=F(REG,24*k)
    lw = d.textlength(lbl, font=lf)
    d.text(((cx0+cx1-lw)/2, cy0+396*k), lbl, font=lf, fill=T3)
    bx0, bx1 = cx0+48*k, cx1-48*k
    bw3 = (bx1-bx0-64*k)/3
    stats = [("2,719–2,998","Recipients per blast"),("2,700+","Opted-in subscribers"),("Feb 2026","Last full blast cycle")]
    for i,(n,l) in enumerate(stats):
        x0 = bx0 + i*(bw3+32*k); x1 = x0+bw3
        d.rounded_rectangle([x0, cy0+540*k, x1, cy0+720*k], radius=32*k, outline=LINE, width=2*k)
        nf=F(BOLD,28*k); nw=d.textlength(n,font=nf)
        d.text(((x0+x1-nw)/2, cy0+590*k), n, font=nf, fill=T1)
        lf2=F(REG,19*k); lw2=d.textlength(l,font=lf2)
        d.text(((x0+x1-lw2)/2, cy0+660*k), l, font=lf2, fill=T3)
    d.line([cx0+64*k, cy1-96*k, cx1-64*k, cy1-96*k], fill=LINE, width=2*k)
    d.text((cx0+64*k, cy1-68*k), "Source: Gumroad audience + email stats · verified 2026-11-20",
           font=F(REG,22*k), fill=T3)
    s="Opens ≠ revenue — proof assets close that gap"; sf=F(REG,22*k)
    sw=d.textlength(s,font=sf)
    d.text((cx1-64*k-sw, cy1-68*k), s, font=sf, fill=T3)

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    render(1600,900,2,render_gumroad).save(os.path.join(OUT,"gumroad-receipt.png"))
    render(1200,675,2,render_vivid).save(os.path.join(OUT,"vivid-digital-results.png"))
    render(1080,1080,2,render_email).save(os.path.join(OUT,"email-open-rates.png"))
    for f in sorted(os.listdir(OUT)):
        if f.endswith(".png"):
            p = os.path.join(OUT,f)
            print(f, Image.open(p).size, os.path.getsize(p), "bytes")
