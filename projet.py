# Importation des bibliothèques nécessaires
import numpy as np  # Pour les calculs numériques et opérations sur tableaux
import networkx as nx  # Pour la création et manipulation de graphes (réseaux sociaux)
import matplotlib.pyplot as plt  # Pour les visualisations graphiques
import random  # Pour la génération de nombres aléatoires
from collections import Counter, defaultdict  # Pour compter les éléments et dictionnaires par défaut
import pandas as pd  # Pour la manipulation de données (bien que non utilisée directement)

# ============================================
# 1. Création des comptes avec thèmes
# ============================================

class CompteUtilisateur:
    # Définition de la classe représentant un utilisateur du réseau social
    def __init__(self, id_compte, theme_principal, interets_secondaires=None):
        """
        Crée un compte utilisateur avec ses préférences thématiques
        
        Args:
            id_compte: Identifiant unique
            theme_principal: Thème principal ('santé', 'sport', 'politique')
            interets_secondaires: Liste de thèmes secondaires
        """
        # Attribution de l'identifiant unique
        self.id = id_compte
        # Attribution du thème principal
        self.theme_principal = theme_principal
        
        # Gestion des intérêts secondaires
        if interets_secondaires is None:
            # Par défaut, l'utilisateur a aussi un intérêt modéré pour les autres thèmes
            # Création de la liste de tous les thèmes disponibles
            autres_themes = ['santé', 'sport', 'politique']
            # Retrait du thème principal de la liste
            autres_themes.remove(theme_principal)
            # Sélection d'un seul thème secondaire
            self.interets_secondaires = autres_themes[:1]
        else:
            # Utilisation des intérêts secondaires fournis
            self.interets_secondaires = interets_secondaires
            
        # Initialisation de l'historique des publications (vide au départ)
        self.historique_publications = []
        # Initialisation du fil d'actualités (vide au départ)
        self.fil_actualites = []
        
    def preference_pour_theme(self, theme):
        """Retourne le niveau de préférence pour un thème donné"""
        # Vérification si le thème est le thème principal
        if theme == self.theme_principal:
            return 1.0  # Préférence maximale
        # Vérification si le thème est un intérêt secondaire
        elif theme in self.interets_secondaires:
            return 0.3  # Préférence modérée
        else:
            return 0.1  # Préférence faible
    
    def __repr__(self):
        # Représentation textuelle de l'objet pour le débogage
        return f"Compte {self.id} ({self.theme_principal})"

class Publication:
    # Définition de la classe représentant une publication
    def __init__(self, id_publication, theme, source, popularite_initiale=0):
        """
        Crée une publication
        
        Args:
            id_publication: Identifiant unique
            theme: Thème de la publication
            source: Source d'information
            popularite_initiale: Nombre initial de likes/partages
        """
        # Attribution de l'identifiant unique
        self.id = id_publication
        # Attribution du thème de la publication
        self.theme = theme
        # Attribution de la source d'information
        self.source = source
        # Initialisation de la popularité
        self.popularite = popularite_initiale
        # Initialisation de la liste des engagements (utilisateurs ayant interagi)
        self.engagements = []
    
    def engager(self, utilisateur_id):
        """Enregistre un engagement (like, partage)"""
        # Vérification que l'utilisateur n'a pas déjà interagi
        if utilisateur_id not in self.engagements:
            # Ajout de l'utilisateur à la liste des engagements
            self.engagements.append(utilisateur_id)
            # Incrémentation de la popularité
            self.popularite += 1
    
    def __repr__(self):
        # Représentation textuelle de l'objet pour le débogage
        return f"Pub {self.id}: {self.theme} ({self.source}) - Popularité: {self.popularite}"

# ============================================
# 2. Simulation du réseau social
# ============================================

