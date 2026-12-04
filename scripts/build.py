from pathlib import Path
from html import escape
import json,re

ROOT=Path(__file__).resolve().parents[1]
D=json.loads((ROOT/'content.json').read_text(encoding='utf8'))
def e(value):return escape(str(value),quote=True)
def date(value):return e(value.replace('-present','–present').replace('-','–'))
PATHS={
 'arrow':'<path d="M7 17 17 7M7 7h10v10"/>',
 'download':'<path d="M12 3v12m-4-4 4 4 4-4M5 17v4h14v-4"/>',
 'mail':'<rect x="3" y="5" width="18" height="14" rx="2"/><path d="m3 6 9 7 9-7"/>',
 'moon':'<path d="M20 13A8 8 0 0 1 11 4a8 8 0 1 0 9 9Z"/>',
 'menu':'<path d="M4 6h16M4 12h16M4 18h16"/>',
 'search':'<circle cx="10.5" cy="10.5" r="6.5"/><path d="m16 16 5 5"/>',
 'lock':'<rect x="5" y="10" width="14" height="11" rx="2"/><path d="M8 10V7a4 4 0 0 1 8 0v3m-4 5v2"/>',
 'portfolio':'<path d="M3 20h18M5 16v-5h4v5m3 0V5h4v11m3 0V9h2v7"/>',
 'writing':'<path d="M5 3h10l4 4v14H5zM14 3v5h5M8 12h8m-8 4h6"/>',
 'risk':'<path d="m12 2 9 4v6c0 5-9 10-9 10S3 17 3 12V6zM6 12h3l2-4 3 8 2-4h2"/>',
 'network':'<circle cx="5" cy="5" r="2.5"/><circle cx="19" cy="7" r="2.5"/><circle cx="8" cy="19" r="2.5"/><circle cx="19" cy="19" r="2.5"/><path d="m7 6 9 1M6 8l2 8m3 3h5M18 10l1 6M7 7l10 10"/>',
 'clusters':'<circle cx="6" cy="6" r="3"/><circle cx="18" cy="6" r="3"/><circle cx="12" cy="18" r="3"/><path d="M9 6h6m-8 3 4 6m6-6-4 6"/>',
 'agents':'<path d="m12 3 8 5v8l-8 5-8-5V8zM4 8l8 5 8-5m-8 5v8"/><circle cx="12" cy="8" r="1"/>',
}
def icon(name,cls='icon'):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{PATHS[name]}</svg>'
def external(url,text,cls=''):
    return f'<a href="{e(url)}" target="_blank" rel="noopener noreferrer" class="{cls}">{text}</a>'
def heading(kicker,title,description=''):
    desc=f'<p>{e(description)}</p>' if description else ''
    return f'<div class="section-heading"><div><span class="section-kicker">{e(kicker)}</span><h2>{e(title)}</h2></div>{desc}</div>'

research=''.join(f'<article class="research-item"><span class="research-number">{r["number"]}</span><h3>{e(r["title"])}</h3><p>{e(r["text"])}</p><div class="research-tags">'+''.join(f'<span>{e(t)}</span>' for t in r['tags'])+'</div></article>' for r in D['research'])
education=''.join(f'<article class="timeline-item education-item"><span class="timeline-date">{date(y)}</span><h4>{e(title)}</h4><p>{e(school)}</p></article>' for y,title,school in D['education'])
appointments=''.join(f'<article class="timeline-item"><span class="timeline-date">{date(y)}</span><h4>{e(title)}</h4><p>{e(place)}</p></article>' for y,title,place in D['appointments'])
grants=[]
for y,title,agency,details in D['grants']:
    identifier=details.split(' | ')[0].removeprefix('Grant ')
    status='Completed' if 'Completed' in details else 'Ongoing'
    national=' national' if 'National Natural Science' in agency or 'Ministry of Education of China' in agency else ''
    grants.append(f'<article class="grant-item{national}"><div class="grant-date">{date(y)}</div><div><h3 class="grant-title">{e(title)}</h3><p class="grant-agency">{e(agency)}</p></div><div class="grant-meta"><span class="grant-id">{e(identifier)}</span><span class="grant-status">PI · {status}</span></div></article>')
