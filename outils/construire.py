# -*- coding: utf-8 -*-
"""Construit docs/ (site), codes/ (Markdown) et, avec --pdf, le PDF, à partir de donnees/. Usage : python outils/construire.py [--pdf]"""
import collections, html, json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent; P = R / "outils/pages"; O = R / "docs"
DEPOT = "https://github.com/anonyme2704/50-codes-pour-la-france"; DATE_POS = "22 décembre 2026"
lire = lambda f: json.loads((R / "donnees" / f).read_text(encoding="utf-8"))  # noqa: E731
def ecrire(p, s): p.parent.mkdir(parents=True, exist_ok=True); p.write_text(s, encoding="utf-8", newline="\n")
js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
codes = [json.loads(f.read_text(encoding="utf-8")) for f in (R / "donnees/codes").glob("*.json")]
codes.sort(key=lambda c: re.sub(r"[éè]", "e", c["titre"].lower())); choix, pos, conc = lire("choix.json"), lire("positions.json"), lire("concordance.json")
# degré de contrôle de chaque code : 2 = comparé en entier à l'ancien code ; 1 = ébauche testée sur de vraies décisions ; 0 = ébauche
COMPARES = "penal proc_pen crpa travail civil conso secu sante cgi route urba_construction casf education cgct environnement commerce csi ceseda cgfp assurances electoral transports comofi proc_civ rural energie activites cg3p cibs cja cjf cjpm cloture coj commande_publique cpce defense douanes expropriation forestier justice_mil_sn minier mutualite patrimoine penitentiaire pensions pi proc_civ_exec recherche voirie".split(); TESTES = "".split()
assert {c["code"] for c in codes} >= {*COMPARES, *TESTES}
for c in codes: c["etat"] = 2 if c["code"] in COMPARES else int(c["code"] in TESTES)
ETATS = ["Ébauche. Ce code n'a été ni comparé article par article à l'ancien droit, ni testé sur des décisions de justice. Des erreurs et des oublis sont probables.",
 "Ébauche. Ce code a été testé sur vingt décisions de justice, mais n'a pas été comparé article par article à l'ancien droit. Des erreurs et des oublis sont probables.",
 "Partie législative comparée article par article à l'ancien code, par une intelligence artificielle, puis corrigée. Aucun juriste ne l'a relue : des erreurs peuvent subsister. La partie réglementaire reste une ébauche."]
LAT = "QUATERDECIES|QUINDECIES|SEXDECIES|SEPTDECIES|OCTODECIES|NOVODECIES|DUODECIES|TERDECIES|UNDECIES|QUINQUIES|SEPTIES|DECIES|SEXIES|OCTIES|NONIES|VICIES|QUATER|TER|BIS"
def lis(n):
    m = re.match(r"^(LO|L|R|D|A)(?=\d)", n); p = m[1] if m else ""
    r = re.sub(LAT, lambda x: " " + x[0].lower() + " ", n[len(p):]); return (p + ". " if p else "") + re.sub(r"\s+", " ", re.sub(r"(?<=\d)([A-Z])", r" \1", r)).strip()
A = {c: v.split(" ") for c, v in conc["arts"].items()}; anciens = {}
for c, _, arts, _ in conc["codes"]:
    anciens[c] = {}
    for n, pl, _, _ in arts:
        g = collections.OrderedDict()
        for o, i, j in pl: g.setdefault(o, []).append(lis(A[o][i]) + ("" if i == j else " à " + lis(A[o][j])))
        if g: anciens[c][n] = " ; ".join(f"{conc['noms'][o]} : {', '.join(v)}" for o, v in g.items())
ecrire(O / "data/index.js", "const CODES={};const INDEX=" + js({"codes": [{"code": c["code"], "titre": c["titre"], "etat": c["etat"], "titres": [a["titre"] for a in c["loi"]]} for c in codes]}) + ";\n")
ecrire(O / "data/choix.js", "const CHOIX=" + js(choix) + ";\n"); ecrire(O / "data/concordance.js", "const CONC=" + js(conc) + ";\n")
for c in codes:
    ecrire(O / f"data/{c['code']}.js", f"CODES[{js(c['code'])}]=" + js({**{k: c[k] for k in ("titre", "loi", "reglement")}, "anciens": anciens[c["code"]]}) + ";\n")
    m = [f"# {c['titre']}\n", "> Proposition citoyenne indépendante, sans valeur juridique. Voir le [README](../README.md).\n>\n> " + ETATS[c["etat"]] + "\n"]
    for k, t, p in (("loi", "Partie législative", ""), ("reglement", "Partie réglementaire", "R. ")):
        m.append(f"\n## {t}\n"); v = None
        for a in c[k]:
            if a["livre"] != v: v = a["livre"]; m.append(f"\n### {v}\n")
            m.append(f"\n**Article {p}{a['num']}. {a['titre']}**\n\n{re.sub(chr(10) + '+', chr(10) * 2, a['texte'])}\n")
    ecrire(R / f"codes/{c['code']}.md", "\n".join(m))