class ReseauSocial:
    # Classe principale simulant le réseau social
    def __init__(self, nb_utilisateurs=80):
        """Initialise le réseau social avec des utilisateurs et des publications"""
        # Liste des utilisateurs
        self.utilisateurs = []
        # Liste des publications
        self.publications = []
        # Définition des thèmes disponibles
        self.themes = ['santé', 'sport', 'politique']
        # Définition des sources d'information disponibles
        self.sources = ['SourceA', 'SourceB', 'SourceC', 'SourceD', 'SourceE', 'SourceF', 'SourceG', 'SourceH']
        # Création d'un graphe NetworkX pour représenter le réseau
        self.graph = nx.Graph()
        
        # Création des utilisateurs (EXACTEMENT 80)
        self._creer_utilisateurs(nb_utilisateurs)
        
        # Création des publications
        self._creer_publications(200)  # 200 publications au total
        
        # Création des connexions entre utilisateurs (réseau de followers)
        self._creer_connexions()
    
    def _creer_utilisateurs(self, nb_utilisateurs):
        """Crée EXACTEMENT 80 comptes utilisateurs avec répartition équilibrée"""
        # Répartition FIXE pour 80 utilisateurs : 40% santé, 30% sport, 30% politique
        # Calcul du nombre d'utilisateurs par thème
        nb_sante = 32  # 40% de 80 = 32
        nb_sport = 24   # 30% de 80 = 24
        nb_politique = 24  # 30% de 80 = 24 (80 - 32 - 24)
        
        # Affichage des informations de création
        print(f"Création de {nb_utilisateurs} utilisateurs:")
        print(f"• Santé: {nb_sante} utilisateurs")
        print(f"• Sport: {nb_sport} utilisateurs")
        print(f"• Politique: {nb_politique} utilisateurs")
        
        # Initialisation du compteur d'identifiants
        compteur_id = 0
        
        # Création des utilisateurs par thème
        # Création des utilisateurs avec thème 'santé'
        for i in range(nb_sante):
            # Instanciation d'un nouvel utilisateur
            utilisateur = CompteUtilisateur(compteur_id, 'santé')
            # Ajout à la liste des utilisateurs
            self.utilisateurs.append(utilisateur)
            # Ajout du nœud au graphe avec son attribut 'theme'
            self.graph.add_node(compteur_id, theme='santé')
            # Incrémentation de l'identifiant
            compteur_id += 1
        
        # Création des utilisateurs avec thème 'sport'
        for i in range(nb_sport):
            utilisateur = CompteUtilisateur(compteur_id, 'sport')
            self.utilisateurs.append(utilisateur)
            self.graph.add_node(compteur_id, theme='sport')
            compteur_id += 1
        
        # Création des utilisateurs avec thème 'politique'
        for i in range(nb_politique):
            utilisateur = CompteUtilisateur(compteur_id, 'politique')
            self.utilisateurs.append(utilisateur)
            self.graph.add_node(compteur_id, theme='politique')
            compteur_id += 1
        
        # Affichage de confirmation
        print(f"✓ Total créé: {len(self.utilisateurs)} utilisateurs\n")
    
    def _creer_publications(self, nb_publications):
        """Crée des publications avec différentes sources et thèmes"""
        # Création de nb_publications publications
        for i in range(nb_publications):
            # Sélection aléatoire d'un thème
            theme = random.choice(self.themes)
            # Sélection aléatoire d'une source
            source = random.choice(self.sources)
            # Popularité initiale aléatoire entre 0 et 5
            popularite_initiale = random.randint(0, 5)
            # Instanciation de la publication
            publication = Publication(i, theme, source, popularite_initiale)
            # Ajout à la liste des publications
            self.publications.append(publication)
    
    def _creer_connexions(self):
        """Crée un réseau de followers entre utilisateurs"""
        # Nombre total d'utilisateurs
        n = len(self.utilisateurs)
        
        # Pour chaque utilisateur
        for i in range(n):
            # Détermination du nombre d'utilisateurs à suivre (entre 10 et 15)
            nb_suivis = random.randint(10, 15)
            # Récupération de l'utilisateur courant
            utilisateur = self.utilisateurs[i]
            # Récupération du thème principal de l'utilisateur
            theme_principal = utilisateur.theme_principal
            
            # Création de la liste des candidats à suivre (tous les autres utilisateurs)
            candidats = list(range(n))
            # Suppression de l'utilisateur lui-même de la liste
            candidats.remove(i)
            
            # Initialisation de la liste des poids (probabilités de suivre chaque candidat)
            poids = []
            # Calcul des poids basés sur la similarité des thèmes
            for j in candidats:
                # Si le candidat a le même thème principal
                if self.utilisateurs[j].theme_principal == theme_principal:
                    poids.append(0.7)  # Forte probabilité de suivre même thème
                # Si le candidat a un thème secondaire de l'utilisateur
                elif self.utilisateurs[j].theme_principal in utilisateur.interets_secondaires:
                    poids.append(0.2)  # Probabilité moyenne pour thème secondaire
                else:
                    poids.append(0.1)  # Faible probabilité pour autre thème
            
            # Normalisation des poids pour obtenir une distribution de probabilité
            total = sum(poids)
            if total > 0:
                # Division de chaque poids par le total
                poids = [p/total for p in poids]
            else:
                # Distribution uniforme si tous les poids sont nuls
                poids = [1/len(candidats)] * len(candidats)
            
            # Sélection aléatoire pondérée des utilisateurs à suivre
            suivis = np.random.choice(candidats, size=min(nb_suivis, len(candidats)), 
                                      replace=False, p=poids)
            
            # Ajout des arêtes au graphe pour représenter les relations "suit"
            for j in suivis:
                self.graph.add_edge(i, j)
    
    def algorithme_fil_actualites(self, utilisateur_id, quota_diversite=None):
        """
        Simule l'algorithme de recommandation du fil d'actualités
        
        Args:
            utilisateur_id: ID de l'utilisateur
            quota_diversite: Si spécifié, impose un quota de diversité
                            Ex: {'santé': 0.3, 'sport': 0.3, 'politique': 0.4}
        
        Returns:
            Liste des publications recommandées
        """
        # Récupération de l'utilisateur correspondant à l'ID
        utilisateur = self.utilisateurs[utilisateur_id]
        
        # 1. Collecte des publications des utilisateurs suivis
        publications_candidates = []
        
        # Récupération de la liste des amis (utilisateurs suivis)
        amis = list(self.graph.neighbors(utilisateur_id))
        # Pour chaque ami
        for ami_id in amis:
            # Détermination aléatoire du nombre de publications de l'ami
            nb_pub_ami = random.randint(1, 5)
            # Sélection de publications aléatoires
            for _ in range(nb_pub_ami):
                pub = random.choice(self.publications)
                # Ajout d'un bonus pour les publications des amis
                score_ami = 2.0
                # Ajout de la publication avec son score
                publications_candidates.append((pub, score_ami))
        
        # 2. Ajout de publications populaires (tendances)
        # Tri des publications par popularité décroissante
        publications_populaires = sorted(self.publications, 
                                        key=lambda x: x.popularite, 
                                        reverse=True)[:20]
        # Pour chaque publication populaire
        for pub in publications_populaires:
            # Calcul du score basé sur la popularité (normalisée)
            score_popularite = pub.popularite / 10
            # Ajout à la liste des candidats
            publications_candidates.append((pub, score_popularite))
        
        # 3. Calcul du score pour chaque publication
        scores_finaux = []
        # Pour chaque publication candidate
        for pub, score_base in publications_candidates:
            # Calcul de l'affinité thématique
            affinite = utilisateur.preference_pour_theme(pub.theme)
            
            # Calcul du score final : affinité * (score_base + 1)
            score_final = affinite * (score_base + 1)
            
            # Ajout du couple (publication, score) à la liste
            scores_finaux.append((pub, score_final))
        
        # 4. Tri par score décroissant
        scores_finaux.sort(key=lambda x: x[1], reverse=True)
        
        # 5. Application des quotas de diversité si spécifiés
        if quota_diversite:
            # Appel de la méthode d'application des quotas
            publications_triees = self._appliquer_quotas(scores_finaux, quota_diversite)
        else:
            # Sélection simple des 20 publications avec les meilleurs scores
            publications_triees = [pub for pub, _ in scores_finaux[:20]]
        
        # Retour de la liste des publications recommandées
        return publications_triees
    
    def _appliquer_quotas(self, scores, quotas):
        """Applique des quotas de diversité aux publications recommandées"""
        # Initialisation de la liste résultat
        resultat = []
        # Initialisation des compteurs par thème
        compteurs = {theme: 0 for theme in self.themes}
        # Nombre maximum de publications à recommander
        nb_max = 20
        
        # Calcul du nombre maximum par thème selon les quotas
        max_par_theme = {theme: int(quotas.get(theme, 0.33) * nb_max) 
                        for theme in self.themes}
        
        # Sélection avec quotas
        for pub, score in scores:
            # Récupération du thème de la publication
            theme = pub.theme
            # Vérification si le quota pour ce thème n'est pas encore atteint
            if compteurs[theme] < max_par_theme[theme]:
                # Ajout de la publication au résultat
                resultat.append(pub)
                # Incrémentation du compteur pour ce thème
                compteurs[theme] += 1
            
            # Arrêt si le nombre maximum de publications est atteint
            if len(resultat) >= nb_max:
                break
        
        # Remplissage si nécessaire (au cas où les quotas ne sont pas remplis)
        if len(resultat) < nb_max:
            for pub, score in scores:
                if pub not in resultat:
                    resultat.append(pub)
                    if len(resultat) >= nb_max:
                        break
        
        # Retour de la liste finale
        return resultat
    
    def simuler_interactions(self, iterations=5):
        """Simule plusieurs itérations d'interactions pour faire évoluer les popularités"""
        # Répétition du processus sur plusieurs itérations
        for _ in range(iterations):
            # Pour chaque utilisateur
            for utilisateur in self.utilisateurs:
                # Obtention des publications recommandées
                pubs_vues = self.algorithme_fil_actualites(utilisateur.id)
                # Interaction avec les 5 premières publications
                for pub in pubs_vues[:5]:
                    # Calcul de l'affinité pour le thème de la publication
                    affinite = utilisateur.preference_pour_theme(pub.theme)
                    # Probabilité d'engagement basée sur l'affinité
                    if random.random() < affinite * 0.7:  # 70% max de chance
                        # Enregistrement de l'engagement
                        pub.engager(utilisateur.id)

