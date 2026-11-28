#!/usr/bin/env python3
"""SP Exam — multi-page static SEO site generator.
Assembles every page from one shared template so header/sidebar/footer
and SEO blocks stay identical in structure on every page.
Run: python3 build.py   (writes index.html files, sitemap.xml, robots.txt)
"""
import os, json, html
BASE = "https://sp-exam-bd.netlify.app"
ROOT = os.path.dirname(os.path.abspath(__file__))
ORG_JSON = {
 "@context":"https://schema.org","@type":"EducationalOrganization",
 "name":"SP Exam","url":BASE,
 "description":"SP Exam — Online Examination Platform by SP Siam Ahmed. HSC Chemistry model exams, timed MCQ practice, instant score and explanations.",
 "founder":{"@type":"Person","name":"SP Siam Ahmed","jobTitle":"Full Stack Web Developer","worksFor":{"@type":"Organization","name":"Nlith Agency","url":"https://nlith-agency.netlify.app/"}},
 "sameAs":["https://nlith-agency.netlify.app/"]
}
NAV = [("/", "হোম"), ("/exams/", "পরীক্ষাসমূহ"), ("/exam-portal/", "Exam Portal"),
 ("/results/", "ফলাফল"), ("/leaderboard/", "লিডারবোর্ড"), ("/features/", "ফিচার"),
 ("/about/", "আমাদের সম্পর্কে"), ("/contact/", "যোগাযোগ"), ("/developer/", "ডেভেলপার")]
FOOTER_LINKS = [("/", "হোম"), ("/about/", "আমাদের সম্পর্কে"), ("/features/", "ফিচার"),
 ("/exams/", "পরীক্ষাসমূহ"), ("/exam-portal/", "Exam Portal"), ("/results/", "ফলাফল"),
 ("/contact/", "যোগাযোগ"), ("/developer/", "ডেভেলপার"), ("/privacy/", "গোপনীয়তা নীতি"), ("/terms/", "শর্তাবলি")]

def page_jsonld(p):
    d = {"@context":"https://schema.org","@type":"WebPage","name":p["title"],
         "url":BASE + p["path"],"description":p["desc"],
         "isPartOf":{"@type":"WebSite","name":"SP Exam","url":BASE},
         "author":{"@type":"Person","name":"SP Siam Ahmed","jobTitle":"Full Stack Web Developer"}}
    return json.dumps(d, ensure_ascii=False)

def render(p, content):
    nav = "".join(f'<a href="{u}" class="{"active" if u==p["path"] else ""}">{l}</a>' for u,l in NAV)
    foot = "".join(f'<a href="{u}">{l}</a><br>' for u,l in FOOTER_LINKS)
    robots = '<meta name="robots" content="noindex, nofollow">' if p.get("noindex") else '<meta name="robots" content="index, follow">'
    return f"""<!DOCTYPE html>
<html lang="bn">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(p["title"])}</title>
<meta name="description" content="{html.escape(p["desc"])}">
<meta name="keywords" content="{html.escape(p["keywords"])}">
<link rel="canonical" href="{BASE}{p["path"]}">
{robots}
<meta name="google-site-verification" content="V1bxr8Gtwikp1neRqicqYgQcgdjvbO65QmzBs7rUBos" />
<meta property="og:type" content="website">
<meta property="og:site_name" content="SP Exam">
<meta property="og:title" content="{html.escape(p["title"])}">
<meta property="og:description" content="{html.escape(p["desc"])}">
<meta property="og:url" content="{BASE}{p["path"]}">
<meta name="twitter:card" content="summary">
<meta name="author" content="SP Siam Ahmed">
<link rel="stylesheet" href="/assets/css/style.css">
<script type="application/ld+json">{page_jsonld(p)}</script>
<script type="application/ld+json">{json.dumps(ORG_JSON, ensure_ascii=False)}</script>
</head>
<body>
<div class="layout">
<aside class="sidebar" id="sidebar">
<div class="brand"><span class="mark">SP</span> SP Exam</div>
<nav class="nav">
<a href="/" class="{'active' if p["path"]=="/" else ""}">🏠 হোম</a>
<a href="/exams/" class="{'active' if p["path"].startswith("/exams") else ""}">📝 পরীক্ষাসমূহ</a>
<a href="/exam-portal/" class="{'active' if p["path"]=="/exam-portal/" else ""}">🎯 Exam Portal</a>
<a href="/results/" class="{'active' if p["path"]=="/results/" else ""}">📊 ফলাফল</a>
<a href="/leaderboard/" class="{'active' if p["path"]=="/leaderboard/" else ""}">🏆 লিডারবোর্ড</a>
<div class="sec">সাধারণ</div>
<a href="/features/">✨ ফিচার</a>
<a href="/about/">ℹ️ আমাদের সম্পর্কে</a>
<a href="/contact/">✉️ যোগাযোগ</a>
<a href="/developer/">👨‍💻 ডেভেলপার</a>
<div class="sec">অ্যাকাউন্ট</div>
<a href="/login/">🔑 লগইন</a>
<a href="/register/">📝 রেজিস্টার</a>
<a href="/profile/">👤 প্রোফাইল</a>
</nav>
<div class="side-note"><strong>নোট:</strong> এই সাইটে এখন শুধু রসায়ন (Chemistry) বিষয়ের প্রশ্ন আছে। অন্য বিষয় আসলে এখানেই জানানো হবে — ভুয়া বিষয় বা প্রশ্ন যোগ করা হয়নি।</div>
</aside>
<div class="main">
<div class="topbar">
<button class="menu-btn" id="menuBtn" aria-label="মেনু খুলুন">☰ মেনু</button>
<span><strong>SP Exam</strong> — Online Examination Platform</span>
<a class="cta" href="/register/">রেজিস্টার করুন</a>
</div>
<main class="content">
{content}
</main>
<footer>
<div class="cols">
<div><strong>SP Exam</strong><br>Online Examination Platform<br>HSC মডেল পরীক্ষা, সময়বদ্ধ MCQ অনুশীলন, তাৎক্ষণিক ফলাফল ও ব্যাখ্যা।</div>
<div><strong>দ্রুত লিংক</strong><br>{foot}</div>
<div><strong>বিষয়</strong><br>রসায়ন ১ম পত্র<br>রসায়ন ২য় পত্র<br><span style="color:var(--muted)">অন্য বিষয় শীঘ্রই আসছে (প্রশ্ন তৈরি হলে)</span></div>
</div>
<p class="credit">Project by <a href="https://nlith-agency.netlify.app/">Nlith Agency</a> &nbsp;|&nbsp; Developer: <a href="/developer/">SP Siam Ahmed</a>, Full Stack Web Developer, CEO Nlith Agency</p>
</footer>
</div>
</div>
<script src="/assets/js/exam.js"></script>
</body>
</html>
"""

