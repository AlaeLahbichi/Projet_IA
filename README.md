# 🌐 Simulation de Bulles Épistémiques sur Réseaux Sociaux

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![NetworkX](https://img.shields.io/badge/Library-NetworkX-green)
![Matplotlib](https://img.shields.io/badge/Library-Matplotlib-orange)

Ce projet implémente une simulation en Python pour analyser le phénomène des **bulles épistémiques** (ou *filter bubbles*) dans les algorithmes de recommandation des réseaux sociaux. 

Il compare un algorithme de recommandation classique (basé sur l'affinité et la popularité) avec une version modifiée intégrant des **quotas de diversité**, afin de mesurer l'impact sur la polarisation des utilisateurs.

## 📋 Description du Projet

Le script simule un réseau social complet composé de **80 utilisateurs** et analyse comment l'information circule et comment les préférences des utilisateurs sont renforcées par les algorithmes.

### Fonctionnalités principales :
* **Génération d'utilisateurs** : Création de profils avec des centres d'intérêt principaux (Santé, Sport, Politique) et secondaires.
* **Graphe Social** : Modélisation des relations (followers) via `NetworkX`.
* **Algorithmes de Recommandation** :
    1.  *Standard* : Favorise l'engagement (affinité thématique + popularité).
    2.  *Diversifié* : Impose des quotas pour garantir une exposition à des thèmes variés.
* **Métriques** : Calcul de l'Entropie de Shannon pour mesurer la diversité thématique.
* **Visualisation** : Génération de graphiques comparatifs et d'un rapport textuel.

## 🛠️ Installation

1. Clonez ce dépôt :
   ```bash
   git clone https://github.com/AlaeLahbichi/Projet_IA.git

Installez les dépendances nécessaires :

Bash

pip install numpy networkx matplotlib pandas
🚀 Utilisation
Exécutez simplement le script principal :

Bash

python main.py
(Assurez-vous que votre fichier s'appelle bien main.py ou adaptez la commande)

Une fois l'exécution terminée, le script générera :

Une fenêtre graphique matplotlib avec les résultats.

Une image sauvegardée : resultats_bulles_epistemiques.png.

Un rapport détaillé : rapport_simulation_80_utilisateurs.txt.

📊 Visualisations
Le projet génère une planche de bord complète (2x3) comprenant :

Graphe du réseau : Visualisation des nœuds colorés par thème principal.

Histogrammes : Comparaison de la distribution des thèmes (Sans vs Avec Quotas).

Barres comparatives : Diversité thématique et diversité des sources.

Distribution de densité : Répartition des scores de diversité par utilisateur.

Tableau récapitulatif : Métriques clés et pourcentages d'amélioration.

🧮 Structure du Code
CompteUtilisateur : Classe définissant les préférences et l'historique d'un utilisateur.

Publication : Classe gérant le contenu, la source et la popularité virale.

ReseauSocial : Cœur de la simulation (création du graphe, fil d'actualité).

MetriquesDiversite : Outils mathématiques (Entropie de Shannon, stats).

executer_simulation : Orchestration du processus et génération des graphiques.

📝 Résultats Types
Sur une simulation de 80 utilisateurs, l'introduction de quotas de diversité permet généralement :

D'augmenter la diversité thématique moyenne de ~60%.

De réduire la surexposition à un thème unique (qui passe souvent de 70% à 33%).

D'augmenter la variété des sources d'information consultées.

👥 Auteurs
Groupe de projet :

Alae Lahbichi

Taha Akajjaj

Abdellah El Berdai

Haythame Benladoul

Ce projet a été réalisé dans le cadre d'un module d'analyse des réseaux sociaux et Machine Learning.