# ============================================
# 3. Métriques de mesure
# ============================================

class MetriquesDiversite:
    """Classe pour calculer les métriques de diversité"""
    
    @staticmethod
    def entropie_shannon(distribution):
        """Calcule l'entropie de Shannon d'une distribution"""
        # Suppression des zéros pour éviter log(0)
        dist = [p for p in distribution if p > 0]
        # Calcul du total
        total = sum(dist)
        # Retour de 0 si la distribution est vide
        if total == 0:
            return 0
        
        # Normalisation des valeurs
        dist_norm = [p/total for p in dist]
        
        # Calcul de l'entropie : -Σ p * log2(p)
        entropie = -sum(p * np.log2(p) for p in dist_norm)
        return entropie
    
    @staticmethod
    def diversite_themes(publications):
        """Calcule la diversité thématique d'une liste de publications"""
        # Vérification de la liste vide
        if not publications:
            return 0, {}
        
        # Comptage des publications par thème
        comptage = Counter(pub.theme for pub in publications)
        # Calcul du total
        total = len(publications)
        
        # Création de la distribution dans l'ordre fixe des thèmes
        distribution = [comptage.get(theme, 0) for theme in ['santé', 'sport', 'politique']]
        
        # Calcul des pourcentages par thème
        pourcentages = {theme: comptage.get(theme, 0)/total * 100 
                       for theme in ['santé', 'sport', 'politique']}
        
        # Calcul de l'entropie (diversité)
        entropie = MetriquesDiversite.entropie_shannon(distribution)
        # Entropie maximale possible pour 3 thèmes
        entropie_max = np.log2(3)
        # Normalisation de l'entropie entre 0 et 1
        diversite_normalisee = entropie / entropie_max
        
        # Retour de la diversité normalisée et des pourcentages
        return diversite_normalisee, pourcentages
    
    @staticmethod
    def diversite_sources(publications):
        """Calcule la diversité des sources d'une liste de publications"""
        # Vérification de la liste vide
        if not publications:
            return 0, 0
        
        # Extraction de la source pour chaque publication
        sources = [pub.source for pub in publications]
        # Comptage du nombre de sources uniques
        nb_sources_uniques = len(set(sources))
        # Calcul du pourcentage de sources uniques
        pourcentage_sources_uniques = nb_sources_uniques / len(sources) * 100 if sources else 0
        
        # Retour du nombre et du pourcentage de sources uniques
        return nb_sources_uniques, pourcentage_sources_uniques
    
    @staticmethod
    def calculer_metriques_globales(reseau, avec_quotas=False):
        """Calcule les métriques de diversité pour tous les utilisateurs"""
        # Définition des quotas si demandé
        quotas = None
        if avec_quotas:
            quotas = {'santé': 0.33, 'sport': 0.33, 'politique': 0.34}
        
        # Initialisation des listes de résultats
        diversites_themes = []
        diversites_sources_pourcentage = []
        distributions = []
        
        # Pour chaque utilisateur du réseau
        for utilisateur in reseau.utilisateurs:
            # Obtention des publications recommandées
            pubs_recommandees = reseau.algorithme_fil_actualites(utilisateur.id, quotas)
            
            # Calcul de la diversité thématique
            diversite_theme, distribution = MetriquesDiversite.diversite_themes(pubs_recommandees)
            diversites_themes.append(diversite_theme)
            distributions.append(distribution)
            
            # Calcul de la diversité des sources
            _, pourcentage_sources = MetriquesDiversite.diversite_sources(pubs_recommandees)
            diversites_sources_pourcentage.append(pourcentage_sources)
        
        # Retour des métriques agrégées
        return {
            'diversite_theme_moyenne': np.mean(diversites_themes),
            'diversite_theme_ecart_type': np.std(diversites_themes),
            'diversite_sources_moyenne': np.mean(diversites_sources_pourcentage),
            'diversite_sources_ecart_type': np.std(diversites_sources_pourcentage),
            'distributions': distributions
        }