# ---------------------------------------------------------------- pages
KW = "SP Exam, SP Siam Ahmed project, sp siam ahmed, md siam, md siam project, nlith agency, online exam Bangladesh, HSC exam"
PAGES = []

def add(path, title, desc, keywords, body, noindex=False):
    PAGES.append({"path":path,"title":title,"desc":desc,"keywords":keywords,"body":body,"noindex":noindex})

add("/", "SP Exam — Online Examination Platform | HSC Chemistry Model Exams",
 "SP Exam — HSC রসায়ন মডেল পরীক্ষা, সময়বদ্ধ MCQ অনুশীলন, তাৎক্ষণিক স্কোর ও ব্যাখ্যাসহ অনলাইন পরীক্ষার প্ল্যাটফর্ম। SP Siam Ahmed-এর প্রজেক্ট।", KW, """
<div class="hero">
<p class="badge">HSC • রসায়ন • মডেল পরীক্ষা</p>
<h1>SP Exam — অনলাইন পরীক্ষার প্ল্যাটফর্ম</h1>
<p>HSC রসায়নের মডেল পরীক্ষা দিন — নিজের বিষয়, অধ্যায় ও টপিক বেছে নিন, সময় ধরে পরীক্ষা দিন, আর সঙ্গে সঙ্গে স্কোর ও ব্যাখ্যা দেখুন। আমাদের নিজস্ব প্রশ্নব্যাংক থেকে প্রশ্ন আসে।</p>
<a class="btn" href="/exam-portal/">এখনই পরীক্ষা দিন →</a>
<a class="btn ghost" href="/exams/">পরীক্ষার তালিকা দেখুন</a>
</div>
<div class="cards">
<div class="card"><div class="big">50</div><div class="label">মোট প্রশ্ন (২টি পেপার)</div></div>
<div class="card"><div class="big">2</div><div class="label">প্রকাশিত পরীক্ষা</div></div>
<div class="card"><div class="big">1</div><div class="label">বিষয় — রসায়ন</div></div>
<div class="card"><div class="big">25</div><div class="label">প্রতি পেপারে প্রশ্ন</div></div>
</div>
<h2>কীভাবে কাজ করে</h2>
<div class="cards">
<div class="card"><h3>১. পরীক্ষা বাছুন</h3><p>রসায়ন ১ম বা ২য় পত্রের মডেল পরীক্ষা বেছে নিন। প্রতিটি পরীক্ষার কোড, সেট ও প্রশ্নসংখ্যা আগেই দেখে নিতে পারবেন।</p></div>
<div class="card"><h3>২. সময় ধরে পরীক্ষা দিন</h3><p>নির্ধারিত সময়ের মধ্যে উত্তর দিন। প্রশ্ন প্যালেট থেকে যেকোনো প্রশ্নে যাওয়া যায়, পরে দেখার জন্য চিহ্নিত করা যায়।</p></div>
<div class="card"><h3>৩. ফলাফল ও ব্যাখ্যা</h3><p>জমা দেওয়ার পর সঠিক/ভুল সংখ্যা, স্কোর ও প্রতিটি প্রশ্নের ব্যাখ্যা দেখুন। ফল প্রকাশের পর ফলাফল পেজেও দেখা যাবে।</p></div>
</div>
<h2>পরীক্ষাসমূহ</h2>
<table class="table"><tr><th>পরীক্ষা</th><th>কোড</th><th>সেট</th><th>প্রশ্ন</th><th></th></tr>
<tr><td>রসায়ন ১ম পত্র</td><td>176</td><td>ক</td><td>২৫টি</td><td><a href="/exams/chemistry-1st-paper/">বিস্তারিত →</a></td></tr>
<tr><td>রসায়ন ২য় পত্র</td><td>177</td><td>খ</td><td>২৫টি</td><td><a href="/exams/chemistry-2nd-paper/">বিস্তারিত →</a></td></tr></table>
<div class="notice blue"><strong>সততার নোট:</strong> SP Exam-এ এখন শুধু রসায়ন বিষয়ের প্রশ্ন আছে। অন্য কোনো বিষয়ের প্রশ্ন আছে বলে দাবি করা হয় না, আর কোনো বাইরের প্রতিষ্ঠানের সঙ্গে ইন্টিগ্রেশনও নেই — প্রশ্ন আমাদের নিজস্ব প্রশ্নব্যাংকের।</div>
<h2>ফিচার</h2>
<p>MCQ ও CQ পরীক্ষা, টাইমার, প্রশ্ন প্যালেট, Mark for Review, অটোসেভ, সময় শেষে অটো-সাবমিট, নেগেটিভ মার্কিং (0 / 0.25 — পরীক্ষাভেদে), ফলাফলের ইতিহাস ও লিডারবোর্ড। বিস্তারিত জানতে <a href="/features/">ফিচার পেজ</a> দেখুন।</p>
<p><a class="btn orange" href="/exam-portal/">ফ্রি অনুশীলন পরীক্ষা দিন</a></p>
""")