e = html.escape; dom = collections.OrderedDict((d, []) for d in ("État, collectivités et sécurité", "Droit civil, droit pénal et justice", "Impôts, santé et protection sociale", "Travail et entreprises", "École, culture et recherche", "Logement et transports", "Environnement, énergie et agriculture"))
for c in codes: dom[c["domaine"]].append(c)
fr = lambda n: f"{n:,}".replace(",", " ")  # noqa: E731
b = conc["bilan"]; tot = b["total"]; pc = lambda *k: f"{100 * sum(b.get(x, 0) for x in k) / tot:.0f} %"  # noqa: E731
FORCE = {"O": "officielle", "P": "presse", "A": "à vérifier"}; th = collections.OrderedDict()
for p in pos: th.setdefault(p["theme"], []).append(p)
val = {"ETATS": js(ETATS), "N_COMPARES": str(len(COMPARES)), "N_EBAUCHES": str(50 - len(COMPARES)), "N_TESTES": str(len(TESTES)), "DEPOT": DEPOT, "DATE_POS": DATE_POS, "NLOI": fr(tot), "NL": fr(sum(len(c["loi"]) for c in codes)), "NR": fr(sum(len(c["reglement"]) for c in codes)),
 "N_aligne": str(sum(r["type"] == "aligne" for r in choix)), "N_option": str(sum(bool(r["option"]) and r["type"] not in ("annexe", "presse", "budget") for r in choix)),
 "P_repris": pc("repris"), "P_maint": pc("MAINTENU"), "P_abr": pc("ABROGE"),
 "LISTE": "".join(f"<h2>{e(d)}</h2><ul class=\"liste\">" + "".join(f"<li><a href=\"code.html?c={c['code']}\">{e(c['titre'])}</a> <span>{len(c['loi']) + len(c['reglement'])} articles</span> <span class=\"b etat{c['etat']}\">{('Ébauche', 'Ébauche testée', 'Comparé')[c['etat']]}</span></li>" for c in l) + "</ul>" for d, l in dom.items()),
 "POSITIONS": "".join(f"<h2>{e(t)}</h2>" + "".join(f"<div class=\"fiche\" id=\"{p['id']}\"><p><strong>{p['id']}</strong> {e(p['texte'])}</p><p class=\"doux petit\">" + (f"Source : {', '.join(FORCE[x] for x in re.findall('[OPA]', p['source']))}{', Livre noir' if p['livre_noir'] else ''}." if p["source"] else "Source non précisée.") + "</p></div>" for p in l) for t, l in th.items())}
PAGES = [("index", "50 codes pour la France", "Codes"), ("choix", "Registre des choix", "Choix"), ("positions", "Positions relevées", "Positions"), ("annexe", "Annexe", "Annexe"), ("concordance", "Table de concordance", "Concordance"), ("code", "Code", None)]
for n, t, _ in PAGES:
    nav = "".join(f"<a href=\"{x}.html\"{' class=ici' if x == n else ''}>{l}</a>" for x, _, l in PAGES if l)
    s = (P / f"{n}.html").read_text(encoding="utf-8"); corps, sc = (s.split("<script", 1) + [""])[:2]
    s = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{t if n == 'index' else t + ' | 50 codes pour la France'}</title><meta name="description" content="Proposition citoyenne indépendante : le droit français réécrit en 50 codes lisibles."><link rel="stylesheet" href="style.css"></head>