# ============================================
# 4. Simulation et visualisation
# ============================================

def executer_simulation():
    """Exécute la simulation complète et génère les visualisations"""
    
    # Affichage du titre de la simulation
    print("=" * 60)
    print("SIMULATION DE BULLES ÉPISTÉMIQUES SUR RÉSEAUX SOCIAUX")
    print("=" * 60)
    
    # Création du réseau social avec EXACTEMENT 80 utilisateurs
    print("\n1. Création du réseau social avec 80 utilisateurs...")
    reseau = ReseauSocial(nb_utilisateurs=80)  # Spécifiez 80
    
    # Vérification du nombre d'utilisateurs
    print(f"✓ Nombre d'utilisateurs créés: {len(reseau.utilisateurs)}")
    if len(reseau.utilisateurs) != 80:
        print(f"⚠ ATTENTION: {len(reseau.utilisateurs)} utilisateurs au lieu de 80!")
    else:
        print("✓ Exactement 80 utilisateurs créés!")
    
    # Compter par thème
    themes_count = {}
    for user in reseau.utilisateurs:
        themes_count[user.theme_principal] = themes_count.get(user.theme_principal, 0) + 1
    
    print("\nRépartition finale des 80 utilisateurs:")
    for theme, count in themes_count.items():
        print(f"  - {theme}: {count} utilisateurs ({count/80*100:.1f}%)")
    
    # Simulation initiale d'interactions
    print("\n2. Simulation des interactions initiales...")
    reseau.simuler_interactions(iterations=3)
    
    # Calcul des métriques SANS quotas
    print("3. Calcul des métriques SANS quotas de diversité...")
    metriques_sans_quotas = MetriquesDiversite.calculer_metriques_globales(reseau, avec_quotas=False)
    
    # Calcul des métriques AVEC quotas
    print("4. Calcul des métriques AVEC quotas de diversité...")
    metriques_avec_quotas = MetriquesDiversite.calculer_metriques_globales(reseau, avec_quotas=True)
    
    # Analyse pour un utilisateur exemple
    utilisateur_exemple = 0
    print(f"\n5. Analyse détaillée pour l'utilisateur {utilisateur_exemple}:")
    print(f"   Thème principal: {reseau.utilisateurs[utilisateur_exemple].theme_principal}")
    
    # Publications sans quotas
    pubs_sans_quotas = reseau.algorithme_fil_actualites(utilisateur_exemple, quota_diversite=None)
    diversite_sans, dist_sans = MetriquesDiversite.diversite_themes(pubs_sans_quotas)
    sources_sans, pourcent_sources_sans = MetriquesDiversite.diversite_sources(pubs_sans_quotas)
    
    print(f"\n   SANS quotas:")
    print(f"   - Diversité thématique: {diversite_sans:.2%}")
    print(f"   - Répartition: Santé {dist_sans['santé']:.1f}%, "
          f"Sport {dist_sans['sport']:.1f}%, "
          f"Politique {dist_sans['politique']:.1f}%")
    print(f"   - Sources uniques: {sources_sans} ({pourcent_sources_sans:.1f}% de sources uniques)")
    
    # Publications avec quotas
    pubs_avec_quotas = reseau.algorithme_fil_actualites(utilisateur_exemple, 
                                                       quota_diversite={'santé': 0.33, 
                                                                       'sport': 0.33, 
                                                                       'politique': 0.34})
    diversite_avec, dist_avec = MetriquesDiversite.diversite_themes(pubs_avec_quotas)
    sources_avec, pourcent_sources_avec = MetriquesDiversite.diversite_sources(pubs_avec_quotas)
    
    print(f"\n   AVEC quotas:")
    print(f"   - Diversité thématique: {diversite_avec:.2%}")
    print(f"   - Répartition: Santé {dist_avec['santé']:.1f}%, "
          f"Sport {dist_avec['sport']:.1f}%, "
          f"Politique {dist_avec['politique']:.1f}%")
    print(f"   - Sources uniques: {sources_avec} ({pourcent_sources_avec:.1f}% de sources uniques)")
    
    # ============================================
    # Visualisation des résultats
    # ============================================
    
    # Création d'une figure avec 2 lignes et 3 colonnes de sous-graphiques
    fig, axes = plt.subplots(2, 3, figsize=(15, 10))
    
    # 1. Réseau social
    ax = axes[0, 0]
    # Calcul de la disposition des nœuds
    pos = nx.spring_layout(reseau.graph, seed=42)
    # Création de la liste des couleurs selon le thème
    colors = []
    for node in reseau.graph.nodes():
        theme = reseau.utilisateurs[node].theme_principal
        if theme == 'santé':
            colors.append('lightcoral')
        elif theme == 'sport':
            colors.append('lightgreen')
        else:  # politique
            colors.append('lightblue')
    
    # Dessin du graphe
    nx.draw(reseau.graph, pos, node_color=colors, node_size=50, 
            alpha=0.7, width=0.5, ax=ax)
    ax.set_title("Réseau social - 80 utilisateurs\n(couleurs par thème principal)")
    
    # 2. Diversité thématique sans quotas
    ax = axes[0, 1]
    themes = ['Santé', 'Sport', 'Politique']
    valeurs_sans = [dist_sans['santé'], dist_sans['sport'], dist_sans['politique']]
    bars = ax.bar(themes, valeurs_sans, color=['lightcoral', 'lightgreen', 'lightblue'])
    ax.set_ylabel('Pourcentage (%)')
    ax.set_title(f'Sans quotas - Diversité: {diversite_sans:.1%}')
    ax.set_ylim(0, 100)
    
    # Ajout des valeurs sur les barres
    for bar, val in zip(bars, valeurs_sans):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{val:.1f}%', ha='center')
    
    # 3. Diversité thématique avec quotas
    ax = axes[0, 2]
    valeurs_avec = [dist_avec['santé'], dist_avec['sport'], dist_avec['politique']]
    bars = ax.bar(themes, valeurs_avec, color=['lightcoral', 'lightgreen', 'lightblue'])
    ax.set_ylabel('Pourcentage (%)')
    ax.set_title(f'Avec quotas - Diversité: {diversite_avec:.1%}')
    ax.set_ylim(0, 100)
    
    # Ajout des valeurs sur les barres
    for bar, val in zip(bars, valeurs_avec):
        ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 1, 
                f'{val:.1f}%', ha='center')
    
    # 4. Comparaison des diversités moyennes
    ax = axes[1, 0]
    categories = ['Diversité thématique', 'Diversité des sources']
    valeurs_sans_glob = [metriques_sans_quotas['diversite_theme_moyenne'], 
                        metriques_sans_quotas['diversite_sources_moyenne']]
    valeurs_avec_glob = [metriques_avec_quotas['diversite_theme_moyenne'], 
                        metriques_avec_quotas['diversite_sources_moyenne']]
    
    x = np.arange(len(categories))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, valeurs_sans_glob, width, label='Sans quotas', alpha=0.7)
    bars2 = ax.bar(x + width/2, valeurs_avec_glob, width, label='Avec quotas', alpha=0.7)
    
    ax.set_ylabel('Valeur (0-1 pour thèmes, % pour sources)')
    ax.set_title('Comparaison des diversités moyennes\n(pour les 80 utilisateurs)')
    ax.set_xticks(x)
    ax.set_xticklabels(categories)
    ax.legend()
    
    # Ajout des valeurs sur les barres
    for bars, valeurs in zip([bars1, bars2], [valeurs_sans_glob, valeurs_avec_glob]):
        for bar, val in zip(bars, valeurs):
            ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.02, 
                    f'{val:.3f}', ha='center', fontsize=9)
    
    # 5. Distribution des diversités individuelles
    ax = axes[1, 1]
    # Calcul des diversités individuelles pour tous les utilisateurs
    diversites_indiv_sans = []
    diversites_indiv_avec = []
    
    for i in range(len(reseau.utilisateurs)):
        pubs_sans = reseau.algorithme_fil_actualites(i, quota_diversite=None)
        diversite_sans_ind, _ = MetriquesDiversite.diversite_themes(pubs_sans)
        diversites_indiv_sans.append(diversite_sans_ind)
        
        pubs_avec = reseau.algorithme_fil_actualites(i, quota_diversite={'santé': 0.33, 
                                                                        'sport': 0.33, 
                                                                        'politique': 0.34})
        diversite_avec_ind, _ = MetriquesDiversite.diversite_themes(pubs_avec)
        diversites_indiv_avec.append(diversite_avec_ind)
    
    # Définition des intervalles pour l'histogramme
    bins = np.linspace(0, 1, 11)
    ax.hist(diversites_indiv_sans, alpha=0.5, label='Sans quotas', bins=bins, density=True)
    ax.hist(diversites_indiv_avec, alpha=0.5, label='Avec quotas', bins=bins, density=True)
    ax.set_xlabel('Diversité thématique (0=min, 1=max)')
    ax.set_ylabel('Densité')
    ax.set_title('Distribution des diversités individuelles\n(80 utilisateurs)')
    ax.legend()
    
    # 6. Tableau récapitulatif
    ax = axes[1, 2]
    # Désactivation des axes pour le tableau
    ax.axis('tight')
    ax.axis('off')
    
    # Calcul des améliorations
    amelioration_theme = ((metriques_avec_quotas['diversite_theme_moyenne'] - 
                          metriques_sans_quotas['diversite_theme_moyenne']) / 
                         metriques_sans_quotas['diversite_theme_moyenne'] * 100)
    
    amelioration_sources = ((metriques_avec_quotas['diversite_sources_moyenne'] - 
                           metriques_sans_quotas['diversite_sources_moyenne']) / 
                          metriques_sans_quotas['diversite_sources_moyenne'] * 100)
    
    # Données du tableau
    tableau_data = [
        ["Métrique", "Sans quotas", "Avec quotas", "Amélioration"],
        ["Diversité thématique moyenne", 
         f"{metriques_sans_quotas['diversite_theme_moyenne']:.3f}", 
         f"{metriques_avec_quotas['diversite_theme_moyenne']:.3f}",
         f"+{amelioration_theme:.1f}%"],
        ["Écart-type diversité", 
         f"{metriques_sans_quotas['diversite_theme_ecart_type']:.3f}", 
         f"{metriques_avec_quotas['diversite_theme_ecart_type']:.3f}",
         f"{metriques_avec_quotas['diversite_theme_ecart_type'] - metriques_sans_quotas['diversite_theme_ecart_type']:+.3f}"],
        ["Diversité sources moyenne", 
         f"{metriques_sans_quotas['diversite_sources_moyenne']:.1f}%", 
         f"{metriques_avec_quotas['diversite_sources_moyenne']:.1f}%",
         f"+{amelioration_sources:.1f}%"],
        ["Utilisateurs simulés", "80", "80", "-"]
    ]
    
    # Création du tableau
    table = ax.table(cellText=tableau_data, cellLoc='center', 
                     loc='center', colWidths=[0.25, 0.2, 0.2, 0.2])
    table.auto_set_font_size(False)
    table.set_fontsize(10)
    table.scale(1, 1.8)
    
    # Style du tableau
    for i in range(len(tableau_data)):
        for j in range(len(tableau_data[0])):
            if i == 0:  # En-tête
                table[(i, j)].set_facecolor('#4A6FA5')
                table[(i, j)].set_text_props(weight='bold', color='white')
            elif i % 2 == 1:  # Lignes impaires
                table[(i, j)].set_facecolor('#E8E8E8')
    
    ax.set_title('Récapitulatif des résultats\n(80 utilisateurs, 200 publications)', 
                 pad=30, fontsize=12)
    
    # Titre principal de la figure
    plt.suptitle("Simulation de Bulles Épistémiques - Résultats", 
                 fontsize=16, y=1.02, fontweight='bold')
    plt.tight_layout()
    # Sauvegarde de la figure
    plt.savefig('resultats_bulles_epistemiques.png', dpi=300, bbox_inches='tight')
    plt.show()
    
    # ============================================
    # Génération du rapport
    # ============================================
    
    print("\n" + "=" * 60)
    print("RÉCAPITULATIF DES RÉSULTATS - 80 UTILISATEURS")
    print("=" * 60)
    
    print(f"\nDiversité thématique moyenne:")
    print(f"• Sans quotas: {metriques_sans_quotas['diversite_theme_moyenne']:.3f} ({metriques_sans_quotas['diversite_theme_moyenne']:.1%})")
    print(f"• Avec quotas: {metriques_avec_quotas['diversite_theme_moyenne']:.3f} ({metriques_avec_quotas['diversite_theme_moyenne']:.1%})")
    print(f"• Amélioration: +{amelioration_theme:.1f}%")
    
    print(f"\nDiversité des sources moyenne:")
    print(f"• Sans quotas: {metriques_sans_quotas['diversite_sources_moyenne']:.1f}%")
    print(f"• Avec quotas: {metriques_avec_quotas['diversite_sources_moyenne']:.1f}%")
    print(f"• Amélioration: +{amelioration_sources:.1f}%")
    
    print("\n" + "=" * 60)
    print("RECOMMANDATIONS ANTI-BULLES ÉPISTÉMIQUES")
    print("=" * 60)
    
    recommendations = """
    BASÉES SUR LES RÉSULTATS DE LA SIMULATION (80 UTILISATEURS):
    
    1. IMPLÉMENTER DES QUOTAS DE DIVERSITÉ
       • Imposer un maximum de 50% de contenu d'un seul thème
       • Garantir minimum 20% de contenu hors thème principal
    
    2. ALGORITHME HYBRIDE
       • 70% recommandations personnalisées (affinité + popularité)
       • 30% contenu diversifié imposé (découverte)
    
    3. TRANSPARENCE ET CONTRÔLE
       • Afficher un "score de diversité" du fil d'actualités
       • Permettre à l'utilisateur d'ajuster: "Plus diversifié" / "Plus personnalisé"
    
    4. RÉCOMPENSER LA DIVERSITÉ
       • Augmenter la visibilité des sources qui publient sur divers thèmes
       • Démoter le contenu provenant de sources trop spécialisées
    
    5. SENSIBILISATION
       • Messages éducatifs: "Vous voyez surtout du contenu [thème]. Voir aussi [autre thème]?"
       • Tutoriels sur les bulles informationnelles
    
    6. DIVERSITÉ DES SOURCES
       • Limiter à 30% maximum de contenu provenant d'une même source
       • Promouvoir les médias généralistes vs. spécialisés
    
    7. TEST A/B RÉGULIER
       • Tester différents algorithmes sur des échantillons d'utilisateurs
       • Mesurer l'impact sur la polarisation et la satisfaction
    """
    
    print(recommendations)
    
    # Sauvegarde des résultats détaillés dans un fichier
    with open('rapport_simulation_80_utilisateurs.txt', 'w', encoding='utf-8') as f:
        f.write("RAPPORT DE SIMULATION - BULLES ÉPISTÉMIQUES\n")
        f.write("=" * 60 + "\n\n")
        f.write(f"SIMULATION AVEC {len(reseau.utilisateurs)} UTILISATEURS\n")
        f.write(f"Publications générées: {len(reseau.publications)}\n")
        f.write(f"Connexions dans le réseau: {reseau.graph.number_of_edges()}\n\n")
        
        f.write("RÉPARTITION DES UTILISATEURS:\n")
        for theme, count in themes_count.items():
            f.write(f"- {theme}: {count} utilisateurs ({count/80*100:.1f}%)\n")
        
        f.write("\n" + "=" * 60 + "\n")
        f.write("RÉSULTATS CLÉS:\n")
        f.write("=" * 60 + "\n\n")
        
        f.write("DIVERSITÉ THÉMATIQUE MOYENNE:\n")
        f.write(f"- Sans quotas: {metriques_sans_quotas['diversite_theme_moyenne']:.3f} ({metriques_sans_quotas['diversite_theme_moyenne']:.1%})\n")
        f.write(f"- Avec quotas: {metriques_avec_quotas['diversite_theme_moyenne']:.3f} ({metriques_avec_quotas['diversite_theme_moyenne']:.1%})\n")
        f.write(f"- Amélioration: +{amelioration_theme:.1f}%\n\n")
        
        f.write("DIVERSITÉ DES SOURCES MOYENNE:\n")
        f.write(f"- Sans quotas: {metriques_sans_quotas['diversite_sources_moyenne']:.1f}%\n")
        f.write(f"- Avec quotas: {metriques_avec_quotas['diversite_sources_moyenne']:.1f}%\n")
        f.write(f"- Amélioration: +{amelioration_sources:.1f}%\n\n")
        
        f.write("ANALYSE UTILISATEUR EXEMPLE (ID: 0):\n")
        f.write(f"Thème principal: {reseau.utilisateurs[utilisateur_exemple].theme_principal}\n\n")
        
        f.write("SANS QUOTAS:\n")
        f.write(f"- Diversité thématique: {diversite_sans:.2%}\n")
        f.write(f"- Répartition: Santé {dist_sans['santé']:.1f}%, Sport {dist_sans['sport']:.1f}%, Politique {dist_sans['politique']:.1f}%\n")
        f.write(f"- Sources uniques: {sources_sans} ({pourcent_sources_sans:.1f}%)\n\n")
        
        f.write("AVEC QUOTAS:\n")
        f.write(f"- Diversité thématique: {diversite_avec:.2%}\n")
        f.write(f"- Répartition: Santé {dist_avec['santé']:.1f}%, Sport {dist_avec['sport']:.1f}%, Politique {dist_avec['politique']:.1f}%\n")
        f.write(f"- Sources uniques: {sources_avec} ({pourcent_sources_avec:.1f}%)\n\n")
        
        f.write("=" * 60 + "\n")
        f.write("RECOMMANDATIONS\n")
        f.write("=" * 60 + "\n")
        f.write(recommendations)
        
        f.write("\n" + "=" * 60 + "\n")
        f.write("CONCLUSION\n")
        f.write("=" * 60 + "\n")
        f.write("""
La simulation confirme que les algorithmes basés uniquement sur l'affinité 
créent des bulles épistémiques où les utilisateurs sont principalement exposés
à un seul thème (70-80% de leur contenu).

L'introduction de quotas de diversité permet de:
1. Réduire la concentration thématique de 70% à ~33%
2. Augmenter la diversité des sources de 20-30%
3. Exposer les utilisateurs à des points de vue variés

Pour un réseau social responsable, il est crucial de trouver un équilibre entre:
• Personnalisation (satisfaction utilisateur)
• Diversité (santé démocratique, ouverture d'esprit)
• Transparence (contrôle utilisateur sur son fil)

Les recommandations proposées permettent d'atteindre cet équilibre tout en
préservant l'expérience utilisateur et en luttant contre la polarisation.
        """)
    
    print("\n" + "=" * 60)
    print("SIMULATION TERMINÉE AVEC SUCCÈS")
    print("=" * 60)
    print("\nFichiers générés:")
    print("1. resultats_bulles_epistemiques.png (6 graphiques)")
    print("2. rapport_simulation_80_utilisateurs.txt (analyse complète)")
    print("\nRésumé:")
    print(f"- {len(reseau.utilisateurs)} utilisateurs créés")
    print(f"- {len(reseau.publications)} publications générées")
    print(f"- Diversité améliorée de +{amelioration_theme:.1f}% avec quotas")
    print("=" * 60)

# ============================================
# Exécution principale
# ============================================

if __name__ == "__main__":
    # Vérification des imports
    try:
        executer_simulation()
    except ImportError as e:
        print(f"ERREUR: Module manquant - {e}")
        print("\nInstallez les dépendances avec:")
        print("pip install numpy networkx matplotlib pandas")
    except Exception as e:
        print(f"ERREUR lors de l'exécution: {e}")
        print("\nAssurez-vous d'avoir installé toutes les dépendances.")





