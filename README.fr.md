<p align="center">
  <a href="https://wanorobotics.com/fr/bot"><img src="media/banner.jpg" alt="Wano Bot, robot mobile open source à deux bras avec colonne élévatrice, par Wano Robotics" width="100%"></a>
</p>

<p align="center">
  <img alt="status: beta" src="https://img.shields.io/badge/status-beta-b9d51e?style=flat-square&labelColor=1d2619">
  <a href="LICENSES/CERN-OHL-W-2.0.txt"><img alt="hardware: CERN-OHL-W 2.0" src="https://img.shields.io/badge/hardware-CERN--OHL--W%202.0-b9d51e?style=flat-square&labelColor=1d2619"></a>
  <a href="LICENSES/Apache-2.0.txt"><img alt="software: Apache 2.0" src="https://img.shields.io/badge/software-Apache%202.0-b9d51e?style=flat-square&labelColor=1d2619"></a>
  <img alt="simulation: MuJoCo" src="https://img.shields.io/badge/simulation-MuJoCo-b9d51e?style=flat-square&labelColor=1d2619">
  <img alt="model: URDF" src="https://img.shields.io/badge/model-URDF-b9d51e?style=flat-square&labelColor=1d2619">
</p>

<p align="center">
  <a href="https://wanorobotics.com/fr/bot">Site et démo 3D</a> ·
  <a href="hardware/print/ASSEMBLY.md">Montage</a> ·
  <a href="hardware/print/PARTS.md">Pièces</a> ·
  <a href="TODO.md">À faire</a> ·
  <a href="README.md">English</a>
</p>

# Wano Bot : un robot mobile open source à deux bras, abordable, qui atteint les objets en hauteur

**Wano Bot est un manipulateur mobile open source** : un robot sur roues avec **deux bras**, une **colonne élévatrice** qui monte les bras de 500 mm et un **plateau** pour transporter. Il va du tiroir à l’étagère haute, pour la cuisine, la maison, le laboratoire et la recherche.

Il est pensé pour être **abordable et facile à monter**. L’essentiel s’**achète tout fait** (bras, colonne, roues, caméra de profondeur, profilé aluminium) et le reste s’**imprime en 3D** sur une imprimante courante de 256 mm, avec des vis M3 dans des inserts à chaud.

> **Bêta, en labo.** La conception existe en maquette numérique, en simulation et en démonstration rendue. Aucun prototype physique n’a encore été construit : ne commandez pas de pièces à partir de ce dépôt pour l’instant.

<table>
  <tr>
    <td width="50%"><img src="media/face.jpg" alt="Les deux bras et le visage du robot"></td>
    <td width="50%"><img src="media/column.jpg" alt="Le robot mobile, colonne élévatrice déployée"></td>
  </tr>
  <tr>
    <td width="50%"><img src="media/base.jpg" alt="Base triangulaire omnidirectionnelle à trois roues"></td>
    <td width="50%"><img src="media/arm.jpg" alt="Bras reBot Arm B601-RS sur le robot"></td>
  </tr>
</table>

## Pourquoi Wano Bot

