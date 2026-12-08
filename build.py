# -*- coding: utf-8 -*-
"""Builds the static project site (Arabic-first, RTL, EN toggle) from the data below."""
import os, json, urllib.parse, datetime

OUT = os.path.dirname(os.path.abspath(__file__))
PHONE = "201063705088"
WA_BASE = "https://wa.me/" + PHONE + "?text="
HERO = "https://new-projects-media.propertyfinder.com/project/035a9106-05ef-4aec-bede-3fd55f0c11b1/gallery/image/6NWyCEJs0f_auAKHLY1qmbVOoqdlj2Ez8J084kkzyac=/big.webp"
UPDATED_AR = "8 ديسمبر 2026"
UPDATED_EN = "8 December 2026"

def wa(msg):
    return WA_BASE + urllib.parse.quote(msg)

P = [
 dict(slug="parkviews", ar="بارك فيوز – بادية", en="Park Views Badya",
  dev_ar="بالم هيلز", dev_en="Palm Hills", dev_key="palm-hills",
  area_ar="6 أكتوبر", area_en="6th of October", area_key="october",
  loc_ar="مدينة بادية – الحي الأول", loc_en="Badya, District One",
  price=3800000, dp="0%", years=12, years_ar="12 سنة", years_en="12 years",
  delivery_ar="يوليو 2031", delivery_en="July 2031", dyear=2031,
  types_ar="شقق", types_en="Apartments",
  sizes_ar="80 – 200 م² · غرفة إلى 3 غرف", sizes_en="80 – 200 sqm · 1–3 bedrooms",
  desc_ar="آخر مرحلة سكنية داخل الحي الأول في مدينة بادية من بالم هيلز، والمدينة نفسها ممتدة على مساحة تقارب 3,000 فدان. الوحدات شقق بمساحات من 80 إلى 200 متر، وأهم ما يميزها خطة سداد بدون مقدم وتقسيط على 12 سنة.",
  desc_en="The final residential release inside District One of Badya, Palm Hills' roughly 3,000-acre city in 6th of October. Units are apartments from 80 to 200 sqm, and the headline term is a 0% down payment over 12 years.",
  src="https://www.propertyfinder.eg/en/new-projects/palm-hills/park-views-badya"),

 dict(slug="owestoct", ar="أو ويست", en="O West",
  dev_ar="أوراسكوم للتنمية", dev_en="Orascom Development", dev_key="orascom",
  area_ar="6 أكتوبر", area_en="6th of October", area_key="october",
  loc_ar="6 أكتوبر – طريق القاهرة الإسكندرية الصحراوي", loc_en="6th of October, desert road",
  price=4845440, dp="5%", years=None, years_ar="غير معلنة على الصفحة", years_en="Not published",
  delivery_ar="تسليمات على مراحل بدأت 2025", delivery_en="Phased, from 2025", dyear=2025,
  types_ar="شقق · تاون هاوس · فيلات", types_en="Apartments · Townhouses · Villas",
  sizes_ar="مساحات متنوعة حسب المرحلة", sizes_en="Varies by phase",
  desc_ar="مدينة متكاملة من أوراسكوم للتنمية في قلب 6 أكتوبر، فيها مناطق سكنية وتجارية وخدمات ومساحات خضراء داخل نفس الماستر بلان. الأسعار تبدأ من 4.8 مليون جنيه بمقدم 5%، والتسليم على مراحل بدأت من 2025.",
  desc_en="A full town by Orascom Development in the heart of 6th of October, with residential clusters, retail and services inside one master plan. Prices start at EGP 4.85M with a 5% down payment, and handover runs in phases from 2025.",
  src="https://www.propertyfinder.eg/en/new-projects/orascom-development/o-west-october"),

 dict(slug="icity", ar="ماونتن فيو آي سيتي أكتوبر", en="Mountain View iCity October",
  dev_ar="ماونتن فيو", dev_en="Mountain View", dev_key="mountain-view",
  area_ar="6 أكتوبر", area_en="6th of October", area_key="october",
  loc_ar="6 أكتوبر – كمبوندات أكتوبر", loc_en="6th of October compounds",
  price=7501447, dp="10%", years=9, years_ar="9 سنوات", years_en="9 years",
  delivery_ar="ديسمبر 2028", delivery_en="December 2028", dyear=2028,
  types_ar="شقق · تاون هاوس · فيلات", types_en="Apartments · Townhouses · Villas",
  sizes_ar="شقق 100 – 220 م² · تاون هاوس وفيلات حتى 350 م²", sizes_en="Apartments 100–220 sqm · townhouses and villas up to 350 sqm",
  desc_ar="مشروع ماونتن فيو في 6 أكتوبر، شقق وتاون هاوس وفيلات بمساحات من 100 إلى 350 متر، مع كلوب هاوس ومساحات خضراء ومدارس وخدمات داخل الكمبوند. المقدم 10% والتقسيط على 9 سنوات، والتسليم المعلن ديسمبر 2028.",
  desc_en="Mountain View's project in 6th of October with apartments, townhouses and villas from 100 to 350 sqm, plus a clubhouse, parks and services inside the compound. A 10% down payment over 9 years, with handover published as December 2028.",
  src="https://www.propertyfinder.eg/en/new-projects/mountain-view/mountain-view-icity"),

 dict(slug="suncapital", ar="صن كابيتال", en="Sun Capital",
  dev_ar="أرابيا القابضة", dev_en="Arabia Holding", dev_key="arabia",
  area_ar="6 أكتوبر", area_en="6th of October", area_key="october",
  loc_ar="6 أكتوبر – طريق الفيوم الصحراوي", loc_en="6th of October, Fayoum desert road",
  price=3867050, dp="10%", years=None, years_ar="غير معلنة على الصفحة", years_en="Not published",
  delivery_ar="ديسمبر 2026", delivery_en="December 2026", dyear=2026,
  types_ar="فيلات · تاون هاوس · دوبلكس · شقق", types_en="Villas · Townhouses · Duplexes · Apartments",
  sizes_ar="وحدات 2 و3 غرف بأشكال مختلفة", sizes_en="2 and 3-bedroom units in several formats",
  desc_ar="كمبوند من أرابيا القابضة على طريق الفيوم الصحراوي في 6 أكتوبر، بوحدات فيلات وتاون هاوس ودوبلكس وشقق. الأسعار تبدأ من 3.87 مليون جنيه بمقدم 10%، والتسليم المعلن ديسمبر 2026.",
  desc_en="Arabia Holding's compound on the Fayoum desert road in 6th of October, with villas, townhouses, duplexes and apartments. Prices start at EGP 3.87M with a 10% down payment and handover published as December 2026.",
  src="https://www.propertyfinder.eg/en/new-projects/arabia-developments/sun-capital"),

 dict(slug="zedwest", ar="زد ويست", en="Zed West",
  dev_ar="أورا للتطوير", dev_en="Ora Developers", dev_key="ora",
  area_ar="الشيخ زايد", area_en="Sheikh Zayed", area_key="zayed",
  loc_ar="الشيخ زايد – ملاصق لحديقة زد بارك", loc_en="Sheikh Zayed, next to Zed Park",
  price=10043000, dp="5%", years=10, years_ar="10 سنوات", years_en="10 years",
  delivery_ar="ديسمبر 2029", delivery_en="December 2029", dyear=2029,
  types_ar="شقق · بنتهاوس · دوبلكس", types_en="Apartments · Penthouses · Duplexes",
  sizes_ar="شقق 144 – 200 م² · بنتهاوس 250 م²", sizes_en="Apartments 144–200 sqm · penthouse 250 sqm",
  desc_ar="مشروع أورا في الشيخ زايد على مساحة 165 فدان ملاصق لحديقة زد بارك، بوحدات شقق وبنتهاوس ودوبلكس، ومناطق تجارية ومسارات للمشي داخل المشروع. المقدم 5% والتقسيط على 10 سنوات، والتسليم المعلن ديسمبر 2029.",
  desc_en="Ora's 165-acre project in Sheikh Zayed, directly on Zed Park, with apartments, penthouses and duplexes plus retail and walkways inside. A 5% down payment over 10 years, with handover published as December 2029.",
  src="https://www.propertyfinder.eg/en/new-projects/ora-developers/zed-west"),

 dict(slug="bellevie", ar="بيل في", en="Belle Vie",
  dev_ar="إعمار مصر", dev_en="Emaar Misr", dev_key="emaar",
  area_ar="نيو زايد", area_en="New Zayed", area_key="newzayed",
  loc_ar="نيو زايد – غرب القاهرة", loc_en="New Zayed, west Cairo",
  price=8300000, dp="5%", years=8, years_ar="8 سنوات", years_en="8 years",
  delivery_ar="فبراير 2025 (تسليمات قائمة)", delivery_en="February 2025 (handover started)", dyear=2025,
  types_ar="شقق · فيلات", types_en="Apartments · Villas",
  sizes_ar="مساحات متنوعة للشقق والفيلات", sizes_en="Range of apartment and villa sizes",
  desc_ar="كمبوند إعمار مصر في نيو زايد على مساحة 500 فدان، بشقق وفيلات ومساحات خضراء وبحيرات. المقدم 5% والتقسيط على 8 سنوات، وتاريخ التسليم المعلن على الصفحة فبراير 2025 أي أن المشروع في مرحلة تسليمات.",
  desc_en="Emaar Misr's 500-acre community in New Zayed with apartments, villas, green space and water features. A 5% down payment over 8 years; the handover date published on the listing is February 2025, so the project is in its handover stage.",
  src="https://www.propertyfinder.eg/en/new-projects/emaar/belle-vie"),

 dict(slug="vye", ar="فيي – سوديك", en="VYE by SODIC",
  dev_ar="سوديك", dev_en="SODIC", dev_key="sodic",
  area_ar="نيو زايد", area_en="New Zayed", area_key="newzayed",
  loc_ar="نيو زايد – مدينة الشيخ زايد", loc_en="New Zayed, Sheikh Zayed City",
  price=7771500, dp="5% أو 10%", years=8, years_ar="8 أو 10 سنوات", years_en="8 or 10 years",
  delivery_ar="مارس 2027", delivery_en="March 2027", dyear=2027,
  types_ar="شقق · بنتهاوس · تاون هاوس", types_en="Apartments · Penthouses · Townhouses",
  sizes_ar="شقق 102 – 158 م² (2 و3 غرف)", sizes_en="Apartments 102–158 sqm (2–3 bedrooms)",
  desc_ar="مشروع سوديك في نيو زايد بشقق من 102 إلى 158 متر وبنتهاوس وتاون هاوس. فيه خطتان للسداد: مقدم 5% وتقسيط 8 سنوات، أو مقدم 10% وتقسيط 10 سنوات، والتسليم المعلن مارس 2027.",
  desc_en="SODIC's project in New Zayed with apartments of 102–158 sqm, penthouses and townhouses. Two payment plans: 5% down over 8 years, or 10% down over 10 years. Handover published as March 2027.",
  src="https://www.propertyfinder.eg/en/new-projects/sodic/vye"),

 dict(slug="hydepark", ar="هايد بارك القاهرة الجديدة", en="Hyde Park New Cairo",
  dev_ar="هايد بارك للتطوير", dev_en="Hyde Park Developments", dev_key="hyde-park",
  area_ar="القاهرة الجديدة", area_en="New Cairo", area_key="newcairo",
  loc_ar="التجمع الخامس – القاهرة الجديدة", loc_en="Fifth Settlement, New Cairo",
  price=5548000, dp="10%", years=10, years_ar="10 سنوات", years_en="10 years",
  delivery_ar="ديسمبر 2029", delivery_en="December 2029", dyear=2029,
  types_ar="شقق", types_en="Apartments",
  sizes_ar="شقق 82 – 191 م² (غرفة إلى 3 غرف)", sizes_en="Apartments 82–191 sqm (1–3 bedrooms)",
  desc_ar="مجتمع هايد بارك على مساحة 1,200 فدان في التجمع الخامس، بشقق من 82 إلى 191 متر ومراكز تجارية ومساحات خضراء داخل المشروع. المقدم 10% والتقسيط على 10 سنوات، والتسليم المعلن ديسمبر 2029.",
  desc_en="Hyde Park's 1,200-acre community in the Fifth Settlement with apartments from 82 to 191 sqm, retail zones and parks. A 10% down payment over 10 years, with handover published as December 2029.",
  src="https://www.propertyfinder.eg/en/new-projects/hyde-park-developments/hyde-park-new-cairo"),

 dict(slug="mivida", ar="ميفيدا", en="Mivida",
  dev_ar="إعمار مصر", dev_en="Emaar Misr", dev_key="emaar",
  area_ar="القاهرة الجديدة", area_en="New Cairo", area_key="newcairo",
  loc_ar="التجمع الخامس – القاهرة الجديدة", loc_en="Fifth Settlement, New Cairo",
  price=13000000, dp="5%", years=None, years_ar="غير معلنة على الصفحة", years_en="Not published",
  delivery_ar="ديسمبر 2025 (تسليمات قائمة)", delivery_en="December 2025 (handover started)", dyear=2025,
  types_ar="شقق · فيلات", types_en="Apartments · Villas",
  sizes_ar="شقق 94 – 289 م² · فيلات حتى 739 م²", sizes_en="Apartments 94–289 sqm · villas up to 739 sqm",
  desc_ar="مجتمع إعمار مصر في التجمع الخامس على أكثر من 860 فدان، بشقق من غرفة إلى 3 غرف وفيلات كبيرة. المقدم المعلن 5%، ومدة التقسيط غير منشورة على الصفحة، والتسليم المعلن ديسمبر 2025 أي تسليمات قائمة.",
  desc_en="Emaar Misr's community of more than 860 acres in the Fifth Settlement, with apartments from one to three bedrooms and large villas. The published down payment is 5%, the instalment period is not published, and handover is listed as December 2025, so units are being handed over.",
  src="https://www.propertyfinder.eg/en/new-projects/emaar/mivida"),

 dict(slug="villette", ar="فيليت", en="Villette",
  dev_ar="سوديك", dev_en="SODIC", dev_key="sodic",
  area_ar="القاهرة الجديدة", area_en="New Cairo", area_key="newcairo",
  loc_ar="التجمع الخامس – شارع 90", loc_en="Fifth Settlement, 90th Street",
  price=11115710, dp="10%", years=6, years_ar="6 سنوات", years_en="6 years",
  delivery_ar="ديسمبر 2027", delivery_en="December 2027", dyear=2027,
  types_ar="شقق", types_en="Apartments",
  sizes_ar="شقق بمساحات متعددة", sizes_en="Apartments in several sizes",
  desc_ar="مشروع سوديك على 300 فدان في التجمع الخامس على شارع 90 مباشرة، بحدائق ومسطحات مائية ومناطق ترفيهية. الأسعار تبدأ من 11.1 مليون جنيه بمقدم 10% وتقسيط على 6 سنوات، والتسليم المعلن ديسمبر 2027.",
  desc_en="SODIC's 300-acre project directly on 90th Street in the Fifth Settlement, with gardens, water features and recreation areas. Prices start at EGP 11.1M with a 10% down payment over 6 years; handover published as December 2027.",
  src="https://www.propertyfinder.eg/en/new-projects/sodic/villet-compound"),

 dict(slug="zedeast", ar="زد إيست", en="Zed East",
  dev_ar="أورا للتطوير", dev_en="Ora Developers", dev_key="ora",
  area_ar="القاهرة الجديدة", area_en="New Cairo", area_key="newcairo",
  loc_ar="المدخل الشرقي للقاهرة الجديدة", loc_en="Eastern gateway of New Cairo",
  price=9045000, dp="5%", years=10, years_ar="10 سنوات", years_en="10 years",
  delivery_ar="أغسطس 2029", delivery_en="August 2029", dyear=2029,
  types_ar="تاون هاوس · فيلات", types_en="Townhouses · Villas",
  sizes_ar="تاون هاوس 195 – 226 م² · فيلات 254 – 354 م²", sizes_en="Townhouses 195–226 sqm · villas 254–354 sqm",
  desc_ar="مشروع أورا عند المدخل الشرقي للقاهرة الجديدة، بتاون هاوس وفيلات بمساحات من 195 إلى 354 متر ومساحات خضراء واسعة داخل المشروع. المقدم 5% والتقسيط على 10 سنوات، والتسليم المعلن أغسطس 2029.",
  desc_en="Ora's project at the eastern gateway of New Cairo with townhouses and villas from 195 to 354 sqm and large green areas. A 5% down payment over 10 years, with handover published as August 2029.",
  src="https://www.propertyfinder.eg/en/new-projects/ora-developers/zed-east"),

 dict(slug="noi", ar="نوي ريزيدنس", en="NOI Residence",
  dev_ar="أوربان لينز", dev_en="Urbnlanes Development", dev_key="urbnlanes",
  area_ar="القاهرة الجديدة", area_en="New Cairo", area_key="newcairo",
  loc_ar="التجمع الخامس – الحي الذهبي", loc_en="Fifth Settlement, Golden Square",
  price=7700000, dp="5% أو 10%", years=None, years_ar="غير معلنة على الصفحة", years_en="Not published",
  delivery_ar="ديسمبر 2029", delivery_en="December 2029", dyear=2029,
  types_ar="فيلات", types_en="Villas",
  sizes_ar="فيلات 190 م² (3 غرف)", sizes_en="Villas 190 sqm (3 bedrooms)",
  desc_ar="مشروع أوربان لينز في الحي الذهبي بالتجمع الخامس، فيلات بمساحة 190 متر لثلاث غرف نوم، بحدائق خاصة وتشطيبات حديثة. فيه خطتان للسداد بمقدم 5% أو 10%، ومدة التقسيط غير منشورة، والتسليم المعلن ديسمبر 2029.",
  desc_en="Urbnlanes' project in the Golden Square of the Fifth Settlement: 190 sqm three-bedroom villas with private gardens. Two payment plans at 5% or 10% down, the instalment period is not published, and handover is listed as December 2029.",
  src="https://www.propertyfinder.eg/en/new-projects/urbnlanes-development/noi"),
]