add("/about/", "About SP Exam — আমাদের সম্পর্কে | SP Siam Ahmed",
 "SP Exam সম্পর্কে জানুন — HSC শিক্ষার্থীদের জন্য অনলাইন পরীক্ষার প্ল্যাটফর্ম, নিজস্ব প্রশ্নব্যাংক, সময়বদ্ধ পরীক্ষা ও তাৎক্ষণিক ফলাফল।", KW, """
<p class="breadcrumb">হোম / আমাদের সম্পর্কে</p>
<h1>আমাদের সম্পর্কে</h1>
<p>SP Exam একটি অনলাইন পরীক্ষার প্ল্যাটফর্ম। লক্ষ্য একটাই — HSC শিক্ষার্থীরা যেন বই পড়ার পাশাপাশি সময় ধরে মডেল পরীক্ষা দিয়ে নিজের প্রস্তুতি যাচাই করতে পারে।</p>
<h2>আমরা কী করি</h2>
<ul><li>HSC রসায়নের মডেল পরীক্ষা (১ম ও ২য় পত্র)</li>
<li>সময়বদ্ধ MCQ পরীক্ষা, প্রশ্ন প্যালেট ও Mark for Review</li>
<li>জমা দেওয়ার পর তাৎক্ষণিক স্কোর, সঠিক/ভুল সংখ্যা ও ব্যাখ্যা</li>
<li>ছাত্র, শিক্ষক ও অ্যাডমিন — তিনটি ভূমিকা (পূর্ণ সংস্করণে)</li></ul>
<h2>আমরা কী করি না</h2>
<ul><li>অন্য কোনো প্রতিষ্ঠানের প্রশ্ন বা কনটেন্ট কপি করি না — প্রশ্ন আমাদের নিজস্ব প্রশ্নব্যাংকের।</li>
<li>কোনো বাইরের পরীক্ষা প্ল্যাটফর্মের সঙ্গে ইন্টিগ্রেশন আছে বলে দাবি করি না।</li>
<li>ভুয়া ব্যবহারকারী, ভুয়া ফলাফল বা ভুয়া রিভিউ দেখাই না।</li></ul>
<p>এই সাইটটি তৈরি করেছেন <a href="/developer/">SP Siam Ahmed</a> — Full Stack Web Developer, CEO Nlith Agency।</p>
""")