<body><nav class="haut"><div class="w"><b><a href="index.html">50 codes pour la France</a></b>{nav}<a href="{DEPOT}">GitHub</a></div></nav>
<main class="w">
{corps}</main>
<footer><div class="w">Contribution citoyenne indépendante, sans valeur juridique. Ni David Lisnard ni Nouvelle Énergie ne l'ont demandée ou approuvée. Textes rédigés avec une intelligence artificielle. Licence MIT.</div></footer>
{'<script' + sc if sc else ''}</body></html>
"""
    for k, v in val.items(): s = s.replace(f"@@{k}@@", v)
    assert "@@" not in s, n; ecrire(O / f"{n}.html", s)
for f in ("style.css", "commun.js"): ecrire(O / f, (P / f).read_text(encoding="utf-8"))
ecrire(O / ".nojekyll", "")
if "--pdf" in sys.argv:
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.styles import ParagraphStyle as S
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    from reportlab.platypus import BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer
    from reportlab.platypus.tableofcontents import TableOfContents
    try:
        for a, f in (("S", "georgia.ttf"), ("SB", "georgiab.ttf")): pdfmetrics.registerFont(TTFont(a, "C:/Windows/Fonts/" + f))
        N, G = "S", "SB"
    except Exception: N, G = "Times-Roman", "Times-Bold"
    h1, h2, h3 = S("h1", fontName=G, fontSize=19, leading=23, spaceAfter=14), S("h2", fontName=G, fontSize=12, leading=15, spaceBefore=14, spaceAfter=5, keepWithNext=1), S("h3", fontName=G, fontSize=9.5, leading=12, spaceBefore=8, spaceAfter=2, keepWithNext=1)
    tx, pt = S("tx", fontName=N, fontSize=9, leading=12.2, spaceAfter=3), S("pt", fontName=N, fontSize=10.5, leading=15, spaceAfter=9)
    class Doc(BaseDocTemplate):
        def afterFlowable(self, f):
            if getattr(f, "style", None) is h1 and hasattr(f, "cle"):
                self.canv.bookmarkPage(f.cle); self.canv.addOutlineEntry(f.getPlainText(), f.cle, 0); self.notify("TOCEntry", (0, f.getPlainText(), self.page, f.cle))
    def pied(cv, d): cv.setFont(N, 7.5); cv.drawString(56, 28, "50 codes pour la France. Contribution citoyenne indépendante, sans valeur juridique."); cv.drawRightString(A4[0] - 56, 28, str(d.page))
    doc = Doc(str(O / "50-codes-pour-la-france.pdf"), pagesize=A4, title="50 codes pour la France", author="Contribution citoyenne indépendante", creator="outils/construire.py")
    doc.addPageTemplates(PageTemplate(frames=[Frame(56, 48, A4[0] - 112, A4[1] - 100)], onPage=pied))
    toc = TableOfContents(); toc.levelStyles = [S("toc", fontName=N, fontSize=9.5, leading=13.5)]
    F = [Spacer(1, 150), Paragraph("50 codes pour la France", S("x", fontName=G, fontSize=30, leading=36, spaceAfter=18)),
         Paragraph(f"{val['NL']} articles de loi et {val['NR']} articles réglementaires.", pt),
         Paragraph(f"Contribution citoyenne indépendante. Les choix politiques suivent les positions publiques de David Lisnard, relevées au {DATE_POS}. Ni David Lisnard ni Nouvelle Énergie n'ont demandé, relu ou approuvé ce travail.", pt),
         Paragraph("Textes rédigés avec une intelligence artificielle, sans relecture par un juriste. Ils ne valent pas conseil juridique. Une partie de l'ancien droit reste applicable par renvoi : la table de concordance du site dit ce que devient chaque ancien article de loi.", pt),
         Paragraph("Seuls le Code pénal, le Code de procédure pénale, le Code des relations entre le public et l'administration, le Code du travail, le Code civil, le Code de la consommation, le Code de la sécurité sociale, le Code de la santé publique, le Code général des impôts, le Code de la route, le Code de l'urbanisme et de la construction, le Code de l'action sociale et des familles, le Code de l'éducation, le Code général des collectivités territoriales, le Code de l'environnement, le Code de commerce, le Code de la sécurité intérieure, le Code de l'entrée et du séjour des étrangers et du droit d'asile, le Code général de la fonction publique, le Code des assurances, le Code électoral, le Code des transports, le Code monétaire et financier, le Code de procédure civile, le Code rural et de la pêche maritime, le Code de l'énergie, le Code des activités et le Code des communes de Nouvelle-Calédonie, des ordres nationaux et de dispositions diverses et le Code de l'organisation judiciaire et le Code de la commande publique et le Code des postes et des communications électroniques et le Code de la défense, le Code des douanes, le Code de l'expropriation, le Code forestier, le Code de la justice militaire et du service national, le Code minier, le Code de la mutualité, le Code du patrimoine, le Code pénitentiaire, le Code des pensions publiques, militaires et des marins, le Code de la propriété intellectuelle et le Code des procédures civiles d'exécution et le Code de la recherche et le Code de la voirie routière ont été comparés article par article à l'ancien droit, pour leur partie législative. Tous les codes ont été comparés.", pt), PageBreak(), Paragraph("Sommaire", h1), toc]
    for c in codes:
        F.append(PageBreak()); q = Paragraph(e(c["titre"]), h1); q.cle = c["code"]; F += [q, Paragraph(e(ETATS[c["etat"]]), pt)]
        for k, t, p in (("loi", "Partie législative", ""), ("reglement", "Partie réglementaire", "R. ")):
            F.append(Paragraph(t, S("p", fontName=G, fontSize=14, leading=18, spaceBefore=16, spaceAfter=6, keepWithNext=1))); v = None
            for a in c[k]:
                if a["livre"] != v: v = a["livre"]; F.append(Paragraph(e(v), h2))
                F.append(Paragraph(f"Article {p}{a['num']}. {e(a['titre'])}", h3)); F += [Paragraph(e(x), tx) for x in a["texte"].split("\n") if x.strip()]
    doc.multiBuild(F); print("PDF :", doc.page, "pages")
print("site construit :", len(codes), "codes")
