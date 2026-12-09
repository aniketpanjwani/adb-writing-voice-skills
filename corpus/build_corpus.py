"""Build corpus/text/<register>/<id>.md (with YAML frontmatter) and corpus/sources.csv
from corpus/raw/<id>/. Run: python3 -I build_corpus.py <corpus_dir>"""
import csv, json, re, subprocess, sys
from pathlib import Path

CORPUS = Path(sys.argv[1])
RAW, TEXT = CORPUS / "raw", CORPUS / "text"

# authorship: solo | first-author | co-author | institutional
# voice_weight: how much this item should shape the voice (high/medium/low) -- see corpus/README.md
S = [
 # --- social: solo, first person, informal ---
 dict(id="linkedin-post-jpube-chapter", register="social", lang="en", date="2020-12-21", authorship="solo", weight="high",
      title="LinkedIn post: second PhD chapter published in the Journal of Public Economics", venue="LinkedIn",
      authors="Sílvia Garcia-Mandicó",
      url="https://www.linkedin.com/posts/silviagarciamandico_the-social-value-of-health-insurance-results-activity-6746742581712953344-jH_j",
      start=r"^\*\*Sílvia Garcia-Mandicó\*\* ·", end=r"^\d+ reactions"),
 dict(id="linkedin-post-oecd-internship", register="social", lang="en", date="2023-06-05", authorship="solo", weight="medium",
      title="LinkedIn post: internship opportunity at the OECD", venue="LinkedIn", authors="Sílvia Garcia-Mandicó",
      url="https://www.linkedin.com/posts/silviagarciamandico_tor-internship-els-activity-7071416640579530753-qIVs",
      start=r"^\*\*Sílvia Garcia-Mandicó\*\* ·", end=r"^\d+ reactions"),
 dict(id="x-sgarciamandico", register="social", lang="en", date="2020-2023", authorship="solo", weight="low",
      title="X/Twitter timeline @sgarciamandico (mostly retweets; 1 original tweet)", venue="X", authors="Sílvia Garcia-Mandicó",
      url="https://x.com/sgarciamandico"),
 # --- bio: solo, first/third person ---
 dict(id="bio-personal-site", register="bio", lang="en", date="2024", authorship="solo", weight="medium",
      title="Personal website bio", venue="sites.google.com/view/sgarciamandico", authors="Sílvia Garcia-Mandicó",
      url="https://sites.google.com/view/sgarciamandico/home", start=r"^I am an Economist", end=r"^!\[\]"),
 # --- blog / column / op-ed: co-authored, public-facing ---
 dict(id="adb-blog-digital-skills", register="blog", lang="en", date="2025-11-24", authorship="first-author", weight="high",
      title="Digital Skills Are Reshaping Jobs, and Paychecks, Across Asia and the Pacific", venue="ADB Blog (Asian Development Blog)",
      authors="Silvia Garcia Mandico; Gabriele Ciminelli",
      url="https://blogs.adb.org/blog/digital-skills-are-reshaping-jobs-and-paychecks-across-asia-and-pacific",
      start=r"^These charts illustrate", end=r"^Published:"),
 dict(id="adb-blog-lifelong-learning", register="blog", lang="en", date="2025-02-26", authorship="co-author", weight="high",
      title="Better with Age: How Lifelong Learning Can Transform the Workforce", venue="ADB Blog (Asian Development Blog)",
      authors="Aiko Kikkawa; Silvia Garcia Mandico",
      url="https://blogs.adb.org/blog/better-age-how-lifelong-learning-can-transform-workforce", start="AFTER_BYLINE", end=r"^Published:"),
 dict(id="adb-blog-long-term-care", register="blog", lang="en", date="2024-05-02", authorship="co-author", weight="medium",
      title="Asia and the Pacific's Rapidly Aging Population Needs Long-Term Care Solutions", venue="ADB Blog (Asian Development Blog)",
      authors="Minhaj Mahmud; Aiko Kikkawa; Silvia Garcia Mandico",
      url="https://blogs.adb.org/blog/asia-and-pacific-s-rapidly-aging-population-needs-long-term-care-solutions", start="AFTER_BYLINE", end=r"^Published:"),
 dict(id="eaf-digital-skills-2026", register="blog", lang="en", date="2026-11-23", authorship="co-author", weight="medium",
      title="Digital skills are no longer optional in the Asia Pacific", venue="East Asia Forum (op-ed)",
      authors="Robin Döttling; Pawel Adrjan; Yusuke Aoki; Gabriele Ciminelli; Sílvia Garcia-Mandicó",
      url="https://eastasiaforum.org/2026/11/23/digital-skills-are-no-longer-optional-in-the-asia-pacific/", start="FIRST_PROSE_AFTER:Silvia Garcia-Mandico\\]", end=r"^_[A-Z][a-z]+ .* is .*(Economist|Professor|Director|Researcher|Lecturer)"),
 dict(id="voxeu-covid-italy-1", register="blog", lang="en", date="2020-04", authorship="co-author", weight="high",
      title="COVID-19 in Italy: An analysis of death registry data", venue="VoxEU (CEPR)",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó",
      url="https://cepr.org/voxeu/columns/covid-19-italy-analysis-death-registry-data", start="FIRST_PROSE", end=r"^#*\s*References"),
 dict(id="voxeu-covid-italy-2", register="blog", lang="en", date="2020-09", authorship="co-author", weight="high",
      title="COVID-19 in Italy: An analysis of death registry data, Part II", venue="VoxEU (CEPR)",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó",
      url="https://cepr.org/voxeu/columns/covid-19-italy-analysis-death-registry-data-part-ii", start="FIRST_PROSE", end=r"^#*\s*References"),
 dict(id="nadaesgratis-covid-italia", register="blog", lang="es", date="2020", authorship="co-author", weight="medium",
      title="COVID-19 en Italia: un análisis del registro de defunciones", venue="Nada es Gratis (Spanish economics blog; guest post, posted by Sergi Jiménez)",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó",
      url="https://nadaesgratis.es/admin/covid-19-en-italia-un-analisis-del-registro-de-defunciones", start="FIRST_PROSE", end=r"^—{3,}|^por \[|^#*\s*(Referencias|References|Comentarios)"),
 # --- institutional report (OECD house style; multi-author, edited) ---
 dict(id="oecd-disability-mainstreaming-2022-exec-summary", register="institutional-report", lang="en", date="2022", authorship="first-author", weight="low",
      title="Disability, Work and Inclusion: Mainstreaming in All Policies and Practices — Executive summary", venue="OECD Publishing",
      authors="Sílvia Garcia-Mandicó; Christopher Prinz; Stefan Thewissen (contrib. Benjamin Levy)",
      url="https://www.oecd.org/en/publications/disability-work-and-inclusion_1eaa5e9c-en/full-report/component-5.html", start=r"^## Executive summary", end=r"^(#+ )?(Notes|References|Related)\b|^\[Back to top|^Share"),
 dict(id="oecd-disability-italy-2023-exec-summary", register="institutional-report", lang="en", date="2023", authorship="co-author", weight="low",
      title="Disability, Work and Inclusion in Italy: Better Assessment for Better Support — Executive summary", venue="OECD Publishing",
      authors="OECD (Garcia-Mandicó among drafters)",
      url="https://www.oecd.org/en/publications/disability-work-and-inclusion-in-italy_dc86aff8-en/full-report/component-3.html", start=r"^## Executive summary", end=r"^(#+ )?(Notes|References|Related)\b|^\[Back to top|^Share"),
 dict(id="oecd-stepping-up-2024-exec-summary", register="institutional-report", lang="en", date="2024-03-11", authorship="co-author", weight="low",
      title="Promoting Better Career Choices for Longer Working Lives: Stepping Up Not Stepping Out — Executive summary", venue="OECD Publishing",
      authors="Andrew Aitken; Sílvia Garcia-Mandicó; Morgan Williams",
      url="https://oecd.org/en/publications/promoting-better-career-choices-for-longer-working-lives_1ef9a0d0-en/full-report/component-3.html", start=r"^## Executive summary", end=r"^(#+ )?(Notes|References|Related)\b|^\[Back to top|^Share"),
 dict(id="oecd-impact-evaluation-lmp-2020", register="institutional-report", lang="en", date="2020", authorship="co-author", weight="low",
      title="Impact evaluation of labour market policies through the use of linked administrative data", venue="OECD Publishing",
      authors="OECD (Garcia-Mandicó among authors)", url="https://www.oecd.org/els/emp/Impact_evaluation_of_LMP.pdf"),
 # --- academic: papers / working papers ---
 dict(id="wb-wp9004-ghana-health-insurance", register="academic", lang="en", date="2019-09", authorship="first-author", weight="medium",
      title="The Social Value of Health Insurance: Results from Ghana (WB PRWP 9004; published J. Public Economics 2021)", venue="World Bank Policy Research Working Paper",
      authors="Sílvia Garcia-Mandicó; Arndt Reichert; Christoph Strupat", url="https://repub.eur.nl/pub/133999/Repub_133999_O-A.pdf"),
 dict(id="iza-dp11410-di-stringency", register="academic", lang="en", date="2018-03", authorship="first-author", weight="medium",
      title="Earnings Responses to Disability Benefit Cuts (IZA DP 11410; published Labour Economics 2020)", venue="IZA Discussion Paper",
      authors="Sílvia Garcia-Mandicó; Pilar García-Gómez; Anne C. Gielen; Owen O'Donnell", url="https://docs.iza.org/dp11410.pdf"),
 dict(id="fedea-dt2020-13-couples", register="academic", lang="en", date="2020", authorship="first-author", weight="medium",
      title="Spillovers in Pension Incentives and the Joint Retirement Behavior of Spanish Couples", venue="FEDEA Working Paper 2020/13",
      authors="Sílvia Garcia-Mandicó; Sergi Jiménez-Martín", url="https://documentos.fedea.net/pubs/dt/2020/dt2020-13.pdf"),
 dict(id="fedea-eee2019-38-ss-incentives", register="academic", lang="en", date="2019", authorship="co-author", weight="low",
      title="The Effects of Social Security Incentives on Retirement in Spain", venue="FEDEA Estudios sobre la Economía Española 2019/38",
      authors="Pilar García-Gómez; Sílvia Garcia-Mandicó; Sergi Jiménez-Martín; Judit Vall-Castelló", url="https://documentos.fedea.net/pubs/eee/2019/eee2019-38.pdf"),
 dict(id="medrxiv-covid-italy-death-registry", register="academic", lang="en", date="2020-05", authorship="co-author", weight="medium",
      title="COVID-19 in Italy: An Analysis of Death Registry Data (preprint; published J. Public Health 2020)", venue="medRxiv",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó", url="https://www.medrxiv.org/content/10.1101/2020.05.19.20106575v1"),
 dict(id="medrxiv-business-shutdowns", register="academic", lang="en", date="2020-10", authorship="co-author", weight="medium",
      title="Business Shutdowns and COVID-19 Mortality (preprint; published Health Economics 2022)", venue="medRxiv",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó", url="https://www.medrxiv.org/content/10.1101/2020.10.06.20207910v1"),
 dict(id="medrxiv-healthcare-congestion", register="academic", lang="en", date="2020-10", authorship="co-author", weight="medium",
      title="How Healthcare Congestion Increases COVID-19 Mortality: Evidence from Lombardy, Italy", venue="medRxiv",
      authors="Gabriele Ciminelli; Sílvia Garcia-Mandicó", url="https://www.medrxiv.org/content/10.1101/2020.10.27.20221085v1"),
 dict(id="adb-ewp799-bhutan-youth", register="academic", lang="en", date="2025-09", authorship="co-author", weight="medium",
      title="Youth, Labor Market Dynamics, and the Role of Entrepreneurship in Bhutan", venue="ADB Economics Working Paper 799",
      authors="Carlos Alberto Coca Gamito; Silvia Garcia Mandico",
      url="https://www.adb.org/sites/default/files/publication/1081686/ewp-799-youth-labor-market-entrepreneurship-bhutan.pdf"),
 dict(id="adb-ewp850-skills-that-pay", register="academic", lang="en", date="2026-06-08", authorship="co-author", weight="low",
      title="Skills That Pay: Digital Skills Demand and Wage Premia in Asia and the Pacific", venue="ADB Economics Working Paper 850",
      authors="Pawel Adrjan; Yusuke Aoki; Gabriele Ciminelli; Robin Döttling; Sílvia Garcia-Mandicó",
      url="https://www.adb.org/sites/default/files/publication/1150796/ewp-850-digital-skills-demand-wage-premia.pdf"),
]

NAV = re.compile(r"^\s*(\[|- \[|\* \[|!\[|- !\[|Skip to|Search|Subscribe|Share)")

def is_prose(line):
    return len(line) > 150 and not NAV.match(line) and not line.startswith(("|", "#"))

def slice_md(md, start, end):
    lines = md.splitlines()
    i = 0
    if start == "FIRST_PROSE":
        i = next(k for k, l in enumerate(lines) if is_prose(l))
    elif start == "AFTER_BYLINE":
        b = next(k for k, l in enumerate(lines) if l.strip() == "By")
        i = next(k for k in range(b + 1, len(lines)) if lines[k].strip() and not NAV.match(lines[k]) and not lines[k].rstrip().endswith(","))
    elif start.startswith("FIRST_PROSE_AFTER:"):
        pat = re.compile(start.split(":", 1)[1])
        b = max(k for k, l in enumerate(lines) if pat.search(l))
        i = next(k for k in range(b + 1, len(lines)) if is_prose(lines[k]))
    elif start:
        i = next(k for k, l in enumerate(lines) if re.search(start, l))
    j = len(lines)
    if end:
        j = next((k for k in range(i + 1, len(lines)) if re.search(end, lines[k])), len(lines))
    junk = re.compile(r"^(Listen to this article|_Follow the latest|Copyright ©|Twitter Widget Iframe)")
    body, seen = [], set()
    for l in lines[i:j]:
        if NAV.match(l) or junk.match(l):
            continue
        if len(l) > 80 and l in seen:  # scraped pages sometimes repeat a paragraph
            continue
        seen.add(l)
        body.append(l)
    return re.sub(r"\n{3,}", "\n\n", "\n".join(body)).strip()

def tweets_md(path):
    d = json.load(open(path))
    ts = d if isinstance(d, list) else d.get("tweets", [])
    out = []
    for t in ts:
        txt = t.get("text", "")
        kind = "RETWEET (not voice evidence)" if txt.startswith("RT @") else "ORIGINAL"
        out.append(f"- [{kind}] {t.get('createdAt')}: {txt}")
    return "\n".join(out)

def pdf_text(path):
    return subprocess.run(["pdftotext", "-enc", "UTF-8", str(path), "-"], capture_output=True, text=True, check=True).stdout

rows = []
for s in S:
    d = RAW / s["id"]
    if (d / "tweets.json").exists():
        body = tweets_md(d / "tweets.json")
    elif (d / "source.pdf").exists():
        body = pdf_text(d / "source.pdf")
    else:
        md = (d / "page.md").read_text()
        body = slice_md(md, s.get("start"), s.get("end")) if (s.get("start") or s.get("end")) else md
    out = TEXT / s["register"] / f"{s['id']}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    fm = {k: s[k] for k in ("id", "title", "authors", "venue", "date", "register", "lang", "authorship", "weight", "url")}
    fm["raw"] = f"raw/{s['id']}/"
    fm["words"] = len(body.split())
    head = "---\n" + "\n".join(f'{k}: "{str(v).replace(chr(34), chr(39))}"' if isinstance(v, str) else f"{k}: {v}" for k, v in fm.items()) + "\n---\n\n"
    out.write_text(head + body + "\n")
    rows.append(fm)
    print(f"{s['register']:22} {s['id']:50} {fm['words']:>7}w")

with open(CORPUS / "sources.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
    w.writeheader(); w.writerows(rows)