AREAS = [("all", "كل المناطق", "All areas"),
         ("october", "6 أكتوبر", "6th of October"),
         ("zayed", "الشيخ زايد", "Sheikh Zayed"),
         ("newzayed", "نيو زايد", "New Zayed"),
         ("newcairo", "القاهرة الجديدة", "New Cairo")]

DEVS = sorted({(p["dev_key"], p["dev_ar"], p["dev_en"]) for p in P})

def money(n): return f"{n:,}"

def fmt_dp(p):
    return p["dp"]

def chips(p):
    st_ar = "تسليم قائم" if p["dyear"] <= 2026 else "قيد الإنشاء"
    st_en = "Handover started" if p["dyear"] <= 2026 else "Under construction"
    return st_ar, st_en

DATA_DIR = OUT
import glob as _glob
_files = [f for f in sorted(_glob.glob(os.path.join(DATA_DIR, "*.json"))) if os.path.basename(f) != "projects.json"]
if _files:
    _loaded = [json.load(open(_f, encoding="utf-8")) for _f in _files]
    P = [d for d in _loaded if isinstance(d, dict) and "slug" in d]


def _img(p, key, root=""):
    v = p.get(key)
    return (root + v) if v else None


def head(title_ar, title_en, desc_ar, desc_en, root=""):
    return f"""<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title_ar}</title>
<meta name="description" content="{desc_ar}">
<meta property="og:title" content="{title_ar}">
<meta property="og:description" content="{desc_ar}">
<meta property="og:type" content="website">
<link rel="icon" href="favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Tajawal:wght@400;500;700;800&family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<script>try{{var l=localStorage.getItem('lang');if(l==='en'){{document.documentElement.lang='en';document.documentElement.dir='ltr';}}}}catch(e){{}}</script>
</head>
<body>
<a class="skip" href="#main"><span class="ar">تخطي إلى المحتوى</span><span class="en">Skip to content</span></a>
<header class="hdr" id="hdr">
  <div class="wrap hdr-in">
    <a class="brand" href="index.html" aria-label="Mohamed Essam Real Estate">
      <span class="brand-mark" aria-hidden="true">م</span>
      <span class="brand-txt">
        <strong><span class="ar">محمد عصام</span><span class="en">Mohamed Essam</span></strong>
        <small><span class="ar">تسويق واستشارات عقارية</span><span class="en">Real estate advisory</span></small>
      </span>
    </a>
    <nav class="nav" aria-label="Main">
      <a href="index.html#projects"><span class="ar">المشاريع</span><span class="en">Projects</span></a>
      <a href="index.html#how"><span class="ar">طريقة العمل</span><span class="en">How it works</span></a>
      <a href="index.html#contact"><span class="ar">تواصل</span><span class="en">Contact</span></a>
    </nav>
    <div class="hdr-act">
      <button class="lang" id="langBtn" type="button" aria-label="Switch language">EN</button>
      <a class="btn btn-gold btn-sm" href="{wa('السلام عليكم، عايز أستشير في مشروع عقاري')}" target="_blank" rel="noopener">
        <span class="ar">واتساب</span><span class="en">WhatsApp</span>
      </a>
    </div>
  </div>
</header>
<main id="main">
"""