- **Deux bras** : l’un ouvre le placard, l’autre saisit et range. Deux **[reBot Arm B601-RS de Seeed Studio](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot)** à 6 axes, eux-mêmes [open source](https://github.com/Seeed-Projects/reBot-DevArm). C’est là qu’ils s’achètent.
- **Il atteint les objets en hauteur** : une colonne télescopique ajoute 500 mm.
- **Il se déplace dans toutes les directions** : trois roues omnidirectionnelles sur une base triangulaire compacte.
- **Il transporte** : un plateau amovible derrière les épaules.
- **Il voit** : une caméra de profondeur RealSense D435.
- **Des pièces du commerce d’abord** : bras, colonne, caméra, roues et traverse se commandent.
- **Pensé pour les imprimantes 3D de maison** : le robot est découpé pour que chaque pièce rigide tienne sur une imprimante de bureau standard de 256 mm. Aucune machine industrielle pour les pièces imprimées. Une seule taille d’insert, une pièce par couleur. Seul le joint souple est plus grand : à imprimer en tronçons ou à acheter en mousse.
- **Prêt pour l’apprentissage** : URDF et modèle MuJoCo pour la simulation, la téléopération et l’imitation.

Le prix n’est pas final : bras, alimentations et caméra représentent environ 4 100 $ aujourd’hui, et la colonne commence vers 260 €. Détails dans [TODO.md](TODO.md).

## 102 pièces à imprimer, sur une imprimante 3D de maison

Les grands capots sont coupés aux bons endroits : le long des jointures, derrière d’autres pièces ou au changement de couleur. Chaque jonction a ses bossages, ses trous de vis et ses inserts. La plus longue pièce rigide fait 234 mm.

<p align="center"><img src="media/exploded.jpg" alt="Vue éclatée des pièces imprimées en 3D du robot Wano Bot" width="100%"></p>

<details>
<summary>Tête et coque de traverse</summary>
<br>
<img src="media/parts-top.jpg" alt="Tête et coque de traverse">
</details>

<details>
<summary>Capot et coffre bas</summary>
<br>
<img src="media/parts-lid.jpg" alt="Capot et coffre bas">
</details>

<details>
<summary>Ceinture</summary>
<br>
<img src="media/parts-belt.jpg" alt="Ceinture">
</details>

<details>
<summary>Panneaux, protections et stations</summary>
<br>
<img src="media/parts-panels.jpg" alt="Panneaux, protections et stations">
</details>

<details>
<summary>Pièces de couleur</summary>
<br>
<img src="media/parts-colour.jpg" alt="Pièces de couleur">
</details>

## Essayer en simulation

```sh
git clone https://github.com/wanorobotics/wano-bot.git
cd wano-bot/description
pip install mujoco
python -m mujoco.viewer --mjcf=wano_bot.xml
```

## Avancement

| Étape | État |
| --- | --- |
| Conception mécanique (Fusion) | 🚧 En cours |
| Export STEP de nos pièces | ✅ Fait |
| Pièces à imprimer : découpe, inserts, STL (pas encore imprimées) | 🚧 En cours |
| Fichiers d’usinage (DXF, plans) | ⬜ À faire |
| Liste des composants avec prix | ⬜ À faire |
| Démonstration en cuisine (film, modèle 3D) | ✅ Fait |
| URDF du robot complet (masses estimées) | ✅ Fait |
| Simulation MuJoCo | ✅ Fait |
| Électronique et câblage | ⬜ À faire |
| Firmware | ⬜ À faire |
| Premier prototype physique | ⬜ À faire |
| Guide de montage | ⬜ À faire |
| Téléopération et intégration Wano Framework | ⬜ À faire |
| Datasets et modèles entraînés | ⬜ À faire |


Ce qui reste à faire et à choisir : [TODO.md](TODO.md) (en anglais).

## Versions, licence, crédits

- Versions `MAJEURE.MINEURE.CORRECTIF` : [VERSIONING.md](VERSIONING.md), [journal](CHANGELOG.md).
- Matériel : [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt). Code : [Apache-2.0](LICENSES/Apache-2.0.txt). Par dossier : [LICENSE](LICENSE).
- Pièces tierces : [THIRD-PARTY.md](THIRD-PARTY.md). Les bras montrés sont conçus et vendus par [Seeed Studio](https://www.seeedstudio.com/reBot-Arm-B601-RS-Bundle-p-6898.html?utm_source=wanorobotics.com&utm_medium=github&utm_campaign=wano-bot).
- Images, fonds et modèle 3D pour parler du robot : [kit de communication](media/kit).

<sub>Mots-clés : robot open source, robot pas cher, robot abordable, robot à deux bras, robot bimanuel, manipulateur mobile, robot domestique, robot de cuisine, robot élévateur, robot imprimé en 3D, imprimante 3D de maison, impression FDM, robot omnidirectionnel, apprentissage par imitation, téléopération, MuJoCo, URDF.</sub>
