# GEL — ES-S1-G1
## Première prédiction scellée du programme ETHER-SECTOR

**Identifiant :** `GEL-ES-S1-20261208-A`  
**Date du gel local :** 8 décembre 2026  
**Statut :** prédiction de modèle, calcul interne L2 ; aucune annonce de découverte.  
**Portée :** gel documentaire local, sans enregistrement externe ni horodatage tiers.  
**Cartes de référence :** `code/cartes_ether.json`, SHA-256 `860167aeb51ddf8f476a6f8052c320b133b67974663c0a3ee86a0e28d25112cd`.  
**Code de calcul :** `code/es_s_prediction.py` ; sortie `code/es_s_prediction.json`.

## 1. Modèle et point gelés

Le scalaire réel \(\phi\) obéit à \(\mathbb Z_2:\phi\mapsto-\phi\), avec \(a=0\), donc sans mélange linéaire avec le Higgs et sans force de Yukawa scalaire à l’arbre. Le portail est

\[
\mathcal L\supset-\frac{\lambda_{H\phi}}2H^\dagger H\phi^2.
\]

Le point gelé est

\[
\boxed{m_\phi=50{,}0\,\mathrm{GeV},\qquad \lambda_{H\phi}=5{,}00\times10^{-4}.}
\]

La production du Higgs est celle du Modèle standard, \(m_h=125{,}25\,\mathrm{GeV}\), \(v=246\,\mathrm{GeV}\), \(\Gamma_{\rm SM}=4{,}07\,\mathrm{MeV}\), et \(h\to\phi\phi\) est le seul canal nouveau. Les \(\phi\) sont stables et invisibles dans le détecteur. Le gel n’impose pas que \(\phi\) constitue la matière noire ; son abondance cosmologique est laissée à une production non thermique ou à une dilution non spécifiée.

## 2. Prédiction primaire

\[
\Gamma_{\phi\phi}=\frac{\lambda_{H\phi}^2v^2}{32\pi m_h}
\sqrt{1-\frac{4m_\phi^2}{m_h^2}},
\qquad B_{\rm inv}=\frac{\Gamma_{\phi\phi}}{\Gamma_{\rm SM}+\Gamma_{\phi\phi}}.
\]

Les valeurs gelées sont

\[
\Gamma_{\phi\phi}=7{,}2346578\times10^{-7}\,\mathrm{GeV}
=0{,}7234658\,\mathrm{keV},
\]

\[
\boxed{B_{\rm inv}=1{,}7772413\times10^{-4}
=0{,}0177724\,\%.}
\]

La tolérance de programme est **±10 %**, choisie comme convention de relecture et non comme une incertitude radiative calculée. L’intervalle associé est

\[
B_{\rm inv}\in[1{,}5995172\times10^{-4},\;1{,}9549654\times10^{-4}].
\]

La production inclusive à 13 TeV utilise \(\sigma_h^{\rm SM}=55{,}6\pm2{,}5\,\mathrm{pb}\) :

\[
\sigma(pp\to h\to\phi\phi)=\sigma_h^{\rm SM}B_{\rm inv}
=\boxed{9{,}8815\pm1{,}0834\,\mathrm{fb}}.
\]

Cela correspond à 1 373,5 paires produites pour 139 \(\mathrm{fb^{-1}}\) et 29 644 pour 3 000 \(\mathrm{fb^{-1}}\), **avant acceptation, efficacité et fonds**. Ce ne sont pas des nombres d’événements observables garantis.

## 3. Comparaisons gelées aux cartes

- **ATLAS 2023 :** à \(50\,\mathrm{GeV}\), \(\lambda_{\rm lim}=1{,}2981485\times10^{-2}\) pour \(B_{\rm inv}=0{,}107\) à 95 % CL. Le point est vivant, très en dessous du seuil.
- **CMS 2023 :** \(\lambda_{\rm lim}=1{,}5754128\times10^{-2}\) pour \(B_{\rm inv}=0{,}15\) à 95 % CL. Le point est vivant.
- **LZ :** pour \(\phi\) formant toute la matière noire locale, \(\sigma_{\rm SI}=8{,}4878\times10^{-49}\,\mathrm{cm^2}\), avec environ ±20 % pour la seule variation nucléaire \(f_N=0{,}30\pm0{,}03\). L’enveloppe de travail à \(\sigma_{\rm lim}=2{,}2\times10^{-48}\,\mathrm{cm^2}\) donne \(\lambda_{\rm lim}=8{,}0498\times10^{-4}\) à \(50\,\mathrm{GeV}\). Le point passe cette enveloppe, mais **aucune courbe officielle LZ à 50 GeV n’est revendiquée**.
- **Équivalence et cinquième force :** non applicables à ce modèle \(\mathbb Z_2\) avec \(a=0\). Aucun affaiblissement supplémentaire n’est introduit.

## 4. Expérience décisive et condition de mort

La mesure décisive est une limite ou une mesure de \(B(h\to\mathrm{invisible})\) avec une sensibilité absolue inférieure à \(1{,}78\times10^{-4}\). **Ni le HL-LHC à environ 2,5 %, ni les projections FCC-ee citées dans le corpus de travail autour de 0,15 %, ne suffisent.** Une analyse nouvelle ou un futur collisionneur doit donc franchir explicitement ce seuil.

Le point **meurt** si :

1. une limite supérieure à 95 % CL satisfait \(B_{\rm inv}<1{,}7772413\times10^{-4}\) dans les hypothèses gelées ; ou
2. une mesure confirmée est incompatible avec l’intervalle de tolérance \([1{,}5995\times10^{-4},1{,}9550\times10^{-4}]\), après traitement préenregistré des incertitudes.

Un simple intervalle supérieur plus grand que la prédiction ne confirme rien. Un excès compatible ouvre une vérification, pas une identification de \(\phi\). Le niveau **L6** exige confirmation expérimentale indépendante de la prédiction scellée et réplication ; il n’est pas acquis par cohérence interne.

Si l’on impose au contraire un freeze-out standard et \(\phi\) comme toute la matière noire, l’estimation hors gel donne \(\Omega h^2\simeq1{,}15\), avec une incertitude d’au moins un facteur deux : cette **version cosmologique** est rejetée par surabondance estimée. Le point collider gelé ne doit pas être sauvé en changeant silencieusement d’histoire thermique ; toute réalisation cosmologique complète exige un nouveau modèle et un nouveau gel.

## 5. Règle d’immuabilité

Après ce gel, aucune modification des cartes, des paramètres, de la tolérance, de la condition de mort ou de la sensibilité requise n’est permise pour préserver le benchmark. Toute modification crée un nouvel identifiant et conserve le présent document et son résultat. Un résultat nul ou la mort du point est une donnée du programme.

## 6. Empreinte

L’empreinte ci-dessous est le SHA-256 du texte UTF-8 **précédent la section « 6. Empreinte »**, sans ajout d’octet de fin. Cette convention évite toute auto-référence dans le calcul.

**SHA-256 : `8481e140f113c7d108bee931d08313a2a4a2ebcafb0091c994501fe705c842f6`.**