def foot(root=""):
    return f"""
</main>
<footer class="ftr" id="contact">
  <div class="wrap ftr-in">
    <div class="ftr-col">
      <div class="brand brand-ftr">
        <span class="brand-mark" aria-hidden="true">م</span>
        <span class="brand-txt">
          <strong><span class="ar">محمد عصام</span><span class="en">Mohamed Essam</span></strong>
          <small><span class="ar">تسويق واستشارات عقارية</span><span class="en">Real estate advisory</span></small>
        </span>
      </div>
      <p class="ftr-note">
        <span class="ar">وسيط عقاري مستقل. أعمل على مشاريع مطورين في 6 أكتوبر والشيخ زايد والقاهرة الجديدة.</span>
        <span class="en">Independent broker working on developer projects in 6th of October, Sheikh Zayed and New Cairo.</span>
      </p>
    </div>
    <div class="ftr-col">
      <h3><span class="ar">تواصل</span><span class="en">Contact</span></h3>
      <p><a href="tel:+{PHONE}">+20 106 370 5088</a></p>
      <p><a href="{wa('السلام عليكم، عايز أعرف تفاصيل المشاريع المتاحة')}" target="_blank" rel="noopener">WhatsApp</a></p>
    </div>
    <div class="ftr-col">
      <h3><span class="ar">عن الأسعار</span><span class="en">About the prices</span></h3>
      <p class="small">
        <span class="ar">كل الأسعار وخطط السداد وتواريخ التسليم منقولة من صفحات المشاريع على بروبرتي فايندر بتاريخ {UPDATED_AR}، وهي استرشادية وقابلة للتغيير من المطور. الرقم النهائي يُأكد وقت الحجز.</span>
        <span class="en">All prices, payment plans and delivery dates are taken from the project pages on Property Finder Egypt on {UPDATED_EN}. They are indicative and can change with the developer; the final figure is confirmed at booking.</span>
      </p>
    </div>
  </div>
  <div class="wrap ftr-btm">
    <span><span class="ar">© {datetime.date.today().year} محمد عصام</span><span class="en">© {datetime.date.today().year} Mohamed Essam</span></span>
    <span><span class="ar">آخر تحديث للبيانات: {UPDATED_AR}</span><span class="en">Data last updated: {UPDATED_EN}</span></span>
  </div>
</footer>
<script src="app.js"></script>
</body>
</html>
"""