add("/features/", "SP Exam Features — পরীক্ষার ফিচারসমূহ",
 "SP Exam-এর ফিচার: MCQ ও CQ পরীক্ষা, টাইমার, প্রশ্ন প্যালেট, Mark for Review, অটোসেভ, অটো-সাবমিট, নেগেটিভ মার্কিং, ফলাফল ও লিডারবোর্ড।", KW, """
<p class="breadcrumb">হোম / ফিচার</p>
<h1>ফিচারসমূহ</h1>
<div class="cards">
<div class="card"><h3>📝 MCQ ও CQ পরীক্ষা</h3><p>বহুনির্বাচনি ও সৃজনশীল — দুই ধরনের পরীক্ষার কাঠামো। অনুশীলন পরীক্ষায় এখন MCQ আছে।</p></div>
<div class="card"><h3>⏱️ টাইমার ও অটো-সাবমিট</h3><p>নির্ধারিত সময় দেখা যায়; সময় শেষ হলে পরীক্ষা নিজে থেকে জমা হয়ে যায়।</p></div>
<div class="card"><h3>🎛️ প্রশ্ন প্যালেট</h3><p>সব প্রশ্ন এক নজরে — কোনটা দেওয়া হয়েছে, কোনটা চিহ্নিত, কোনটা বাকি।</p></div>
<div class="card"><h3>🔖 Mark for Review</h3><p>সন্দেহের প্রশ্ন পরে দেখার জন্য চিহ্নিত করে রাখুন, শেষে আবার ফিরে আসুন।</p></div>
<div class="card"><h3>💾 অটোসেভ</h3><p>অনুশীলন পরীক্ষায় আপনার উত্তর ব্রাউজারেই সংরক্ষিত হয় — পেজ রিফ্রেশ হলেও হারায় না।</p></div>
<div class="card"><h3>📉 নেগেটিভ মার্কিং</h3><p>পরীক্ষাভেদে নেগেটিভ মার্কিং 0 বা 0.25 — প্রতিটি পরীক্ষার বিবরণে তা লেখা থাকে। অনুশীলন পরীক্ষায় নেগেটিভ মার্কিং নেই।</p></div>
<div class="card"><h3>📊 ফলাফল ও ইতিহাস</h3><p>ফল প্রকাশের পর ফলাফল পেজে স্কোর দেখা যায়; আগের পরীক্ষার ইতিহাস সংরক্ষিত থাকে।</p></div>
<div class="card"><h3>🏆 লিডারবোর্ড</h3><p>প্রকাশিত পরীক্ষার ফলাফলের ভিত্তিতে লিডারবোর্ড তৈরি হয় — ভুয়া নাম বা স্কোর দেখানো হয় না।</p></div>
</div>
<div class="notice"><strong>ভূমিকা:</strong> ছাত্র, শিক্ষক ও অ্যাডমিন — তিনটি ভূমিকা পূর্ণ সংস্করণের জন্য পরিকল্পিত। এই স্ট্যাটিক সংস্করণে লগইন/রেজিস্টার ডেমো ফর্ম মাত্র, কোনো ব্যাকএন্ড নেই।</div>
""")

add("/exams/", "SP Exam — সব পরীক্ষা | HSC Chemistry Model Exams",
 "SP Exam-এর সব পরীক্ষার তালিকা — HSC রসায়ন ১ম পত্র (কোড 176) ও ২য় পত্র (কোড 177), প্রতিটিতে ২৫টি প্রশ্ন।", KW, """
<p class="breadcrumb">হোম / পরীক্ষাসমূহ</p>
<h1>সব পরীক্ষা</h1>
<p>এখন প্রকাশিত পরীক্ষা ২টি — দুটোই রসায়ন বিষয়ের। অন্য বিষয়ের পরীক্ষা প্রশ্ন তৈরি হলেই এখানে যোগ হবে।</p>
<table class="table"><tr><th>পরীক্ষা</th><th>কোড</th><th>সেট</th><th>প্রশ্ন</th><th>সময়</th><th></th></tr>
<tr><td><strong>রসায়ন ১ম পত্র</strong></td><td>176</td><td>ক</td><td>২৫টি</td><td>২৫ মিনিট*</td><td><a href="/exams/chemistry-1st-paper/">বিস্তারিত →</a></td></tr>
<tr><td><strong>রসায়ন ২য় পত্র</strong></td><td>177</td><td>খ</td><td>২৫টি</td><td>২৫ মিনিট*</td><td><a href="/exams/chemistry-2nd-paper/">বিস্তারিত →</a></td></tr></table>
<p style="color:var(--muted);font-size:.9rem">* পূর্ণ সংস্করণের সময়সীমা; অনুশীলন পরীক্ষায় ১০টি প্রশ্নের জন্য ১০ মিনিট দেওয়া হয়।</p>
<p><a class="btn" href="/exam-portal/">অনুশীলন পরীক্ষা শুরু করুন</a></p>
""")

add("/exams/chemistry-1st-paper/", "Chemistry 1st Paper Model Exam — রসায়ন ১ম পত্র (কোড 176) | SP Exam",
 "রসায়ন ১ম পত্র মডেল পরীক্ষা — কোড 176, সেট ক, ২৫টি প্রশ্ন। HSC Chemistry 1st Paper model exam on SP Exam.", KW, """
<p class="breadcrumb">হোম / পরীক্ষাসমূহ / রসায়ন ১ম পত্র</p>
<h1>রসায়ন ১ম পত্র — মডেল পরীক্ষা</h1>
<div class="cards">
<div class="card"><div class="big">176</div><div class="label">পরীক্ষার কোড</div></div>
<div class="card"><div class="big">ক</div><div class="label">সেট</div></div>
<div class="card"><div class="big">25</div><div class="label">প্রশ্ন</div></div>
<div class="card"><div class="big">MCQ</div><div class="label">প্রশ্নের ধরন</div></div>
</div>
<h2>পরীক্ষা সম্পর্কে</h2>
<p>এই পরীক্ষাটি HSC রসায়ন ১ম পত্রের সিলেবাসের ওপর ভিত্তি করে তৈরি। প্রশ্নগুলো SP Exam-এর নিজস্ব প্রশ্নব্যাংক থেকে নেওয়া। পরীক্ষা দিতে <a href="/exam-portal/">Exam Portal</a>-এ যান — সেখানে ১০টি সাধারণ রসায়ন প্রশ্নের অনুশীলন পরীক্ষা আছে, যেটি ব্রাউজারেই চলে।</p>
<h2>নিয়ম</h2>
<ul><li>নির্ধারিত সময়ের মধ্যে উত্তর দিন; সময় শেষ হলে পরীক্ষা অটো-সাবমিট হবে।</li><li>নেগেটিভ মার্কিং থাকলে পরীক্ষার বিবরণে লেখা থাকবে (0 বা 0.25)।</li><li>ফলাফল প্রকাশের পর <a href="/results/">ফলাফল পেজে</a> দেখা যাবে।</li></ul>
<p><a class="btn orange" href="/exam-portal/">অনুশীলন পরীক্ষা দিন</a> <a class="btn" href="/exams/chemistry-2nd-paper/">২য় পত্র দেখুন →</a></p>
""")

