# -*- coding: utf-8 -*-
"""Vérifie les 50 codes : numérotation, renvois internes, renvois entre codes, clauses de maintien, registre des choix. Usage : python outils/verifier.py"""
import json, pathlib, re, sys
R = pathlib.Path(__file__).resolve().parent.parent
C = {f.stem: json.loads(f.read_text(encoding="utf-8")) for f in sorted((R / "donnees/codes").glob("*.json"))}
CH = json.loads((R / "donnees/choix.json").read_text(encoding="utf-8")); POS = {p["id"] for p in json.loads((R / "donnees/positions.json").read_text(encoding="utf-8"))}
NOMS = {"assurances": "assurances", "action sociale et des familles": "casf", "civil": "civil", "commerce": "commerce", "monétaire et financier": "comofi",
 "consommation": "conso", "postes et des communications électroniques": "cpce", "relations entre le public et l'administration": "crpa", "sécurité intérieure": "csi",
 "défense": "defense", "douanes": "douanes", "éducation": "education", "électoral": "electoral", "énergie": "energie", "environnement": "environnement",
 "expropriation": "expropriation", "forestier": "forestier", "juridictions financières": "cjf", "justice administrative": "cja", "justice pénale des mineurs": "cjpm",
 "justice militaire et du service national": "justice_mil_sn", "minier": "minier", "mutualité": "mutualite", "organisation judiciaire": "coj", "patrimoine": "patrimoine",
 "pénal": "penal", "pénitentiaire": "penitentiaire", "procédure civile": "proc_civ", "procédure pénale": "proc_pen", "procédures civiles d'exécution": "proc_civ_exec",
 "propriété intellectuelle": "pi", "recherche": "recherche", "route": "route", "rural": "rural", "santé publique": "sante", "sécurité sociale": "secu", "transports": "transports",
 "travail": "travail", "voirie routière": "voirie", "commande publique": "commande_publique", "construction et de l'urbanisme": "urba_construction", "général des impôts": "cgi",
 "général des collectivités territoriales": "cgct", "général de la fonction publique": "cgfp", "général de la propriété des personnes publiques": "cg3p",
 "impositions sur les biens et services": "cibs", "pensions": "pensions", "entrée et du séjour des étrangers et du droit d'asile": "ceseda", "entrée et du séjour des étrangers": "ceseda"}
NUM = r"(?:R\.\s?)?\d+(?:er)?(?:-\d+)?"; LISTE = rf"(?:{NUM})(?:(?:\s?,\s|\set\s|\sou\s|\sà\s)(?:{NUM}))*"
_n = "|".join(sorted(map(re.escape, NOMS), key=len, reverse=True))
INTER = re.compile(rf"articles?\s(?P<l>{LISTE})(?:,\s(?:[IVX]+|\w+\salinéa|paragraphe\s\d+|\d+°),?)?\s(?:du|de\sce|des)\s[Cc]ode\s(?:unique\s)?(?:de\sla\s|de\sl'|des\s|du\s|de\s)?(?P<nom>{_n})[^,;.()«»]{{0,45}}?\sminimal")
err, nb, mots = [], 0, 0
for c, d in C.items():
    N = {"L": {a["num"] for a in d["loi"]}, "R": {a["num"] for a in d["reglement"]}}
    for p, k in (("L", "loi"), ("R", "reglement")):
        if [a["num"] for a in d[k]] != list(range(1, len(d[k]) + 1)): err.append(f"{c} {p} : numérotation discontinue")
        for a in d[k]:
            w = f"{c} {p}{a['num']}"; mots += len(a["texte"].split())
            if len(a["texte"]) < 20 or not a["titre"].strip(): err.append(w + " : vide")
            for m in re.finditer(r"\bR\.\s?(\d+)(?![\d-])", a["texte"]):
                if p == "R" and int(m[1]) not in N["R"]: err.append(f"{w} : renvoi à R. {m[1]}")
            for m in INTER.finditer(a["texte"]):
                for r, n in re.findall(r"(R\.\s?)?(\d+)", m["l"]):
                    nb += 1; o = C[NOMS[m["nom"]]]["reglement" if r else "loi"]
                    if not 1 <= int(n) <= len(o): err.append(f"{w} : renvoi à l'article {r}{n} de {NOMS[m['nom']]}")
# renvois montants : un article cité comme « maintenant » d'anciens textes doit encore en maintenir
TX = {(c, p, a["num"]): a["texte"].replace("’", "'") for c, d in C.items() for p, k in (("L", "loi"), ("R", "reglement")) for a in d[k]}
GARDE = re.compile(r"demeure|maint[ie]|maintenu|antérieur|abrog|reste(?:nt)?\s|ne cesse", re.I)
CODE = re.compile(rf"^,?\s(?:du|de\sce)\s[Cc]ode\s(?:de\sla\s|de\sl'|des\s|du\s|de\s)?(?P<nom>{_n})[^,;.()«»]{{0,45}}?\sminimal")
VERS = re.compile(rf"\bque\s(?:l'article|ses\sarticles|les\sarticles)\s(?P<a>{LISTE})(?P<s>[^.;:]{{0,60}}?)\smaintien(?:t|nent)|mainten\w+(?:\sen\svigueur)?\s(?:par|à)\sl'article\s(?P<b>\d+)(?P<t>.{{0,110}})")
for (c, p, n), t in TX.items():
    for m in VERS.finditer(t):
        s = m["s"] if m["a"] else m["t"]; x = CODE.match(s)
        if m["a"] and "antérieur" in s: continue
        for q in re.findall(r"\d+", re.sub(r"R\.\s?\d+", "", m["a"] or m["b"])):
            v = (NOMS[x["nom"]] if x else c, "L", int(q))
            if v not in TX or not GARDE.search(TX[v]): err.append(f"{c} {p}{n} : l'article {q} de {v[0]} ne maintient aucun ancien texte")
# phrases cassées : un ajout inséré au milieu d'une phrase laisse un point suivi d'une minuscule ou une double ponctuation
CASSE = re.compile(r"[a-zà-ÿœ»)]{2}\. (?=[a-zà-ÿœ]{2}|à )|,\s*;|[a-zà-ÿ]{2}\.[A-ZÀÉ][a-zà-ÿ]|; (?=(?:La|Le|Les|Un|Une|Il|Elle|Cette|Toute?) [a-zà-ÿ])|\.\s*[,;]|[,;:]\s*\.|,\s*,|;\s*;|\.\.")
for (c, p, n), t in TX.items():
    for m in CASSE.finditer(t.replace("(R., D. et A.)", "")): err.append(f"{c} {p}{n} : phrase cassée « {t.replace('(R., D. et A.)', '')[max(0, m.start() - 40):m.end() + 40]} »")
ids = set()
for r in CH:
    if (r["id"], r["code"]) in ids: err.append("choix en double " + r["id"])
    ids.add((r["id"], r["code"]))
    for a in r["articles"]:
        if int(a[1:]) > len(C[r["code"]]["reglement" if a[0] == "R" else "loi"]): err.append(f"choix {r['id']} : {a} inexistant")
    for p in re.findall(r"[A-N]\d+", r["position"]):
        if p not in POS: err.append(f"choix {r['id']} : position {p} inconnue")
L, G = sum(len(d["loi"]) for d in C.values()), sum(len(d["reglement"]) for d in C.values())
print(f"{len(C)} codes, {L} articles de loi, {G} articles réglementaires, {mots} mots, {nb} renvois entre codes, {len(CH)} choix, {len(err)} erreurs", *err, sep="\n  ")
sys.exit(bool(err))
