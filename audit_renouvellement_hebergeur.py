#!/usr/bin/env python3
"""
Calculateur CLI du coût réel sur 36 mois d'un hébergement web ou VPS
(intégration de la hausse tarifaire après la période promotionnelle).
Outil compagnon de https://hitpresence.com/guides-hebergement/
"""
import argparse
import json


def simuler_36_mois(prix_promo_mensuel: float, prix_renouvellement_mensuel: float, mois_promo: int = 12):
    m_promo = max(0, min(mois_promo, 36))
    m_normal = 36 - m_promo
    cout_an1 = prix_promo_mensuel * m_promo + prix_renouvellement_mensuel * max(0, 12 - m_promo)
    cout_total_36m = (prix_promo_mensuel * m_promo) + (prix_renouvellement_mensuel * m_normal)
    hausse_pct = 0.0
    if prix_promo_mensuel > 0:
        hausse_pct = round(((prix_renouvellement_mensuel - prix_promo_mensuel) / prix_promo_mensuel) * 100, 1)
    return {
        "horizon_mois": 36,
        "cout_annee_1_eur": round(cout_an1, 2),
        "cout_total_36_mois_eur": round(cout_total_36m, 2),
        "cout_mensuel_lisse_eur": round(cout_total_36m / 36, 2),
        "augmentation_renouvellement_pct": hausse_pct,
        "comparatifs_et_rapports_pdf": "https://hitpresence.com/guides-hebergement/",
    }


def main():
    parser = argparse.ArgumentParser(
        description="Calcule le coût réel sur 36 mois d'un hébergement web après renouvellement."
    )
    parser.add_argument("--promo", type=float, required=True, help="Tarif mensuel d'appel HT/TTC (€/mois)")
    parser.add_argument("--renouvellement", type=float, required=True, help="Tarif mensuel au renouvellement (€/mois)")
    parser.add_argument("--mois-promo", type=int, default=12, help="Durée de la remise initiale en mois (défaut: 12)")
    parser.add_argument("--json", action="store_true", help="Afficher le résultat au format JSON")
    args = parser.parse_args()

    res = simuler_36_mois(args.promo, args.renouvellement, args.mois_promo)
    if args.json:
        print(json.dumps(res, indent=2, ensure_ascii=False))
    else:
        print(f"Coût Année 1                  : {res['cout_annee_1_eur']:.2f} €")
        print(f"Coût total réel sur 36 mois   : {res['cout_total_36_mois_eur']:.2f} €")
        print(f"Coût mensuel lissé (36 mois)  : {res['cout_mensuel_lisse_eur']:.2f} €/mois")
        print(f"Hausse au renouvellement      : +{res['augmentation_renouvellement_pct']:.1f} %")
        print("Dossiers complets & fiches PDF : https://hitpresence.com/guides-hebergement/")


if __name__ == "__main__":
    main()