add("/exams/chemistry-2nd-paper/", "Chemistry 2nd Paper Model Exam — রসায়ন ২য় পত্র (কোড 177) | SP Exam",
 "রসায়ন ২য় পত্র মডেল পরীক্ষা — কোড 177, সেট খ, ২৫টি প্রশ্ন। HSC Chemistry 2nd Paper model exam on SP Exam.", KW, """
<p class="breadcrumb">হোম / পরীক্ষাসমূহ / রসায়ন ২য় পত্র</p>
<h1>রসায়ন ২য় পত্র — মডেল পরীক্ষা</h1>
<div class="cards">
<div class="card"><div class="big">177</div><div class="label">পরীক্ষার কোড</div></div>
<div class="card"><div class="big">খ</div><div class="label">সেট</div></div>
<div class="card"><div class="big">25</div><div class="label">প্রশ্ন</div></div>
<div class="card"><div class="big">MCQ</div><div class="label">প্রশ্নের ধরন</div></div>
</div>
<h2>পরীক্ষা সম্পর্কে</h2>
<p>এই পরীক্ষাটি HSC রসায়ন ২য় পত্রের সিলেবাসের ওপর ভিত্তি করে তৈরি। প্রশ্নগুলো SP Exam-এর নিজস্ব প্রশ্নব্যাংক থেকে নেওয়া। পরীক্ষা দিতে <a href="/exam-portal/">Exam Portal</a>-এ যান — সেখানে ১০টি সাধারণ রসায়ন প্রশ্নের অনুশীলন পরীক্ষা আছে, যেটি ব্রাউজারেই চলে।</p>
<h2>নিয়ম</h2>
<ul><li>নির্ধারিত সময়ের মধ্যে উত্তর দিন; সময় শেষ হলে পরীক্ষা অটো-সাবমিট হবে।</li><li>নেগেটিভ মার্কিং থাকলে পরীক্ষার বিবরণে লেখা থাকবে (0 বা 0.25)।</li><li>ফলাফল প্রকাশের পর <a href="/results/">ফলাফল পেজে</a> দেখা যাবে।</li></ul>
<p><a class="btn orange" href="/exam-portal/">অনুশীলন পরীক্ষা দিন</a> <a class="btn" href="/exams/chemistry-1st-paper/">১ম পত্র দেখুন →</a></p>
""")

add("/exam-portal/", "Exam Portal — অনুশীলন পরীক্ষা দিন | SP Exam",
 "SP Exam Exam Portal — ১০টি সাধারণ HSC রসায়ন প্রশ্নের অনুশীলন পরীক্ষা। ১০ মিনিটের টাইমার, প্রশ্ন প্যালেট, Mark for Review, তাৎক্ষণিক স্কোর ও ব্যাখ্যা।", KW, """
<p class="breadcrumb">হোম / Exam Portal</p>
<h1>Exam Portal — অনুশীলন পরীক্ষা</h1>
<div id="examIntro">
<div class="notice blue"><strong>এটি একটি অনুশীলন পরীক্ষা।</strong> ১০টি সাধারণ HSC রসায়ন প্রশ্ন, সময় ১০ মিনিট, প্রতিটি প্রশ্নে ১ নম্বর, নেগেটিভ মার্কিং নেই। আপনার উত্তর শুধু আপনার ব্রাউজারেই থাকে — কোথাও পাঠানো বা সংরক্ষণ করা হয় না। জমা দেওয়ার পর সঠিক উত্তর ও ব্যাখ্যা দেখতে পাবেন।</div>
<p>প্রশ্নগুলো SP Exam-এর জন্য নতুন করে লেখা সাধারণ রসায়ন প্রশ্ন — এগুলো কোনো বোর্ড প্রশ্নপত্রের কপি নয়।</p>
<p><button class="btn orange" onclick="startExam()">পরীক্ষা শুরু করুন</button></p>
<h2>পরীক্ষার নিয়ম</h2>
<ul><li>মোট প্রশ্ন ১০টি, সময় ১০ মিনিট।</li><li>প্রশ্ন প্যালেট থেকে যেকোনো প্রশ্নে যাওয়া যায়।</li><li>সন্দেহের প্রশ্ন Mark for Review দিয়ে চিহ্নিত করুন।</li><li>সময় শেষ হলে পরীক্ষা নিজে থেকে জমা হয়ে যাবে।</li></ul>
</div>
<div id="examArea" style="display:none">
<p><strong id="timer">বাকি সময়: 10:00</strong></p>
<div class="palette" id="palette"></div>
<div id="qbox"></div>
<p><button class="btn" onclick="current=Math.max(0,current-1);renderQ()">← আগের প্রশ্ন</button>
<button class="btn" onclick="current=Math.min(QUESTIONS.length-1,current+1);renderQ()">পরের প্রশ্ন →</button>
<button class="btn orange" onclick="if(confirm('পরীক্ষা জমা দিতে চান?')) submitExam(false)">জমা দিন</button></p>
</div>
<noscript><div class="notice"><strong>জাভাস্ক্রিপ্ট বন্ধ আছে।</strong> ইন্টার‌্যাক্টিভ অনুশীলন পরীক্ষা চালাতে জাভাস্ক্রিপ্ট দরকার। সাইটের বাকি সব তথ্য জাভাস্ক্রিপ্ট ছাড়াই পড়া যায়।</div></noscript>
""")

