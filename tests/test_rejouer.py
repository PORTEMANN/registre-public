#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Tests du moteur de rejou — doctrine « conditions de mort longues ».

Exécution : python -m pytest tests/ -q   (ou python tests/test_rejouer.py)
"""
import json
import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RACINE / "moteur"))

import rejouer  # noqa: E402


def _ecrire_registre(tmp_path, entrees):
    f = tmp_path / "REGISTRE.jsonl"
    f.write_text("".join(json.dumps(e, ensure_ascii=False) + "\n"
                         for e in entrees),
                 encoding="utf-8")
    return f


def _lire(f):
    return [json.loads(l)
            for l in f.read_text(encoding="utf-8").splitlines()
            if l.strip()]


ENTREE_DORMEUSE = {
    "id": "REG-2026-003",
    "depot": "2026-10-25",
    "deposant": "test",
    "description": "entrée dormeuse de test",
    "hash_protocole": "0" * 64,
    "conditions_mort": "non-publication d'ici 2027-12 (dormeur)",
    "date_rejou": "2027-01-01",
    "statut": "dort",
    "verdict": None,
    "lien_donnees": None,
}


def test_dormeur_reste_en_file_au_premier_rejou(tmp_path):
    """Un dormeur sans données n'est PAS sorti de la file au 1er rejou."""
    f = _ecrire_registre(tmp_path, [dict(ENTREE_DORMEUSE)])
    rejouer.main("2027-01-01", fichier=f)
    (ligne,) = _lire(f)
    assert ligne["statut"] == "dort", ligne
    assert len(ligne["constats"]) == 1


def test_dormeur_reste_en_file_au_second_rejou(tmp_path):
    """Rejou ×2 : le dormeur est toujours présent, constats cumulés."""
    f = _ecrire_registre(tmp_path, [dict(ENTREE_DORMEUSE)])
    rejouer.main("2027-01-01", fichier=f)
    rejouer.main("2027-04-01", fichier=f)
    (ligne,) = _lire(f)
    assert ligne["statut"] == "dort", ligne
    assert ligne["verdict"] is None
    assert len(ligne["constats"]) == 2
    assert ligne["constats"][0]["date"] == "2027-01-01"
    assert ligne["constats"][1]["date"] == "2027-04-01"


def test_dormeur_meurt_a_echeance_de_sa_condition_de_mort(tmp_path):
    """Échéance « d'ici 2027-12 » dépassée sans données → morte."""
    f = _ecrire_registre(tmp_path, [dict(ENTREE_DORMEUSE)])
    rejouer.main("2027-01-01", fichier=f)
    rejouer.main("2028-01-01", fichier=f)
    (ligne,) = _lire(f)
    assert ligne["statut"] == "morte", ligne
    assert "échéance" in ligne["verdict"]
    # Une fois morte, l'entrée n'est plus rejouée.
    rejouer.main("2028-04-01", fichier=f)
    (ligne2,) = _lire(f)
    assert len(ligne2["constats"]) == 2


def test_dormeur_sans_echeance_datee_ne_meurt_pas(tmp_path):
    """Conditions de mort sans « d'ici AAAA-MM » : jamais de mort auto."""
    e = dict(ENTREE_DORMEUSE,
             id="REG-2026-000",
             conditions_mort="toute utilisation autre que la validation")
    f = _ecrire_registre(tmp_path, [e])
    rejouer.main("2035-01-01", fichier=f)
    (ligne,) = _lire(f)
    assert ligne["statut"] == "dort", ligne


def test_echeance_mort_fin_de_mois():
    assert rejouer.echeance_mort(
        {"conditions_mort": "x d'ici 2027-12"}) .isoformat() == "2027-12-31"
    assert rejouer.echeance_mort(
        {"conditions_mort": "x d'ici 2028-01"}) .isoformat() == "2028-01-31"
    assert rejouer.echeance_mort(
        {"conditions_mort": "pas d'échéance"}) is None


def _suite():
    """Exécution sans pytest : python tests/test_rejouer.py"""
    import tempfile
    echecs = 0
    simples = [test_echeance_mort_fin_de_mois]
    avec_tmp = [test_dormeur_reste_en_file_au_premier_rejou,
                test_dormeur_reste_en_file_au_second_rejou,
                test_dormeur_meurt_a_echeance_de_sa_condition_de_mort,
                test_dormeur_sans_echeance_datee_ne_meurt_pas]
    for t in simples:
        try:
            t()
            print(f"OK {t.__name__}")
        except AssertionError as e:
            echecs += 1
            print(f"ÉCHEC {t.__name__}: {e}")
    for t in avec_tmp:
        try:
            with tempfile.TemporaryDirectory() as d:
                t(Path(d))
            print(f"OK {t.__name__}")
        except AssertionError as e:
            echecs += 1
            print(f"ÉCHEC {t.__name__}: {e}")
    print("échecs:", echecs)
    sys.exit(1 if echecs else 0)


if __name__ == "__main__":
    _suite()