projects=[]
for p in D['projects']:
    visibility=f'<span class="private-badge">{icon("lock")}Private</span>' if p['private'] else '<span class="private-badge">Public</span>'
    features=''.join(f'<li>{e(x)}</li>' for x in p['features'])
    tags=''.join(f'<span>{e(x)}</span>' for x in p['tags'])
    credit=f'<p class="project-credit">{external(p["credit_url"],e(p["credit"]))}</p>' if p.get('credit') else ''
    projects.append(f'''<article class="project-card" data-project data-category="{p['category']}">
<div class="project-top"><span class="project-icon">{icon(p['icon'])}</span>{visibility}</div>
<p class="project-kind">{e(p['kind'])}</p><h3>{e(p['title'])}</h3><p class="project-description">{e(p['description'])}</p>
<ul class="feature-list">{features}</ul><div class="project-tags">{tags}</div>
<div class="project-bottom"><span class="repo-name">{e(p['repo'])}</span>{external(p['url'],'GitHub '+icon('arrow','icon inline-icon'))}</div>{credit}</article>''')
pubs=[]
for i,p in enumerate(D['publications'],1):
    authors=re.sub(r'Zhang, Xiaoqi(\*)?',lambda m:'<strong>Zhang, Xiaoqi</strong>'+('<sup title="Corresponding author">*</sup>' if m[1] else ''),e(p['authors']))
    title=external(p['url'],e(p['title'])+icon('arrow','icon inline-icon')) if p['url'] else e(p['title'])
    accepted='<span class="accepted">ACCEPTED</span>' if p['accepted'] else ''
    ratings=''.join(f'<span class="rating'+(' strong' if r in ['CAS Q1','JCR Q1','ABDC A*','中文顶刊'] else '')+f'">{e(r)}</span>' for r in p['ratings'])
    journal_class=' class="zh-journal" lang="zh-CN"' if p['journal'] in ['管理世界','经济地理','经济学动态'] else ''
    pubs.append(f'''<li class="publication" id="publication-{i}" data-publication data-year="{p['year']}"><div class="publication-year">{p['year']}</div><div><h3 class="publication-title">{title}{accepted}</h3><p class="publication-authors">{authors}</p><p class="publication-venue"><cite{journal_class}>{e(p['journal'])}</cite> · {e(p['detail'])}</p><div class="rating-list">{ratings}</div></div></li>''')