add("/results/", "SP Exam Results — ফলাফল | SP Siam Ahmed",
 "SP Exam ফলাফল — প্রকাশিত পরীক্ষার ফলাফল এখানে দেখা যায়। এখনো কোনো ফল প্রকাশিত হয়নি; ফল প্রকাশের নিয়ম জানুন।", KW, """
<p class="breadcrumb">হোম / ফলাফল</p>
<h1>ফলাফল</h1>
<div class="notice"><strong>এখনো কোনো ফল প্রকাশিত হয়নি।</strong> পরীক্ষার ফল প্রকাশের পর এখানে স্কোর, সঠিক/ভুল সংখ্যা ও মেধাতালিকায় অবস্থান দেখা যাবে। ভুয়া ফলাফল দেখানো হয় না — শুধু আসল, প্রকাশিত ফলই এখানে আসবে।</div>
<h2>ফলাফল কীভাবে কাজ করে</h2>
<ul><li>পরীক্ষা শেষ হওয়ার পর শিক্ষক/অ্যাডমিন ফল প্রকাশ করেন।</li><li>প্রকাশের পর প্রত্যেকে নিজের স্কোর, সঠিক ও ভুল উত্তরের সংখ্যা দেখতে পায়।</li><li>অনুশীলন পরীক্ষার ফল সঙ্গে সঙ্গে দেখা যায় — <a href="/exam-portal/">Exam Portal</a>-এ পরীক্ষা দিয়ে দেখুন।</li></ul>
<p><a class="btn" href="/exam-portal/">অনুশীলন পরীক্ষা দিন</a></p>
""")

add("/leaderboard/", "SP Exam Leaderboard — লিডারবোর্ড",
 "SP Exam লিডারবোর্ড — প্রকাশিত পরীক্ষার ফলাফলের ভিত্তিতে তৈরি হয়। এখনো কোনো প্রকাশিত ফল নেই, তাই তালিকা খালি।", KW, """
<p class="breadcrumb">হোম / লিডারবোর্ড</p>
<h1>লিডারবোর্ড</h1>
<div class="notice"><strong>তালিকা এখন খালি।</strong> লিডারবোর্ড শুধু প্রকাশিত পরীক্ষার আসল ফলাফল থেকে তৈরি হয়। এখনো কোনো পরীক্ষার ফল প্রকাশিত হয়নি, তাই এখানে কোনো নাম বা স্কোর দেখানো হয়নি — ভুয়া নাম বা স্কোর যোগ করা হয় না।</div>
<h2>লিডারবোর্ড কীভাবে তৈরি হয়</h2>
<ul><li>প্রকাশিত পরীক্ষায় অংশ নেওয়া শিক্ষার্থীদের স্কোরের ভিত্তিতে সাজানো হয়।</li><li>সমান স্কোর হলে কম সময়ে জমা দেওয়া শিক্ষার্থী আগে থাকে।</li><li>ফল প্রকাশের পর এই পেজেই তালিকা দেখা যাবে।</li></ul>
""")

add("/login/", "Login — SP Exam", "SP Exam-এ লগইন করুন। এই স্ট্যাটিক সংস্করণে লগইন ফর্মটি ডেমো মাত্র — কোনো অ্যাকাউন্ট তৈরি বা পাসওয়ার্ড সংরক্ষণ করা হয় না।", KW, """
<p class="breadcrumb">হোম / লগইন</p>
<h1>লগইন</h1>
<div class="notice"><strong>ডেমো ফর্ম:</strong> এই স্ট্যাটিক সাইটে কোনো ব্যাকএন্ড নেই। এই ফর্ম জমা দিলে কোথাও কিছু পাঠানো হয় না, কোনো অ্যাকাউন্টে লগইন হয় না, পাসওয়ার্ড সংরক্ষণ করা হয় না। পূর্ণ সংস্করণে এখানে আসল লগইন থাকবে।</div>
<form onsubmit="alert('ডেমো ফর্ম — কিছু জমা দেওয়া হয়নি।');return false;"><div class="field">
<label for="email">ইমেইল</label><input id="email" type="email" placeholder="you@example.com" required>
<label for="pw">পাসওয়ার্ড</label><input id="pw" type="password" placeholder="••••••••" required>
<br><button class="btn" type="submit">লগইন (ডেমো)</button></div></form>
<p>অ্যাকাউন্ট নেই? <a href="/register/">রেজিস্টার করুন</a></p>
""", noindex=True)

