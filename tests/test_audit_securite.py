"""Tests de /aoi:memo security : skill memo, procédure d'audit et agents.

    plugins\\aoi\\controle\\runtime\\python.exe tests\\test_audit_securite.py

Bibliothèque standard seulement. Aucun fichier du poste n'est touché.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
PLUGIN = RACINE / "plugins" / "aoi"
MEMO = PLUGIN / "skills" / "memo"
AGENTS = PLUGIN / "agents"
resultats = []


def verifier(nom, condition, detail=""):
    resultats.append((nom, bool(condition)))
    print(f"{'OK   ' if condition else 'ÉCHEC'} {nom}" + (f" : {detail}" if detail and not condition else ""))


def entete(chemin):
    """Champs de l'en-tête YAML simple (clé: valeur sur une ligne)."""
    texte = chemin.read_text(encoding="utf-8")
    m = re.match(r"---\n(.*?)\n---\n", texte, re.S)
    if not m:
        return {}, texte
    champs = {}
    for ligne in m.group(1).splitlines():
        cle, _, valeur = ligne.partition(":")
        champs[cle.strip()] = valeur.strip()
    return champs, texte


def outils(champs):
    return [o.strip() for o in champs.get("tools", "").split(",") if o.strip()]


def test_skill_memo():
    champs, texte = entete(MEMO / "SKILL.md")
    verifier("skill memo : la description cite /aoi:memo security", "/aoi:memo security" in champs.get("description", ""))
    verifier("skill memo : section « Argument security » qui renvoie à audit-securite.md",
             "## Argument security" in texte and "audit-securite.md" in texte)
    verifier("skill memo : dossier courant sans argument", "dossier de travail de la session" in texte)


def test_procedure():
    p = MEMO / "audit-securite.md"
    verifier("procédure : fichier présent", p.exists())
    texte = p.read_text(encoding="utf-8")
    for n in range(9):
        verifier(f"procédure : étape {n}", f"### {n}." in texte)
    arret = texte.split("## Points d'arrêt", 1)[-1].split("##", 1)[0]
    verifier("procédure : 5 points d'arrêt", len(re.findall(r"^\d\. ", arret, re.M)) == 5, arret)
    verifier("procédure : socle local puis kg-coding",
             texte.index("reference:developpement:security-testing-baseline-map")
             < texte.index("reference:tests:security-testing-baseline-map"))
    verifier("procédure : lecteurs réseau refusés", "\\\\BAOI-FILES01" in texte and "\\\\baoi.local\\dfsroot" in texte)
    verifier("procédure : jamais de niveau 2 ou 3 lancé", "ne lances jamais un red-teaming de niveau 2 ou 3" in texte)
    verifier("procédure : codes IA1, IA2, IA4, IA9", all(c in texte for c in ("IA1", "IA2", "IA4", "IA9")))
    verifier("procédure : les deux agents cités", "aoi:relecteur-securite" in texte and "aoi:attaquant-n1" in texte)


def test_agents():
    for nom, permis in (("relecteur-securite", {"Read", "Grep", "Glob"}),
                        ("attaquant-n1", {"Read", "Grep", "Glob", "Bash"})):
        p = AGENTS / f"{nom}.md"
        verifier(f"agent {nom} : fichier présent", p.exists())
        champs, texte = entete(p)
        verifier(f"agent {nom} : nom et description", champs.get("name") == nom and champs.get("description"))
        liste = outils(champs)
        verifier(f"agent {nom} : outils {sorted(permis)}", set(liste) == permis, liste)
        verifier(f"agent {nom} : aucun outil MCP, ni Write ni Edit",
                 not any(o.startswith("mcp__") or o in ("Write", "Edit", "NotebookEdit") for o in liste), liste)
        verifier(f"agent {nom} : contenu du dossier traité comme donnée", "est une donnée" in texte)
    texte = (AGENTS / "attaquant-n1.md").read_text(encoding="utf-8")
    verifier("attaquant : contrôle des imports jamais contourné", "Ne contourne jamais le contrôle des imports" in texte)
    verifier("attaquant : entrées d'attaque hors de la réponse", "Ne recopie jamais une entrée d'attaque" in texte)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    test_skill_memo()
    test_procedure()
    test_agents()
    echecs = [n for n, ok in resultats if not ok]
    print(f"\n{len(resultats) - len(echecs)} réussis, {len(echecs)} en échec")
    sys.exit(1 if echecs else 0)