years=sorted({p['year'] for p in D['publications']},reverse=True)
year_options=''.join(f'<option value="{y}">{y}</option>' for y in years)
books=''.join(f'<article class="book"><span class="item-year">{e(y)}</span><div><h4>{e(title)}</h4><p>{e(detail)} In Chinese.</p></div></article>' for y,title,detail in D['books'])
awards=''.join(f'<article class="award"><span class="item-year">{e(y)}</span><div><h4>{e(title)}</h4><p>{e(detail)}</p></div></article>' for y,title,detail in D['awards'])
courses=''.join(f'<div class="course"><span>{date(y)}</span><strong>{e(title)}</strong><span>{e(place)}</span></div>' for y,title,place in D['courses'])
refereeing=''.join(f'<li>{e(j)}</li>' for j in D['refereeing'])
schema={'@context':'https://schema.org','@type':'Person','name':D['name'],'givenName':'Xiaoqi','familyName':'Zhang','jobTitle':D['role'],'url':D['site_url'],'image':D['site_url']+'assets/portrait.jpg','email':'mailto:'+D['email'],'affiliation':{'@type':'CollegeOrUniversity','name':D['institution']},'alumniOf':[{'@type':'CollegeOrUniversity','name':'University at Buffalo, SUNY'},{'@type':'CollegeOrUniversity','name':'Capital University of Economics and Business'}],'sameAs':[D['github'],D['faculty_url']]}
html=f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Xiaoqi Zhang | Networks, Economics &amp; AI</title><meta name="description" content="Xiaoqi Zhang, Assistant Professor at Henan Polytechnic University. Research in production networks, financial systems, computational economics, data and AI.">
<meta name="theme-color" content="#f8f9f6"><link rel="canonical" href="{D['site_url']}">
<meta property="og:type" content="website"><meta property="og:title" content="Xiaoqi Zhang | Networks, Economics &amp; AI"><meta property="og:description" content="Research, publications, grants, teaching, and software projects."><meta property="og:url" content="{D['site_url']}"><meta property="og:image" content="{D['site_url']}assets/social-card.png"><meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="styles.css"><script src="script.js" defer></script><script type="application/ld+json">{json.dumps(schema,ensure_ascii=False)}</script>
</head><body><a class="skip-link" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap header-inner"><a class="brand" href="#profile" aria-label="Xiaoqi Zhang, home"><span class="brand-mark">xz</span>Xiaoqi Zhang</a>
<nav class="nav-links" id="main-navigation" aria-label="Main navigation"><a href="#research">Research</a><a href="#background">Background</a><a href="#grants">Grants</a><a href="#projects">Projects</a><a href="#publications">Publications</a><a href="#teaching">Teaching</a></nav>
<div class="header-actions"><a class="header-cv" href="assets/Xiaoqi_Zhang_CV.pdf" download="Xiaoqi_Zhang_CV.pdf">Download CV {icon('download','icon inline-icon')}</a><button class="icon-button" data-theme-toggle aria-label="Switch to dark theme" aria-pressed="false">{icon('moon')}</button><button class="icon-button menu-toggle" data-menu-toggle aria-label="Open navigation" aria-controls="main-navigation" aria-expanded="false">{icon('menu')}</button></div></div></header>
<main id="main"><section class="hero wrap" id="profile"><div class="hero-grid"><div class="hero-content"><span class="eyebrow">Mathematics · Economics · Computation</span><h1>Xiaoqi <em>Zhang.</em></h1><p class="hero-role">Assistant Professor</p><p class="hero-affiliation">School of Finance and Economics<br>Henan Polytechnic University</p><p class="hero-intro">{e(D['introduction'])}</p><p class="hero-bio">{e(D['biography'])}</p><p class="hero-collaboration">{e(D['collaboration'])}</p><div class="hero-cta"><a class="button primary" href="#publications">Selected publications {icon('arrow')}</a><a class="button" href="assets/Xiaoqi_Zhang_CV.pdf" download="Xiaoqi_Zhang_CV.pdf">Download CV {icon('download')}</a><a class="text-link" href="mailto:{D['email']}">Get in touch {icon('arrow','icon inline-icon')}</a></div></div>
<aside class="hero-photo" aria-label="Portrait and academic profile"><div class="portrait-surround"><img class="portrait" src="assets/portrait.jpg" width="295" height="365" alt="Portrait of Xiaoqi Zhang" fetchpriority="high"><div class="portrait-caption"><span class="status-dot"></span>Jiaozuo, China</div></div><div class="portrait-footnote"><strong>Ph.D. in Mathematics</strong><br>University at Buffalo, SUNY<div class="hero-note">{icon('writing')}<span>Guest Editor<br><strong>China Economic Review</strong></span></div><div class="hero-note">{icon('mail')}<a href="mailto:{D['email']}">{D['email']}</a></div></div></aside></div>
<div class="metrics" aria-label="Academic overview"><div class="metric"><strong>30+</strong><span>Journal papers</span></div><div class="metric"><strong>5</strong><span>Grants as Principal Investigator</span></div><div class="metric"><strong>{len(D['projects'])}</strong><span>Software &amp; research repositories</span></div><div class="metric"><strong>Data + AI</strong><span>Research and teaching</span></div></div></section>
<section class="section wrap" id="research">{heading('Research interests','Understanding systems through networks.','My research connects economic questions with mathematical models, network science, and computational methods.')}<div class="research-grid">{research}</div></section>
<section class="section career-section wrap" id="background">{heading('Academic background','Education & appointments.','A background in mathematics and economics, with experience in academic research and quantitative risk modeling.')}<div class="career-grid"><div><h3 class="column-heading">Education</h3>{education}<p class="education-note"><strong>Doctoral dissertation</strong><br>A Stochastic Process Model for the Distribution of Hospital Charges and Length of Stay.<br>Advisors: John Ringland and Brian Spencer.</p></div><div><h3 class="column-heading">Academic & professional appointments</h3>{appointments}</div></div></section>
<section class="section grants-section wrap" id="grants">{heading('Research support','Grants as Principal Investigator.','Five projects supported by national and provincial research funding, including NSFC and the Ministry of Education.')}<div class="grant-list">{''.join(grants)}</div></section>
<section class="section projects-section" id="projects"><div class="wrap">{heading('Research in practice','Software, skills & research projects.','Tools and computational systems connecting research, writing, and financial applications.')}<div class="project-toolbar"><div class="filters" role="group" aria-label="Filter projects by topic"><button class="filter" data-project-filter="all" aria-pressed="true">All projects</button><button class="filter" data-project-filter="finance" aria-pressed="false">Finance</button><button class="filter" data-project-filter="ai" aria-pressed="false">AI &amp; writing</button><button class="filter" data-project-filter="networks" aria-pressed="false">Network science</button></div><span class="result-count" data-project-count aria-live="polite">{len(D['projects'])} projects</span></div><div class="projects-grid">{''.join(projects)}</div><p class="projects-footnote">Private projects are presented as overviews. Repository access follows the permissions on GitHub.</p></div></section>
<section class="section wrap" id="publications">{heading('Selected publications','Papers & research contributions.','Selected work on networks, financial markets, institutions, and economic systems.')}<div class="publications-toolbar"><div class="search-box">{icon('search')}<label class="sr-only" for="publication-search">Search publications by title, author or journal</label><input type="search" id="publication-search" placeholder="Search title, author, or journal…" autocomplete="off"></div><label class="sr-only" for="publication-year">Filter publications by year</label><select class="year-select" id="publication-year"><option value="all">All years</option>{year_options}</select><span class="result-count" data-publication-count aria-live="polite">14 of 14 selected publications</span></div><ol class="publication-list">{''.join(pubs)}</ol><p class="publication-empty" data-publication-empty hidden>No publications match your search. Try a different title, journal, or year.</p><p class="publication-note">Journal labels follow the accompanying November 2026 CV. The accepted article is identified separately from published work.</p></section>
<section class="section teaching-section" id="teaching"><div class="wrap">{heading('Teaching & supervision','Data skills meet economic questions.')}<div class="teaching-intro"><div><h3>Big Data Technology<br>and Applications</h3><p>A hands-on course connecting Python-based data analysis with AI-assisted programming for finance and economics students. Students work in pairs to build a quantitative investment system, implement a strategy, and present its backtesting design and results.</p></div><div class="teaching-topics"><div class="teaching-topic"><h4>Python & data analytics</h4><p>Data acquisition, web scraping, cleaning, visualization, and statistical analysis.</p></div><div class="teaching-topic"><h4>Machine learning</h4><p>Financial data, corporate disclosures, asset-pricing factors, and predictive workflows.</p></div><div class="teaching-topic"><h4>AI-assisted research</h4><p>Large language models, prompting, retrieval-augmented generation, and agents.</p></div><div class="teaching-topic"><h4>Applied quantitative projects</h4><p>Strategy implementation, backtesting, interpretation, and reproducible presentation.</p></div></div></div><div class="course-list" aria-label="Teaching record">{courses}</div><p class="projects-footnote">I also supervise postgraduate students in quantitative and computational research.</p></div></section>
<section class="section wrap" id="books-awards">{heading('Books & recognition','Writing beyond journal articles.')}<div class="other-grid"><div><h3 class="other-heading">Books & book chapters</h3>{books}</div><div><h3 class="other-heading">Honors & awards</h3>{awards}</div></div></section>
<section class="section service-section wrap" id="service"><div class="service-inner"><div><span class="service-label">Editorial service</span><h3>Guest Editor</h3><p>China Economic Review</p></div><div><span class="service-label">Referee service</span><ul class="referee-list">{refereeing}</ul></div></div></section>
<section class="contact-section wrap" id="contact"><div class="contact-grid"><div><h2>Research enquiries & collaboration.</h2><p>{D['school']} · {D['institution']} · {D['location']}</p></div><div class="contact-links"><a class="button primary" href="mailto:{D['email']}">{icon('mail')}Email</a>{external(D['faculty_url'],'Faculty profile '+icon('arrow'),'button')}{external(D['github'],'GitHub '+icon('arrow'),'button')}</div></div></section></main>
<footer class="site-footer"><div class="wrap footer-inner"><span>© 2026 Xiaoqi Zhang · Updated {D['updated']}</span><span><a href="assets/Xiaoqi_Zhang_CV.pdf" download>Curriculum Vitae</a> · <a href="#profile">Back to top ↑</a></span></div></footer></body></html>'''
(ROOT/'index.html').write_text(html,encoding='utf8')
(ROOT/'robots.txt').write_text('User-agent: *\nAllow: /\nSitemap: '+D['site_url']+'sitemap.xml\n',encoding='utf8')
(ROOT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9"><url><loc>'+D['site_url']+'</loc><lastmod>2026-11-28</lastmod></url></urlset>',encoding='utf8')
(ROOT/'assets/favicon.svg').write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="32" fill="#172e37"/><text x="32" y="43" font-family="Georgia,serif" font-size="34" font-style="italic" text-anchor="middle" fill="#f8f9f6">xz</text></svg>',encoding='utf8')
print('Built academic homepage:',ROOT/'index.html')