def card(p, root=""):
    st_ar, st_en = chips(p)
    return f"""      <article class="card reveal" data-area="{p['area_key']}" data-dev="{p['dev_key']}" data-price="{p['price']}" data-year="{p['dyear']}" data-name="{p['ar']} {p['en']}">
        <a class="card-media" href="project-{p['slug']}.html">
          <img src="{p['img1']}" alt="{p['ar']} – {p['dev_ar']}" loading="lazy" width="800" height="500">
          <span class="tag tag-status {'ready' if p['dyear']<=2026 else ''}"><span class="ar">{st_ar}</span><span class="en">{st_en}</span></span>
        </a>
        <div class="card-body">
          <div class="card-top">
            <span class="tag"><span class="ar">{p['dev_ar']}</span><span class="en">{p['dev_en']}</span></span>
            <span class="area-pill"><span class="ar">{p['area_ar']}</span><span class="en">{p['area_en']}</span></span>
          </div>
          <h3><a href="project-{p['slug']}.html"><span class="ar">{p['ar']}</span><span class="en">{p['en']}</span></a></h3>
          <p class="card-price"><span class="ar">من {money(p['price'])} ج.م</span><span class="en">From EGP {money(p['price'])}</span></p>
          <dl class="card-facts">
            <div><dt><span class="ar">المقدم</span><span class="en">Down payment</span></dt><dd>{p['dp']}</dd></div>
            <div><dt><span class="ar">التقسيط</span><span class="en">Instalments</span></dt><dd><span class="ar">{p['years_ar']}</span><span class="en">{p['years_en']}</span></dd></div>
            <div><dt><span class="ar">التسليم</span><span class="en">Delivery</span></dt><dd><span class="ar">{p['delivery_ar']}</span><span class="en">{p['delivery_en']}</span></dd></div>
          </dl>
          <a class="card-link" href="project-{p['slug']}.html"><span class="ar">تفاصيل المشروع</span><span class="en">Project details</span> <span aria-hidden="true">←</span></a>
        </div>
      </article>"""

