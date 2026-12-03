"""Contrôle des commandes données à l'IT (règle rule:method:command-in-tested-file-and-separate-node).

    plugins\\aoi\\controle\\runtime\\python.exe tests\\test_commandes_porteur.py

Une commande vit dans deploiement\\commandes\\<nom>.txt, un fichier par commande. Le fichier est du
PowerShell 5.1, pour le poste de l'IT. Le test contrôle chaque fichier :
- 70 caractères au plus par ligne ;
- une ligne coupée finit par le caractère de suite de PowerShell (accent grave) ;
- pas de cd ni de Set-Location ; git avec -C et un chemin absolu ;
- chaque chemin absolu C:\\... existe sur le poste ;
- gh utilise le compte itmaster-aoi par GH_TOKEN (préférence compte-github-outils-ia).
Les tests aval donnent au contrôle des commandes fausses : il doit les refuser.
Bibliothèque standard seulement.
"""
import re
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
COMMANDES = RACINE / "deploiement" / "commandes"
LARGEUR = 70
CHEMIN = re.compile(r"[A-Za-z]:\\[^\s\"'`]*")
resultats = []


def verifier(nom, condition, detail=""):
    resultats.append((nom, bool(condition)))
    print(f"{'OK   ' if condition else 'ÉCHEC'} {nom}" + (f" : {detail}" if detail and not condition else ""))


def instructions(texte):
    """Lignes de code, sans commentaires ni lignes vides, avec les suites réunies."""
    blocs, courant = [], ""
    for ligne in texte.splitlines():
        if not ligne.strip() or ligne.lstrip().startswith("#"):
            if courant:
                blocs.append(courant)
                courant = ""
            continue
        if ligne.rstrip().endswith("`"):
            courant += ligne.rstrip()[:-1].strip() + " "
        else:
            blocs.append(courant + ligne.strip())
            courant = ""
    if courant:
        blocs.append(courant)
    return blocs


def defauts(texte, existe=lambda p: Path(p).exists()):
    """Liste des défauts d'un fichier de commande. Vide : la commande est bonne."""
    d = []
    lignes = texte.splitlines()
    if not any(l.startswith("#") for l in lignes[:3]):
        d.append("pas d'en-tête : machine et rôle de la commande")
    for n, l in enumerate(lignes, 1):
        if len(l) > LARGEUR:
            d.append(f"ligne {n} : {len(l)} caractères")
        if l.rstrip() != l:
            d.append(f"ligne {n} : espace en fin de ligne (casse la suite `)")
    code = instructions(texte)
    if not code:
        d.append("aucune instruction")
    for i in code:
        mots = i.split()
        if mots and mots[0].startswith("-"):
            d.append(f"option seule, suite ` oubliée : {i[:40]}")
        if mots and mots[0].lower() in ("cd", "set-location", "pushd", "sl"):
            d.append(f"cd interdit : {i[:40]}")
        if mots and mots[0] == "git" and (len(mots) < 3 or mots[1] != "-C"):
            d.append(f"git sans -C : {i[:40]}")
        if mots and mots[0] == "gh" and not any("GH_TOKEN" in j and "itmaster-aoi" in j for j in code):
            d.append("gh sans GH_TOKEN du compte itmaster-aoi")
        for p in CHEMIN.findall(i):
            if not existe(p):
                d.append(f"chemin absent : {p}")
    return d


def test_fichiers():
    fichiers = sorted(COMMANDES.glob("*.txt"))
    verifier("commandes : dossier deploiement\\commandes non vide", fichiers, str(COMMANDES))
    for f in fichiers:
        texte = f.read_text(encoding="utf-8")
        d = defauts(texte)
        verifier(f"commande {f.stem} : conforme", not d, "; ".join(d))


def test_aval():
    """Le contrôle refuse des commandes fausses (failing last)."""
    tete = "# Poste IT, PowerShell 5.1\n"
    oui = lambda p: True
    cas = {
        "ligne de 71 caractères": tete + "git -C C:\\x log " + "a" * 55,
        "suite oubliée : la ligne suivante devient une commande":
            tete + "$env:GH_TOKEN = gh auth token -u itmaster-aoi\ngh pr create\n  -B main",
        "cd": tete + "cd C:\\x",
        "Set-Location": tete + "Set-Location C:\\x",
        "git sans -C": tete + "git push origin main",
        "gh sans GH_TOKEN": tete + "gh pr view 1",
        "espace après la suite": tete + "git -C C:\\x ` \n  log",
        "sans en-tête": "git -C C:\\x log",
        "vide": tete,
    }
    for nom, texte in cas.items():
        verifier(f"aval : refuse « {nom} »", defauts(texte, oui), texte)
    verifier("aval : refuse un chemin absent",
             defauts(tete + "git -C C:\\nexiste\\pas log", lambda p: False))
    bon = tete + "$env:GH_TOKEN = gh auth token -u itmaster-aoi\ngh pr view 1 `\n  -R itmaster-aoi/outils-ia"
    verifier("aval : accepte une commande juste", not defauts(bon, oui), "; ".join(defauts(bon, oui)))


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    test_aval()
    test_fichiers()
    echecs = [n for n, ok in resultats if not ok]
    print(f"\n{len(resultats) - len(echecs)} réussis, {len(echecs)} en échec")
    sys.exit(1 if echecs else 0)