add("/register/", "Register — SP Exam", "SP Exam-এ রেজিস্টার করুন। এই স্ট্যাটিক সংস্করণে রেজিস্টার ফর্মটি ডেমো মাত্র — কোনো অ্যাকাউন্ট তৈরি বা তথ্য সংরক্ষণ করা হয় না।", KW, """
<p class="breadcrumb">হোম / রেজিস্টার</p>
<h1>রেজিস্টার</h1>
<div class="notice"><strong>ডেমো ফর্ম:</strong> এই স্ট্যাটিক সাইটে কোনো ব্যাকএন্ড নেই। এই ফর্ম জমা দিলে কোথাও কিছু পাঠানো হয় না, কোনো অ্যাকাউন্ট তৈরি হয় না। পূর্ণ সংস্করণে এখানে ছাত্র/শিক্ষক অ্যাকাউন্ট তৈরি করা যাবে।</div>
<form onsubmit="alert('ডেমো ফর্ম — কিছু জমা দেওয়া হয়নি।');return false;"><div class="field">
<label for="name">নাম</label><input id="name" type="text" placeholder="আপনার নাম" required>
<label for="email2">ইমেইল</label><input id="email2" type="email" placeholder="you@example.com" required>
<label for="role">ভূমিকা</label><select id="role"><option>ছাত্র</option><option>শিক্ষক</option></select>
<label for="pw2">পাসওয়ার্ড</label><input id="pw2" type="password" placeholder="••••••••" required>
<br><button class="btn orange" type="submit">রেজিস্টার (ডেমো)</button></div></form>
<p>ইতিমধ্যে অ্যাকাউন্ট আছে? <a href="/login/">লগইন করুন</a></p>
""", noindex=True)

add("/profile/", "Profile — SP Exam", "SP Exam প্রোফাইল পেজ — পূর্ণ সংস্করণে এখানে আপনার পরীক্ষার ইতিহাস, স্কোর ও সেটিংস থাকবে। এই স্ট্যাটিক সংস্করণে প্রোফাইল ডেমো।", KW, """
<p class="breadcrumb">হোম / প্রোফাইল</p>
<h1>প্রোফাইল</h1>
<div class="notice blue"><strong>ডেমো পেজ:</strong> এই স্ট্যাটিক সংস্করণে কোনো লগইন বা ব্যাকএন্ড নেই, তাই এখানে আসল কোনো ব্যবহারকারীর তথ্য দেখানো হয় না। পূর্ণ সংস্করণে লগইন করার পর এখানে আপনার নাম, পরীক্ষার ইতিহাস, স্কোর ও সেটিংস থাকবে।</div>
<h2>প্রোফাইলে যা থাকবে</h2>
<ul><li>দেওয়া পরীক্ষার তালিকা ও স্কোর</li><li>সেরা স্কোর ও অগ্রগতি</li><li>সেটিংস — নাম, পাসওয়ার্ড পরিবর্তন, নোটিফিকেশন</li></ul>
<p><a class="btn" href="/login/">লগইন করুন</a> <a class="btn orange" href="/exam-portal/">পরীক্ষা দিন</a></p>
""", noindex=True)

add("/contact/", "Contact SP Exam — যোগাযোগ",
 "SP Exam-এর সঙ্গে যোগাযোগ করুন — প্রশ্ন, পরামর্শ বা সমস্যার কথা জানান। ডেভেলপার: SP Siam Ahmed, Nlith Agency।", KW, """
<p class="breadcrumb">হোম / যোগাযোগ</p>
<h1>যোগাযোগ</h1>
<p>SP Exam সম্পর্কে কোনো প্রশ্ন, পরামর্শ বা সমস্যা থাকলে নিচের ফর্মটি পূরণ করুন। এই স্ট্যাটিক সাইটে ফর্মটি ডেমো — জমা দিলে কোথাও বার্তা যায় না। সরাসরি যোগাযোগের জন্য ডেভেলপার পেজ দেখুন।</p>
<form onsubmit="alert('ডেমো ফর্ম — বার্তা পাঠানো হয়নি।');return false;"><div class="field">
<label for="cname">নাম</label><input id="cname" type="text" required>
<label for="cemail">ইমেইল</label><input id="cemail" type="email" required>
<label for="cmsg">বার্তা</label><textarea id="cmsg" rows="5" required></textarea>
<br><button class="btn" type="submit">পাঠান (ডেমো)</button></div></form>
<p>ডেভেলপার: <a href="/developer/">SP Siam Ahmed</a> — Full Stack Web Developer, CEO Nlith Agency।</p>
""")