def build_index():
    cards = "\n".join(card(p) for p in sorted(P, key=lambda x: x["price"]))
    area_btns = "".join(
        f'<button class="chip{" is-on" if k=="all" else ""}" type="button" data-area-btn="{k}"><span class="ar">{a}</span><span class="en">{e}</span></button>'
        for k, a, e in AREAS)
    dev_opts = "".join(f'<option value="{k}"><span></span>{a}</option>' for k, a, e in DEVS)
    n_proj = len(P)
    devs = len({p["dev_key"] for p in P})
    html = head("محمد عصام | مشاريع عقارية في 6 أكتوبر والشيخ زايد والقاهرة الجديدة",
                "Mohamed Essam | Real estate projects",
                "مشاريع سكنية مختارة من مطورين في 6 أكتوبر والشيخ زايد والقاهرة الجديدة، بأسعار البداية وخطط السداد وتواريخ التسليم.",
                "")
    html += f"""
<section class="hero">
  <div class="hero-bg"><img src="{HERO}" alt="" aria-hidden="true" fetchpriority="high"></div>
  <div class="wrap hero-in">
    <p class="eyebrow"><span class="ar">مشاريع مختارة · بيانات محدثة {UPDATED_AR}</span><span class="en">Selected projects · data updated {UPDATED_EN}</span></p>
    <h1>
      <span class="ar">مشاريع جاهزة للبيع<br>بأسعار وخطط سداد واضحة</span>
      <span class="en">Projects your team can sell<br>with clear prices and payment plans</span>
    </h1>
    <p class="hero-sub">
      <span class="ar">{n_proj} مشروع من {devs} مطورين في 6 أكتوبر والشيخ زايد ونيو زايد والقاهرة الجديدة. كل مشروع بصفحة فيها سعر البداية والمقدم ومدة التقسيط وتاريخ التسليم ومصدر البيانات.</span>
      <span class="en">{n_proj} projects from {devs} developers across 6th of October, Sheikh Zayed, New Zayed and New Cairo. Every project has its own page with starting price, down payment, instalment period, delivery date and the source.</span>
    </p>
    <div class="hero-act">
      <a class="btn btn-gold" href="#projects"><span class="ar">تصفح المشاريع</span><span class="en">Browse projects</span></a>
      <a class="btn btn-ghost" href="{wa('السلام عليكم، عايز أعرف المتاح في 6 أكتوبر والشيخ زايد')}" target="_blank" rel="noopener"><span class="ar">كلّمنا على واتساب</span><span class="en">Message on WhatsApp</span></a>
    </div>
    <dl class="hero-stats">
      <div><dt><span class="ar">مشروع</span><span class="en">projects</span></dt><dd>{n_proj}</dd></div>
      <div><dt><span class="ar">مطور</span><span class="en">developers</span></dt><dd>{devs}</dd></div>
      <div><dt><span class="ar">منطقة</span><span class="en">areas</span></dt><dd>4</dd></div>
      <div><dt><span class="ar">أقل سعر بداية</span><span class="en">lowest start</span></dt><dd>{money(min(p['price'] for p in P))}</dd></div>
    </dl>
  </div>
</section>

<section class="sec" id="projects">
  <div class="wrap">
    <div class="sec-head">
      <h2><span class="ar">المشاريع</span><span class="en">Projects</span></h2>
      <p><span class="ar">فلتر بالمنطقة أو المطور أو السعر. الأسعار استرشادية من صفحة المشروع على بروبرتي فايندر.</span><span class="en">Filter by area, developer or price. Prices are indicative, taken from each project's Property Finder page.</span></p>
    </div>

    <div class="filters" role="group" aria-label="Filters">
      <div class="chips">{area_btns}</div>
      <div class="filter-row">
        <label class="field">
          <span><span class="ar">المطور</span><span class="en">Developer</span></span>
          <select id="fDev"><option value="all"><span class="ar"></span>كل المطورين</option>{dev_opts}</select>
        </label>
        <label class="field">
          <span><span class="ar">السعر</span><span class="en">Price</span></span>
          <select id="fPrice">
            <option value="all">الكل / All</option>
            <option value="0-5000000">أقل من 5 مليون</option>
            <option value="5000000-10000000">5 – 10 مليون</option>
            <option value="10000000-15000000">10 – 15 مليون</option>
            <option value="15000000-999999999">أكثر من 15 مليون</option>
          </select>
        </label>
        <label class="field">
          <span><span class="ar">الترتيب</span><span class="en">Sort</span></span>
          <select id="fSort">
            <option value="price-asc">السعر: من الأقل</option>
            <option value="price-desc">السعر: من الأعلى</option>
            <option value="year-asc">التسليم: الأقرب</option>
          </select>
        </label>
        <label class="field field-search">
          <span><span class="ar">بحث</span><span class="en">Search</span></span>
          <input id="fSearch" type="search" placeholder="اسم المشروع أو المطور" autocomplete="off">
        </label>
      </div>
      <p class="result-count" id="count"></p>
    </div>

    <div class="grid" id="grid">
{cards}
    </div>
    <p class="empty" id="empty" hidden><span class="ar">مفيش نتائج بالفلتر ده. جرّب منطقة تانية أو وسّع السعر.</span><span class="en">No projects match these filters. Try another area or a wider price range.</span></p>
  </div>
</section>

<section class="sec sec-dark" id="how">
  <div class="wrap">
    <div class="sec-head">
      <h2><span class="ar">طريقة العمل مع الفريق</span><span class="en">How we work with the team</span></h2>
    </div>
    <ol class="steps">
      <li class="reveal">
        <span class="step-n">1</span>
        <h3><span class="ar">تختار المشروع</span><span class="en">Pick the project</span></h3>
        <p><span class="ar">من الصفحة دي بتشوف السعر والمقدم والتقسيط قبل أي مكالمة، فتقدر ترشح للمشتري بسرعة.</span><span class="en">Price, down payment and instalments are on the page before any call, so you can shortlist for a buyer fast.</span></p>
      </li>
      <li class="reveal">
        <span class="step-n">2</span>
        <h3><span class="ar">نراجع المتاح</span><span class="en">We check availability</span></h3>
        <p><span class="ar">بنكلم مكتب المبيعات ونتأكد من الوحدات المتاحة والخطة السارية، لأن الأسعار بتتغير مع كل إطلاق جديد.</span><span class="en">We call the sales office and confirm live units and the current plan, because prices change with every launch.</span></p>
      </li>
      <li class="reveal">
        <span class="step-n">3</span>
        <h3><span class="ar">نكمل مع العميل</span><span class="en">We follow the buyer</span></h3>
        <p><span class="ar">معاينة، حجز، وتعاقد مع المطور، مع متابعة الورق لحد التسليم.</span><span class="en">Viewing, reservation and the developer contract, with the paperwork followed through to handover.</span></p>
      </li>
    </ol>
  </div>
</section>

<section class="sec cta-sec">
  <div class="wrap cta-in">
    <div>
      <h2><span class="ar">عايز قائمة أسعار محدثة لفريقك؟</span><span class="en">Want a current price sheet for your team?</span></h2>
      <p><span class="ar">ابعت اسم المشروع اللي بتشتغل عليه وهبعتلك آخر خطة سداد متاحة.</span><span class="en">Send the project you are working on and I will send the latest payment plan available.</span></p>
    </div>
    <a class="btn btn-gold" href="{wa('السلام عليكم، عايز قائمة أسعار محدثة للمشاريع')}" target="_blank" rel="noopener"><span class="ar">واتساب</span><span class="en">WhatsApp</span></a>
  </div>
</section>
"""
    html += foot()
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(html)

