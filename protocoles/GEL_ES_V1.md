# GEL — ES-V1-G1
## Seconde prédiction scellée du programme ETHER-SECTOR

**Identifiant :** `GEL-ES-V1-20261208-A`  
**Date du gel local :** 8 décembre 2026  
**Statut :** calcul interne L2 ; aucune annonce de découverte ; gel local sans horodatage tiers.  
**Cartes de référence :** `code/cartes_ether.json`, SHA-256 `02156bf2c54b6389275e7541ca034f8d090f0d4d95d8d9be806b076ac742853a`.  
**Code et sortie :** `code/es_v_prediction.py`, `code/es_v_prediction.json`.

## 1. Modèle et point gelés

Le photon sombre massif \(A'_\mu\) est relié au photon par

\[
\mathcal L\supset-\frac\epsilon2F_{\mu\nu}F'^{\mu\nu},
\]

et, après diagonalisation, au courant électromagnétique par \(\epsilon e A'_\mu J_{\rm EM}^\mu\). Le modèle conserve CP et ne contient aucun état \(\chi\) plus léger : les désintégrations sont visibles.

\[
\boxed{m_{A'}=1{,}000\,\mathrm{GeV},\qquad \epsilon=1{,}00\times10^{-5}.}
\]

L’identifiant distingue ce gel de l’ancien exemple cinématique ES-V1 à \(100\,\mathrm{MeV}\), qui n’était pas scellé. La tolérance de programme sur \(\epsilon\) est **±10 %**, soit \(\epsilon\in[0{,}90,1{,}10]\times10^{-5}\). Elle est une convention de relecture, non une incertitude radiative dérivée.

## 2. Largeur et longueur de vol

Pour \(A'\to e^+e^-\),

\[
\Gamma_e=\frac{\alpha\epsilon^2m_{A'}}3
\sqrt{1-\frac{4m_e^2}{m_{A'}^2}}
\left(1+\frac{2m_e^2}{m_{A'}^2}\right),
\]

ce qui donne

\[
\boxed{\Gamma_e=2{,}43245084\times10^{-13}\,\mathrm{GeV}}
\]

et \(c\tau_e=0{,}811227\,\mathrm{mm}\). La tolérance de programme associée est ±10 % sur la largeur.

Pour la largeur totale, on adopte le benchmark \(R_{\rm had}=2{,}0\pm0{,}6\), soit \(\Gamma_{\rm tot}=(2+R_{\rm had})\Gamma_e\) dans l’approximation de masses leptoniques négligeables :

\[
\Gamma_{\rm tot}\simeq9{,}72426\times10^{-13}\,\mathrm{GeV},
\qquad c\tau_{\rm tot}\simeq0{,}202922\,\mathrm{mm}.
\]

Une tolérance assignée de 30 % sur cette estimation donne \(c\tau_{\rm tot}=0{,}202922\pm0{,}060877\,\mathrm{mm}\). À \(\sqrt s=10{,}58\,\mathrm{GeV}\), \(E_{A'}=(s+m_{A'}^2)/(2\sqrt s)=5{,}337259\,\mathrm{GeV}\), donc la longueur moyenne estimée au laboratoire est

\[
\boxed{\ell_{\rm lab}\simeq1{,}08305\pm0{,}32492\,\mathrm{mm}.}
\]

Cette longueur est une signature secondaire dépendante du modèle hadronique et du boost, non une mesure déjà réalisée.

## 3. Production attendue

Pour \(e^+e^-\to\gamma A'\), l’ordre de grandeur de la revue de référence est

\[
\sigma_{\gamma A'}\simeq2{,}4\,\mathrm{fb}
\left(\frac\epsilon{10^{-3}}\right)^2
\left(\frac{10{,}58\,\mathrm{GeV}}{E_{\rm beam}}\right)^2,
\]

sans singularité de voie \(t\) additionnelle. Au point gelé,

\[
\boxed{\sigma_{\gamma A'}=2{,}4000\times10^{-4}\,\mathrm{fb}}
\]

avec une incertitude assignée de \(7{,}5895\times10^{-5}\,\mathrm{fb}\), combinant 10 % de tolérance de programme et 30 % pour l’approximation de production. Pour 514 \(\mathrm{fb^{-1}}\) de données BaBar, cela représente

\[
N_{\gamma A'}=123{,}36\pm39{,}01
\]

événements produits avant acceptation. Avec \(R_{\rm had}=2\), le branching électronique estimé est 25 %, soit 30,86 événements \(e^+e^-\) avant efficacité. Aucun de ces nombres n’est un comptage observé.

## 4. Viabilité par rapport aux cartes

- **BaBar 2014 visible :** au point de grille le plus proche, \(m=0{,}99799\,\mathrm{GeV}\), la courbe digitalisée donne \(\epsilon_{\rm lim}=7{,}2064\times10^{-4}\). Le gel est 72 fois plus petit.
- **BaBar 2017 invisible :** au point le plus proche, \(\epsilon_{\rm lim}=9{,}6684\times10^{-4}\). Cette recherche invisible n’est pas le canal du modèle gelé ; la comparaison est seulement indicative.
- **NA64 2019 invisible :** au point le plus proche, \(\epsilon_{\rm lim}=1{,}0980\times10^{-2}\). Cette borne invisible ne tue pas le modèle visible ; elle est également très supérieure au couplage.
- **\(g-2\) :** les budgets dérivés donnent \(\epsilon_{\rm lim}=7{,}0329\times10^{-2}\) pour l’électron et \(1{,}5925\times10^{-2}\) pour le muon à \(1\,\mathrm{GeV}\). Le point est très en dessous.
- **SN1987A :** \(1\,\mathrm{GeV}\) est hors du domaine jusqu’à \(120\,\mathrm{MeV}\) tracé dans la carte. Ceci n’est pas une preuve d’absence de toute contrainte astrophysique.
- **EDM :** non applicable au modèle minimal conservant CP.

Le verdict est donc **vivant sur les cartes disponibles**, non certifié contre toutes les recherches possibles. Les courbes BaBar et NA64 utilisées sont des digitalisations DarkCast, avec leurs commits et empreintes dans le JSON.

## 5. Expérience décisive et condition de mort

L’expérience décisive est une recherche BaBar/Belle II, ou équivalente, de production \(e^+e^-\to\gamma A'\) suivie d’un canal visible, avec une efficacité évaluée explicitement pour un vertex déplacé de l’ordre du millimètre. Une limite prompt sans cette efficacité ne suffit pas.

Le point **meurt** si :

1. une limite supérieure publiée ou préenregistrée sur \(\epsilon\) à \(1\,\mathrm{GeV}\), dans le même modèle visible, devient inférieure à \(1{,}00\times10^{-5}\) ; ou
2. une mesure confirmée de la production ou du canal visible est incompatible avec les valeurs et incertitudes gelées, après acceptation et fonds.

Une limite supérieure à \(10^{-5}\) ne confirme rien. Un excès compatible n’identifie pas encore \(A'\) et ne constitue pas L6 sans confirmation indépendante et réplication. Toute modification du canal, de la masse, du couplage, de \(R_{\rm had}\), de la tolérance ou de l’efficacité requise crée un nouvel identifiant. Aucune modification des cartes après le gel n’est autorisée pour sauver le point.

## 6. Empreinte

L’empreinte ci-dessous est le SHA-256 du texte UTF-8 **précédent la section « 6. Empreinte »**, sans ajout d’octet de fin. Cette convention évite toute auto-référence dans le calcul.

**SHA-256 : `2528ed70a011fcd722a6fea16b481c34d9152ad54bad4dcfe70dd103cbcb7500`.**
