#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Registre public scelle — moteur de rejou trimestriel.

Pour chaque entree dont la date_rejou est atteinte :
  1. constate les donnees publiees (lien_donnees) ;
  2. si un script de controle est joint (scripts/<id>.py), l'execute
     et consigne sa sortie comme verdict ;
  3. sinon, consigne un constat date.

Doctrine « conditions de mort longues » : un dormeur RESTE EN FILE
(statut « dort ») tant qu'aucun verdict tranchant n'est atteint.
Seules deux issues sortent une entree de la file :
  - un verdict tranchant du script de controle (« morte » /
    « confirmée ») ;
  - l'echeance declaree dans conditions_mort (« ... d'ici AAAA-MM »)
    depassee sans donnees publiées : l'entree meurt dormeuse.
Chaque rejou sans verdict tranchant ajoute un constat date dans le
champ « constats » de l'entree — les dormeurs sont publies au meme
titre que les confirmées. Stdlib seulement, MIT.

Usage : python moteur/rejouer.py [YYYY-MM-DD]
"""
import datetime
import json
import re
import subprocess
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER = RACINE / "REGISTRE.jsonl"
SCRIPTS = RACINE / "scripts"

MOTS_TRANCHANTS = {"morte": "morte",
                   "confirmée": "confirmée", "confirmee": "confirmée"}


def echeance_mort(ligne):
    """Extrait l'echeance « d'ici AAAA-MM » des conditions de mort.

    Retourne un datetime.date (fin du mois) ou None si la condition
    de mort n'est pas une echeance datée exploitable par le moteur.
    """
    m = re.search(r"d'ici\s+(\d{4})-(\d{2})", ligne.get("conditions_mort")
                                                  or "")
    if not m:
        return None
    annee, mois = int(m.group(1)), int(m.group(2))
    if mois == 12:
        return datetime.date(annee, 12, 31)
    return datetime.date(annee, mois + 1, 1) - datetime.timedelta(days=1)


def _statut_tranchant(sortie):
    """Premier mot de la sortie de script s'il tranche le verdict."""
    premier = (sortie.split() or [""])[0].lower().rstrip(" :;,.")
    return MOTS_TRANCHANTS.get(premier)


def main(date_ref=None, fichier=None):
    date_ref = (datetime.date.fromisoformat(date_ref)
                if date_ref else datetime.date.today())
    fichier = Path(fichier) if fichier else FICHIER
    lignes = [json.loads(l)
              for l in fichier.read_text(encoding="utf-8").splitlines()
              if l.strip()]
    modifie = False
    for ligne in lignes:
        if ligne["statut"] != "dort":
            continue
        d = datetime.date.fromisoformat(ligne["date_rejou"])
        if d > date_ref:
            continue
        script = SCRIPTS / f"{ligne['id']}.py"
        constats = ligne.setdefault("constats", [])
        if ligne["lien_donnees"] is None:
            constats.append({
                "date": date_ref.isoformat(),
                "constat": ("aucune donnée publiée au rejou — "
                            "conditions de mort non testables"),
            })
            mort = echeance_mort(ligne)
            if mort is not None and date_ref > mort:
                ligne["verdict"] = ("morte : échéance des conditions "
                                    "de mort dépassée "
                                    f"({mort.isoformat()}) sans "
                                    "données publiées")
                ligne["statut"] = "morte"
            # sinon : le dormeur RESTE EN FILE (statut « dort »),
            # conformément aux conditions de mort longues.
        elif script.exists():
            r = subprocess.run([sys.executable, str(script),
                                ligne["lien_donnees"]],
                               capture_output=True, text=True,
                               timeout=300)
            sortie = (r.stdout.strip()
                      or f"script sortie {r.returncode}")
            tranchant = _statut_tranchant(sortie)
            if tranchant:
                ligne["verdict"] = sortie
                ligne["statut"] = tranchant
            else:
                constats.append({"date": date_ref.isoformat(),
                                 "constat": sortie})
                # verdict non tranchant : l'entrée reste en file.
        else:
            constats.append({
                "date": date_ref.isoformat(),
                "constat": ("constatation manuelle (aucun script "
                            "joint) — l'entrée reste en file"),
            })
        modifie = True
        print(f"{ligne['id']} → {ligne['statut']} : "
              f"{ligne.get('verdict') or constats[-1]['constat']}")
    if modifie:
        fichier.write_text("".join(json.dumps(l, ensure_ascii=False)
                                   + "\n" for l in lignes),
                           encoding="utf-8")
        print("REGISTRE.jsonl mis à jour — commiter pour sceller "
              "le rejou.")
    else:
        print("aucune entrée à rejouer à la date de référence.")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else None)
