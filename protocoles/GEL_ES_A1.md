# GEL — ES-A1-G1
## Candidate opérationnelle noétique : template MEG et condition de mort

**Identifiant :** `GEL-ES-A1-20261208-A`  
**Date du gel local :** 8 décembre 2026  
**Statut ontologique :** L0 — le champ A n’est pas une entité physique démontrée.  
**Statut du calcul :** L1 pour la définition candidate, L2 pour le calcul reproductible ; aucune validation empirique.  
**Portée :** gel local, sans enregistrement externe ni horodatage tiers.  
**Code et sortie :** `code/es_a_prediction.py`, `code/es_a_prediction.json`.

## 1. Version opérationnelle, non doctrine

La candidate est un **champ vectoriel effectif classique** \(\mathbf A\), mesuré en V/m, et non un opérateur quantique déjà réalisé. Elle n’incorpore ni l’Hilbert biphasique, ni la géométrie non commutative, ni l’identification au Higgs : elle teste seulement une action possible sur les courants ioniques neuronaux.

La réponse locale est définie par

\[
\delta\mathbf J_{\rm ion}=g_A\sigma_{\rm eff}\mathbf A,
\]

avec \(g_A=1\) comme normalisation, \(\sigma_{\rm eff}=0{,}30\,\mathrm{S/m}\), une portée spatiale \(\lambda_A=1\,\mathrm{cm}\), un volume cohérent \(V_{\rm coh}=10^{-6}\,\mathrm{m^3}\) et une longueur dipolaire \(\ell=1\,\mathrm{mm}\). Le produit \(g_AA_0\) est le paramètre de couplage-effectif ; aucune unité « psy » ou « kilopsy » n’est utilisée.

## 2. Point normalisé au seuil MEG

Le benchmark choisit \(A_0=0{,}0833333\,\mathrm{V/m}\), **par normalisation au seuil et non par dérivation doctrinale**. Dans le modèle sphérique simplifié,

\[
Q_A=g_A\sigma_{\rm eff}A_0V_{\rm coh}\ell
=2{,}50\times10^{-11}\,\mathrm{A\,m}=25{,}0\,\mathrm{nA\,mm},
\]

puis, pour \(r=5\,\mathrm{cm}\) et un facteur géométrique fixé à un,

\[
B_0=\frac{\mu_0}{4\pi}\frac{Q_A}{r^2}
=\boxed{1{,}000\,\mathrm{fT\ RMS}}.
\]

L’incertitude assignée au modèle direct simplifié est ±50 %, soit \(B_0\in[0{,}5,1{,}5]\,\mathrm{fT}\). Le pic sinusoïdal correspondant est \(1{,}414\,\mathrm{fT}\). Cette amplitude est un **seuil de référence à calibrer avec les lead fields réels**, non une prédiction absolue du corpus.

## 3. Forme gelée de la signature

Le template est

\[
B_k(t)=B_0\,w_k\sin(2\pi f_0t+\phi_0),
\]

avec :

- \(f_0=40\,\mathrm{Hz}\), bande d’analyse **39–41 Hz** ;
- \(B_0=1\,\mathrm{fT}\) RMS avant correction du modèle direct ;
- \(w_k\) : poids fronto-médians normalisés, déterminés par les lead fields avant dévoilement ;
- fenêtres de cohérence de **1 s** ;
- contraste principal : **attention active moins condition passive à stimulation identique** ;
- phase \(\phi_0\) estimée par la calibration, non ajustée séparément à chaque essai.

Le protocole exige consigne d’attention gelée, état vérifié par des variables indépendantes, nuls instrumentaux, condition passive avec même stimulation, enregistrement des mouvements et permutations des étiquettes. Une réponse présente dans les nuls ou suivant les mouvements est un artefact, pas une preuve.

## 4. Expérience décisive et mort

L’expérience est un **MEG** sur opérateur en état d’attention défini, avec capteurs calibrés et nuls. La statistique principale est le contraste attention–passif projeté sur le template gelé, avec correction des comparaisons et puissance publiée.

La version précise **meurt** si :

1. après calibration des lead fields, la limite supérieure à 95 % CL sur l’amplitude du contraste est **inférieure à \(1\,\mathrm{fT}\) RMS** ; ou
2. le signal apparent suit les nuls, la condition passive ou les mouvements plutôt que l’état actif ; ou
3. la forme spectrale ou spatiale confirmée est incompatible avec le template, sans modification post hoc.

Si la sensibilité atteinte est inférieure au seuil requis, le verdict est **HORS-CONTRAT**, pas S−. Si un effet attentionnel ordinaire est observé, il n’établit ni le champ A ni une origine noétique. Le niveau L6 exigerait une prédiction confirmée par une donnée nouvelle, une réplication indépendante et une exclusion des explications neurophysiologiques concurrentes.

## 5. Règle d’immuabilité

Aucun changement de fréquence, de bande, de ROI, d’amplitude, de tolérance, de condition ou de seuil statistique n’est permis pour sauver la candidate. Toute modification ouvre un nouvel identifiant et conserve celui-ci au cimetière des essais. Les gels ES-S1-G1 et ES-V1-G1 restent indépendants : aucun succès ou échec n’est transféré entre secteurs.

## 6. Empreinte

L’empreinte est calculée sur le texte UTF-8 précédent la section « 6. Empreinte », sans ajout d’octet de fin.

**SHA-256 : `9381e5a74abe9482025d6e199d14289e9375e7c8e67c10ce41750fb4f51d6934`.**
