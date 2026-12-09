# Théorie algébrique des nombres — 2026–2027

Cours **UM4MA234**, Sorbonne Université.

- **Cours magistral :** Quentin Gazda.
- **Travaux dirigés :** Javier Fresán.
- **Horaire du cours :** mardi, de 16 h à 18 h, de janvier à avril 2027.
- **Salle et première séance :** à confirmer.
- **Horaires et salle des TD :** à confirmer.

## Contenu

1. Nombres algébriques et entiers algébriques.
2. Corps de nombres, traces, normes et discriminants.
3. Anneaux d'entiers, géométrie des nombres et classes d'idéaux.
4. Factorisation des idéaux et applications diophantiennes.
5. Unités, régulateurs et fonction zêta de Dedekind.
6. Annexe : irréductibilité, anneaux et réseaux.

Le fichier principal est `source/main.ptx`. L'annexe est incluse dans
`source/backmatter.ptx`. Les fichiers de `output/` sont générés :
modifier les sources `.ptx`, pas les fichiers HTML ou LaTeX.

## Construire et vérifier

Dans un environnement Python avec les dépendances installées :

```bash
python -m pip install -r requirements.txt
python scripts/check_course.py
pretext build web
pretext view web
pretext build print
pretext build pdf
```

- `web` produit le site HTML dans `output/web/`.
- `print` produit le **source LaTeX**, pas le PDF, dans `output/print/`.
- `pdf` produit `output/pdf/theorie-algebrique-des-nombres-2026-2027.pdf`.
  Cette cible nécessite une installation LaTeX.
- Les contrôles portent sur le XML, les inclusions, les renvois, les images
  et l'exhaustivité des huit tables de polynômes irréductibles.
  Ils ne constituent pas une vérification formelle des démonstrations.

La publication reste gérée par les workflows existants. Une proposition
de modification ne modifie pas la branche principale avant sa fusion.

## Audit

Voir [le rapport d'audit 2026–2027](AUDIT-2026-2027.md), avec les corrections,
leurs justifications, les vérifications et les limites de la relecture.

Documentation : [PreTeXt](https://pretextbook.org/documentation.html).