add("/developer/", "Developer — SP Siam Ahmed, Full Stack Web Developer, CEO Nlith Agency | SP Exam",
 "SP Exam-এর ডেভেলপার: SP Siam Ahmed — Full Stack Web Developer, CEO Nlith Agency। Nlith Agency-র প্রজেক্ট।", KW, """
<p class="breadcrumb">হোম / ডেভেলপার</p>
<h1>ডেভেলপার</h1>
<div class="card"><h2 style="margin-top:0">SP Siam Ahmed</h2>
<p><strong>Full Stack Web Developer</strong><br>CEO, Nlith Agency</p>
<p>SP Exam তৈরি করেছেন SP Siam Ahmed (Md Siam)। তিনি Nlith Agency-র প্রতিষ্ঠাতা ও CEO এবং SP Exam, SP Books, SP Academy, SP Calculator, SP Calendar, SP Intelligence, SP TopUp-সহ একাধিক ওয়েব প্রজেক্টের ডেভেলপার।</p>
<p>এই সাইটটি <a href="https://nlith-agency.netlify.app/">Nlith Agency</a>-র একটি প্রজেক্ট।</p>
<p><a class="btn" href="https://nlith-agency.netlify.app/">Nlith Agency দেখুন →</a></p></div>
<h2>অন্যান্য প্রজেক্ট</h2>
<ul><li>SP Books — Online Book Marketplace</li><li>SP Academy — Online Learning Platform</li><li>SP Calculator — All-in-One Calculator</li><li>SP Calendar — Bangla, English &amp; Hijri Calendar</li><li>SP Intelligence — News &amp; Information Platform</li><li>SP TopUp — Gaming Top-up Platform</li></ul>
""")

add("/privacy/", "Privacy Policy — SP Exam গোপনীয়তা নীতি",
 "SP Exam গোপনীয়তা নীতি — এই স্ট্যাটিক সাইটে কোনো ব্যক্তিগত তথ্য সংগ্রহ বা সংরক্ষণ করা হয় না।", KW, """
<p class="breadcrumb">হোম / গোপনীয়তা নীতি</p>
<h1>গোপনীয়তা নীতি</h1>
<p>এই স্ট্যাটিক ওয়েবসাইটে কোনো ব্যক্তিগত তথ্য সংগ্রহ, সংরক্ষণ বা তৃতীয় পক্ষের সঙ্গে শেয়ার করা হয় না।</p>
<ul><li>লগইন, রেজিস্টার ও যোগাযোগ ফর্মগুলো ডেমো মাত্র — জমা দিলে তথ্য কোথাও যায় না।</li><li>অনুশীলন পরীক্ষার উত্তর শুধু আপনার ব্রাউজারের localStorage-এ থাকে, সার্ভারে পাঠানো হয় না।</li><li>এই সাইটে কোনো ট্র্যাকিং কুকি বা বিজ্ঞাপন ট্র্যাকার ব্যবহার করা হয় না।</li></ul>
<p>পূর্ণ সংস্করণে অ্যাকাউন্ট তথ্য সংগ্রহ করা হলে এই নীতি আপডেট করা হবে।</p>
""")

add("/terms/", "Terms of Use — SP Exam শর্তাবলি",
 "SP Exam ব্যবহারের শর্তাবলি — অনুশীলন পরীক্ষা, ডেমো ফর্ম ও কনটেন্ট ব্যবহারের নিয়ম।", KW, """
<p class="breadcrumb">হোম / শর্তাবলি</p>
<h1>ব্যবহারের শর্তাবলি</h1>
<ul><li>SP Exam-এর প্রশ্ন ও কনটেন্ট শুধু ব্যক্তিগত পড়াশোনার জন্য ব্যবহার করা যাবে।</li><li>প্রশ্ন কপি করে অন্য কোথাও প্রকাশ করা যাবে না।</li><li>অনুশীলন পরীক্ষার ফল শুধু নিজের প্রস্তুতি যাচাইয়ের জন্য; এটি কোনো অফিসিয়াল সার্টিফিকেট নয়।</li><li>এই স্ট্যাটিক সংস্করণের লগইন/রেজিস্টার ফর্ম ডেমো — এতে কোনো আসল অ্যাকাউন্ট তৈরি হয় না।</li></ul>
<p>শর্ত পরিবর্তন হলে এই পেজে জানানো হবে।</p>
""")

# ---------------------------------------------------------------- build
def main():
    for p in PAGES:
        path = p["path"].strip("/")
        d = os.path.join(ROOT, path) if path else ROOT
        os.makedirs(d, exist_ok=True)
        with open(os.path.join(d, "index.html"), "w", encoding="utf-8") as f:
            f.write(render(p, p["body"]))
    # sitemap (public pages only — noindex pages excluded)
    urls = [p for p in PAGES if not p.get("noindex")]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for p in urls:
        sm.append(f'  <url><loc>{BASE}{p["path"]}</loc><changefreq>weekly</changefreq><priority>{"1.0" if p["path"]=="/" else "0.8"}</priority></url>')
    sm.append('</urlset>')
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(sm) + "\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8") as f:
        f.write(f"User-agent: *\nAllow: /\nDisallow: /login/\nDisallow: /register/\nDisallow: /profile/\nSitemap: {BASE}/sitemap.xml\n")
    print(f"Built {len(PAGES)} pages, {len(urls)} in sitemap")
    for p in PAGES:
        print(" ", p["path"], "—", p["title"][:70])

if __name__ == "__main__":
    main()