def build_project(p):
    st_ar, st_en = chips(p)
    others = [q for q in P if q["area_key"] == p["area_key"] and q["slug"] != p["slug"]][:3]
    if len(others) < 3:
        others += [q for q in P if q["slug"] != p["slug"] and q not in others][:3 - len(others)]
    others_html = "\n".join(card(q, root="") for q in others)
    _img2 = p.get("img2")
    fig_html = ("""        <figure class="plan-fig">
          <img src="%s" alt="%s – master plan" loading="lazy">
          <figcaption><span class="ar">الماستر بلان كما هو منشور على صفحة المشروع.</span><span class="en">Master plan as published on the project page.</span></figcaption>
        </figure>""" % (_img2, p["ar"])) if _img2 else ""
    msg = f"السلام عليكم، عايز أعرف تفاصيل مشروع {p['ar']} — السعر المتاح وخطة السداد."
    html = head(f"{p['ar']} – {p['dev_ar']} | محمد عصام",
                f"{p['en']} – {p['dev_en']}",
                f"{p['ar']} من {p['dev_ar']} في {p['area_ar']}. سعر البداية {money(p['price'])} ج.م، مقدم {p['dp']}، تسليم {p['delivery_ar']}.",
                "", root="")
    html += f"""
<article class="proj">
  <div class="proj-hero">
    <img src="{p['img1']}" alt="{p['ar']} – {p['dev_ar']}" fetchpriority="high">
    <div class="proj-hero-ov">
      <div class="wrap">
        <nav class="crumbs" aria-label="Breadcrumb">
          <a href="index.html"><span class="ar">الرئيسية</span><span class="en">Home</span></a>
          <span aria-hidden="true">/</span>
          <a href="index.html#projects"><span class="ar">{p['area_ar']}</span><span class="en">{p['area_en']}</span></a>
        </nav>
        <h1><span class="ar">{p['ar']}</span><span class="en">{p['en']}</span></h1>
        <p class="proj-sub">
          <span class="ar">{p['dev_ar']} · {p['area_ar']} · {p['loc_ar']}</span>
          <span class="en">{p['dev_en']} · {p['area_en']} · {p['loc_en']}</span>
        </p>
        <span class="tag tag-status {'ready' if p['dyear']<=2026 else ''}"><span class="ar">{st_ar}</span><span class="en">{st_en}</span></span>
      </div>
    </div>
  </div>

  <div class="wrap proj-body">
    <div class="facts">
      <div class="fact">
        <span><span class="ar">سعر البداية</span><span class="en">Starting price</span></span>
        <strong><span class="ar">{money(p['price'])} ج.م</span><span class="en">EGP {money(p['price'])}</span></strong>
      </div>
      <div class="fact">
        <span><span class="ar">المقدم</span><span class="en">Down payment</span></span>
        <strong>{p['dp']}</strong>
      </div>
      <div class="fact">
        <span><span class="ar">مدة التقسيط</span><span class="en">Instalments</span></span>
        <strong><span class="ar">{p['years_ar']}</span><span class="en">{p['years_en']}</span></strong>
      </div>
      <div class="fact">
        <span><span class="ar">التسليم</span><span class="en">Delivery</span></span>
        <strong><span class="ar">{p['delivery_ar']}</span><span class="en">{p['delivery_en']}</span></strong>
      </div>
    </div>

    <div class="proj-cols">
      <div class="proj-main">
        <h2><span class="ar">عن المشروع</span><span class="en">About the project</span></h2>
        <p class="lead"><span class="ar">{p['desc_ar']}</span><span class="en">{p['desc_en']}</span></p>

        <h2><span class="ar">الوحدات والمساحات</span><span class="en">Units and sizes</span></h2>
        <table class="tbl">
          <tbody>
            <tr><th><span class="ar">نوع الوحدات</span><span class="en">Unit types</span></th><td><span class="ar">{p['types_ar']}</span><span class="en">{p['types_en']}</span></td></tr>
            <tr><th><span class="ar">المساحات</span><span class="en">Sizes</span></th><td><span class="ar">{p['sizes_ar']}</span><span class="en">{p['sizes_en']}</span></td></tr>
            <tr><th><span class="ar">المطور</span><span class="en">Developer</span></th><td><span class="ar">{p['dev_ar']}</span><span class="en">{p['dev_en']}</span></td></tr>
            <tr><th><span class="ar">المنطقة</span><span class="en">Area</span></th><td><span class="ar">{p['area_ar']} – {p['loc_ar']}</span><span class="en">{p['area_en']} – {p['loc_en']}</span></td></tr>
            <tr><th><span class="ar">نوع الملكية</span><span class="en">Ownership</span></th><td><span class="ar">تمليك حر</span><span class="en">Freehold</span></td></tr>
          </tbody>
        </table>

{fig_html}
      </div>

      <aside class="proj-side">
        <div class="side-card">
          <h3><span class="ar">خطة السداد</span><span class="en">Payment plan</span></h3>
          <ul class="side-list">
            <li><span><span class="ar">المقدم</span><span class="en">Down payment</span></span><b>{p['dp']}</b></li>
            <li><span><span class="ar">التقسيط</span><span class="en">Instalments</span></span><b><span class="ar">{p['years_ar']}</span><span class="en">{p['years_en']}</span></b></li>
            <li><span><span class="ar">سعر البداية</span><span class="en">Starting price</span></span><b><span class="ar">{money(p['price'])} ج.م</span><span class="en">EGP {money(p['price'])}</span></b></li>
            <li><span><span class="ar">التسليم</span><span class="en">Delivery</span></span><b><span class="ar">{p['delivery_ar']}</span><span class="en">{p['delivery_en']}</span></b></li>
          </ul>
          <a class="btn btn-gold btn-block" href="{wa(msg)}" target="_blank" rel="noopener"><span class="ar">اسأل عن {p['ar']}</span><span class="en">Ask about {p['en']}</span></a>
          <a class="btn btn-line btn-block" href="tel:+{PHONE}"><span class="ar">اتصل: 010 6370 5088</span><span class="en">Call: +20 106 370 5088</span></a>
          <p class="side-note">
            <span class="ar">الأرقام دي من صفحة المشروع على بروبرتي فايندر ({UPDATED_AR}). بنأكد الوحدة المتاحة والسعر النهائي قبل الحجز.</span>
            <span class="en">These figures come from the project page on Property Finder ({UPDATED_EN}). Live availability and the final price are confirmed before booking.</span>
          </p>
        </div>
      </aside>
    </div>

    <p class="src-line">
      <span class="ar">مصدر البيانات: <a href="{p['src']}" target="_blank" rel="noopener nofollow">صفحة {p['ar']} على بروبرتي فايندر</a></span>
      <span class="en">Source: <a href="{p['src']}" target="_blank" rel="noopener nofollow">{p['en']} on Property Finder</a></span>
    </p>
  </div>

  <section class="sec sec-alt">
    <div class="wrap">
      <div class="sec-head">
        <h2><span class="ar">مشاريع تانية في نفس المنطقة</span><span class="en">More projects in the same area</span></h2>
      </div>
      <div class="grid grid-3">
{others_html}
      </div>
    </div>
  </section>
</article>
"""
    html += foot("../")
    open(os.path.join(OUT, "project-" + p["slug"] + ".html"), "w", encoding="utf-8").write(html)

if __name__ == "__main__":
    
    build_index()
    for p in P:
        build_project(p)
    for _p in P: json.dump(_p, open(os.path.join(OUT, _p["slug"] + ".json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    print("built", len(P), "projects")
