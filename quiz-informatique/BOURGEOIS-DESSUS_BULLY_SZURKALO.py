# V11

"""Application graphique de quiz QCM sur l'histoire et les figures de l'informatique.

Permet de saisir un nom de joueur, de choisir une catégorie de questions ou un
mélange aléatoire, de répondre à des QCM dans un temps imparti, d'obtenir une
appréciation et de sauvegarder le classement en JSON et en fichier texte (.txt).
"""

import json
import os
import random
import time
import tkinter as tk
from tkinter import messagebox, ttk

TEMPS_PAR_QUESTION = 30
dossier_script = os.path.dirname(os.path.abspath(__file__))
FICHIER_CLASSEMENT = os.path.join(dossier_script, "scores.json")
FICHIER_CLASSEMENT_TXT = os.path.join(dossier_script, "scores.txt")
COULEUR_FOND = "#ff0000"
COULEUR_TEXTE = "#48ff00"
COULEUR_ACCENT = "#4263eb"

QUESTIONS = {
    "Charles Babbage": [
        {
            "question": "Quelle machine mécanique pionnière Charles Babbage a-t-il conçue pour calculer des tables polynômiales ?",
            "choix": ["La machine analytique", "La machine différentielle", "L'ENIAC", "L'Altair 8800"],
            "reponse": 1,
        },
        {
            "question": "Quel est le nom de la machine programmable plus complexe imaginée par Babbage ?",
            "choix": ["La machine analytique", "Le Colossus", "L'EDVAC", "Le Z3"],
            "reponse": 0,
        },
        {
            "question": "Quel composant de stockage de données Babbage avait-il prévu pour sa machine analytique ?",
            "choix": ["Le disque dur", "Le magasin", "La mémoire flash", "Le moulin"],
            "reponse": 1,
        },
        {
            "question": "Comment Babbage appelait-il l'unité de calcul centrale de sa machine analytique ?",
            "choix": ["Le processeur", "L'accumulateur", "Le moulin", "L'unité arithmétique"],
            "reponse": 2,
        },
        {
            "question": "Quel système d'entrée-sortie Babbage envisageait-il d'utiliser, inspiré des métiers à tisser ?",
            "choix": [
                "Des disques magnétiques",
                "Des bandes magnétiques",
                "Des disques optiques",
                "Des cartes perforées",
            ],
            "reponse": 3,
        },
        {
            "question": "Quelle mathématicienne a écrit le premier algorithme destiné à la machine analytique ?",
            "choix": ["Ada Lovelace", "Hedy Lamarr", "Grace Hopper", "Margaret Hamilton"],
            "reponse": 0,
        },
        {
            "question": "En quelle année Babbage a-t-il présenté les plans initiaux de sa machine différentielle ?",
            "choix": ["1792", "1822", "1850", "1901"],
            "reponse": 1,
        },
        {
            "question": "Pourquoi la machine analytique n'a-t-elle pas été entièrement construite de son vivant ?",
            "choix": [
                "Un manque total d'intérêt scientifique",
                "L'interdiction formelle de la reine",
                "Des contraintes techniques et un arrêt du financement",
                "La destruction des plans par un incendie",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel gouvernement a initialement financé les travaux de Babbage sur la machine différentielle ?",
            "choix": [
                "Le gouvernement britannique",
                "Le gouvernement français",
                "Le gouvernement américain",
                "L'Empire allemand",
            ],
            "reponse": 0,
        },
        {
            "question": "Quelle institution conserve aujourd'hui les fragments et prototypes de la machine de Babbage ?",
            "choix": [
                "Le Louvre",
                "Le Smithsonian Institution",
                "Le Deutsches Museum",
                "Le Science Museum de Londres",
            ],
            "reponse": 3,
        },
    ],
    "John Von Neumann": [
        {
            "question": "Quel modèle architectural d'ordinateur est associé à John Von Neumann ?",
            "choix": [
                "L'architecture de Harvard",
                "L'architecture de Von Neumann",
                "L'architecture quantique",
                "L'architecture distribuée",
            ],
            "reponse": 1,
        },
        {
            "question": "Quel composant exécute les opérations arithmétiques et logiques dans ce modèle ?",
            "choix": [
                "L'unité de contrôle",
                "La mémoire centrale",
                "L'unité arithmétique et logique",
                "Le bus d'adresse",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel projet informatique militaire de la Seconde Guerre mondiale Von Neumann a-t-il rejoint ?",
            "choix": [
                "L'ENIAC et l'EDVAC",
                "Le projet Apollo",
                "Le projet Manhattan uniquement",
                "Le projet Colossus",
            ],
            "reponse": 0,
        },
        {
            "question": "Quel concept mathématique de machines capables de se reproduire Von Neumann a-t-il formalisé ?",
            "choix": [
                "Les réseaux de neurones",
                "Les automates cellulaires auto-reproducteurs",
                "La théorie des graphes",
                "Le calcul matriciel pur",
            ],
            "reponse": 1,
        },
        {
            "question": "De quel projet scientifique majeur lié à l'arme nucléaire Von Neumann était-il l'un des principaux mathématiciens ?",
            "choix": ["Le projet Orion", "Le projet Manhattan", "Le projet Vanguard", "Le projet Enola"],
            "reponse": 1,
        },
        {
            "question": "Comment nomme-t-on le goulot d'étranglement entre le processeur et la mémoire dans cette architecture ?",
            "choix": [
                "Le goulet de Von Neumann",
                "La barrière de Turing",
                "Le goulot d'étranglement de Von Neumann",
                "La limite de Moore",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel autre domaine scientifique majeur Von Neumann a-t-il cofondé en 1944 avec Oskar Morgenstern ?",
            "choix": [
                "La théorie des jeux",
                "La cybernétique",
                "L'intelligence artificielle",
                "La cryptographie moderne",
            ],
            "reponse": 0,
        },
        {
            "question": "Quel institut prestigieux du New Jersey Von Neumann a-t-il rejoint en 1933 ?",
            "choix": ["Le MIT", "Harvard", "Stanford", "L'Institute for Advanced Study (IAS)"],
            "reponse": 3,
        },
        {
            "question": "Quelle est la nationalité d'origine de John Von Neumann avant sa naturalisation américaine ?",
            "choix": ["Allemande", "Hongroise", "Autrichienne", "Polonaise"],
            "reponse": 1,
        },
        {
            "question": "Que contient principalement la mémoire dans l'architecture de Von Neumann ?",
            "choix": [
                "Uniquement les données",
                "Uniquement les instructions",
                "À la fois les données et les instructions",
                "Le système d'exploitation",
            ],
            "reponse": 2,
        },
    ],
    "Hedy Lamarr": [
        {
            "question": "Quelle invention majeure, brevetée avec George Antheil, doit-on à Hedy Lamarr ?",
            "choix": [
                "Le premier transistor",
                "Le système d'étalement de spectre par saut de fréquence",
                "Le premier langage de programmation",
                "La souris d'ordinateur",
            ],
            "reponse": 1,
        },
        {
            "question": "Quel était le métier principal de Hedy Lamarr en dehors de ses travaux scientifiques ?",
            "choix": [
                "Actrice de cinéma",
                "Mathématicienne universitaire",
                "Ingénieure en aéronautique",
                "Cryptologue militaire",
            ],
            "reponse": 0,
        },
        {
            "question": "En quelle année Hedy Lamarr et George Antheil ont-ils déposé leur brevet pour le système de communication secret ?",
            "choix": ["1918", "1939", "1942", "1955"],
            "reponse": 2,
        },
        {
            "question": "Quel principe musical inspirait le mécanisme de saut de fréquence breveté ?",
            "choix": [
                "Les notes d'une partition de violon",
                "Les battements d'un tambour",
                "Les fréquences d'un diapason",
                "Les touches d'un piano",
            ],
            "reponse": 3,
        },
        {
            "question": "De quel pays d'origine Hedy Lamarr était-elle originaire avant d'émigrer aux États-Unis ?",
            "choix": ["L'Autriche", "La France", "L'Italie", "L'Allemagne"],
            "reponse": 0,
        },
        {
            "question": "Quel composant de guidage militaire l'invention de Lamarr visait-elle à protéger contre le brouillage ?",
            "choix": [
                "Les radars de défense",
                "Les torpilles radioguidées",
                "Les missiles balistiques",
                "Les transmissions sous-marines",
            ],
            "reponse": 1,
        },
        {
            "question": "Quelle distinction honorifique posthume a été décernée à Hedy Lamarr en 2014 ?",
            "choix": [
                "Le prix Nobel de physique",
                "La médaille Turing",
                "Son entrée au National Inventors Hall of Fame",
                "La médaille Fields",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel domaine technologique civil moderne découle directement de ce brevet ?",
            "choix": [
                "Les fibres optiques",
                "Les disques durs SSD",
                "Les écrans tactiles",
                "Les technologies Wi-Fi, Bluetooth et GPS",
            ],
            "reponse": 3,
        },
        {
            "question": "Comment l'armée américaine a-t-elle initialement accueilli le brevet de Lamarr pendant la Seconde Guerre mondiale ?",
            "choix": [
                "Il a été rejeté et ignoré à l'époque",
                "Il a été immédiatement adopté pour tous les navires",
                "Il a été classé secret-défense",
                "Il a été vendu aux Alliés britanniques",
            ],
            "reponse": 0,
        },
        {
            "question": "Quel film des années 1930 a propulsé Hedy Lamarr au rang d'icône internationale ?",
            "choix": ["Metropolis", "Extase (Ecstasy)", "Une étoile est née", "Casablanca"],
            "reponse": 1,
        },
    ],
    "Seymour Cray": [
        {
            "question": "Quel type d'ordinateurs Seymour Cray a-t-il révolutionné et contribué à populariser ?",
            "choix": [
                "Les ordinateurs portables",
                "Les supercalculateurs",
                "Les microcontrôleurs",
                "Les tablettes tactiles",
            ],
            "reponse": 1,
        },
        {
            "question": "Quel surnom donne-t-on souvent à Seymour Cray en raison de son rôle de pionnier ?",
            "choix": [
                "Le père du net",
                "Le sorcier de la Silicon Valley",
                "Le père des supercalculateurs",
                "Le roi des microprocesseurs",
            ],
            "reponse": 2,
        },
        {
            "question": "Quelle entreprise fondée par Seymour Cray en 1972 est devenue le symbole mondial du supercalculateur ?",
            "choix": ["Cray Research", "Control Data Corporation", "Silicon Graphics", "IBM"],
            "reponse": 0,
        },
        {
            "question": "Quelle innovation de refroidissement a-t-il introduite avec le Cray-2 ?",
            "choix": [
                "Des ventilateurs à azote liquide",
                "Des caloducs en cuivre massif",
                "Une climatisation par évaporation",
                "Un refroidissement par immersion dans un liquide fluoré",
            ],
            "reponse": 3,
        },
        {
            "question": "Quel supercalculateur lancé par sa société en 1976 est devenu le plus rapide du monde ?",
            "choix": ["Le Cray-2", "Le Cray-1", "L'ENIAC", "Le CDC 6600"],
            "reponse": 1,
        },
        {
            "question": "Dans quel laboratoire ou entreprise Cray a-t-il conçu ses premiers ordinateurs avant de fonder sa société ?",
            "choix": ["Control Data Corporation (CDC)", "Bell Labs", "Xerox PARC", "IBM Research"],
            "reponse": 0,
        },
        {
            "question": "Quelle particularité architecturale caractérisait les supercalculateurs de Cray ?",
            "choix": [
                "L'utilisation de tubes à vide",
                "L'architecture séquentielle pure",
                "Le traitement vectoriel et le parallélisme",
                "Le stockage sur cartes perforées",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel matériau Seymour Cray a-t-il largement privilégié dans ses premiers circuits avant le silicium ?",
            "choix": [
                "Le bois",
                "Le cuivre brut",
                "Le plastique rigide",
                "Le germanium puis l'arséniure de gallium",
            ],
            "reponse": 3,
        },
        {
            "question": "Quelle était la particularité physique de la forme du boîtier du Cray-1 ?",
            "choix": [
                "Une forme de sphère parfaite",
                "Une forme de banc semi-circulaire",
                "Une pyramide inversée",
                "Un cube géant transparent",
            ],
            "reponse": 1,
        },
        {
            "question": "Comment s'est achevée tragiquement la carrière de Seymour Cray en 1996 ?",
            "choix": [
                "Un accident de la route",
                "Une maladie professionnelle",
                "Un naufrage en mer",
                "Un accident d'avion",
            ],
            "reponse": 0,
        },
    ],
    "Gordon Moore": [
        {
            "question": "Que stipule la loi empirique de Gordon Moore formulée en 1965 ?",
            "choix": [
                "La vitesse des processeurs double chaque mois",
                "Le nombre de transistors sur une puce de même taille double régulièrement",
                "La consommation électrique diminue de moitié",
                "Le coût de fabrication est divisé par dix",
            ],
            "reponse": 1,
        },
        {
            "question": "Quelle entreprise majeure Gordon Moore a-t-il cofondée en 1968 ?",
            "choix": ["Microsoft", "Apple", "Intel", "IBM"],
            "reponse": 2,
        },
        {
            "question": "Quel microprocesseur révolutionnaire lancé par cette entreprise en 1971 a défini le standard moderne ?",
            "choix": ["L'Intel 4004", "Le Pentium II", "L'AMD K6", "Le MOS Technology 6502"],
            "reponse": 0,
        },
        {
            "question": "Quel poste de direction Gordon Moore a-t-il occupé chez Intel avant d'être président du conseil ?",
            "choix": [
                "Directeur du marketing",
                "Directeur financier",
                "Architecte logiciel",
                "Président-directeur général (PDG)",
            ],
            "reponse": 3,
        },
        {
            "question": "Quelle organisation philanthropique Gordon Moore et sa femme Betty ont-ils créée ?",
            "choix": [
                "La fondation Gates",
                "La Gordon and Betty Moore Foundation",
                "Le MIT Media Lab",
                "L'institut Pasteur",
            ],
            "reponse": 1,
        },
        {
            "question": "En quelle année Moore a-t-il ajusté sa loi pour estimer que le doublement se faisait tous les deux ans ?",
            "choix": ["1968", "1970", "1975", "1990"],
            "reponse": 2,
        },
        {
            "question": "Quelle distinction civile américaine suprême Gordon Moore a-t-il reçue en 2002 ?",
            "choix": [
                "La Médaille présidentielle de la Liberté",
                "Le prix Pulitzer",
                "La médaille nationale des arts",
                "La Légion d'honneur",
            ],
            "reponse": 0,
        },
        {
            "question": "Avant de cofonder Intel, dans quel laboratoire pionnier Moore a-t-il travaillé sur les semi-conducteurs ?",
            "choix": ["IBM Labs", "Xerox PARC", "Bell Labs", "Fairchild Semiconductor"],
            "reponse": 3,
        },
        {
            "question": "Quel matériau chimique fondamental pour l'électronique moderne était au cœur des travaux de Moore ?",
            "choix": ["Le carbone", "Le silicium", "L'aluminium", "Le fer"],
            "reponse": 1,
        },
        {
            "question": "Avec quel ingénieur et cofondateur d'Intel Moore a-t-il formulé sa loi ?",
            "choix": ["Bill Gates", "Steve Jobs", "Robert Noyce", "Alan Turing"],
            "reponse": 2,
        },
    ],
    "Hiroshi Ishiguro": [
        {
            "question": "Pour quel domaine de la robotique Hiroshi Ishiguro est-il mondialement connu ?",
            "choix": [
                "La création de robots androïdes ultra-réalistes",
                "Le développement de puces quantiques",
                "La conception de réseaux internet",
                "L'intelligence artificielle textuelle",
            ],
            "reponse": 0,
        },
        {
            "question": "Comment appelle-t-on l'androïde à son effigie exacte qu'il a conçu ?",
            "choix": ["Asimo", "Pepper", "Geminoid", "Sophia"],
            "reponse": 2,
        },
        {
            "question": "Quel est le nom de la série de robots gynoïdes très réalistes développés par son équipe ?",
            "choix": ["Robonaut", "Qrio", "HRP-4C", "Repliee"],
            "reponse": 3,
        },
        {
            "question": "Quel laboratoire ou université japonaise abrite les recherches d'Ishiguro ?",
            "choix": [
                "Université d'Osaka",
                "Université de Tokyo",
                "Université de Kyoto",
                "Institut de technologie de Tokyo",
            ],
            "reponse": 0,
        },
        {
            "question": "Quel matériau spécifique est largement utilisé sur les robots d'Ishiguro pour imiter la peau humaine ?",
            "choix": [
                "Du plastique dur",
                "Du métal chromé",
                "Du caoutchouc de silicone",
                "De la fibre de verre",
            ],
            "reponse": 2,
        },
        {
            "question": "Quel est l'objectif principal d'Ishiguro en créant des robots si proches des humains ?",
            "choix": [
                "Remplacer les travailleurs en usine",
                "Comprendre la nature humaine et étudier les interactions homme-robot",
                "Créer des armes autonomes",
                "Vendre des jouets grand public",
            ],
            "reponse": 1,
        },
        {
            "question": "Quel concept psychologique exploré par Ishiguro concerne le malaise face à un robot presque parfait ?",
            "choix": [
                "La claustrophobie",
                "Le syndrome d'Hubris",
                "L'effet Hawthorne",
                "La vallée de l'étrange (uncanny valley)",
            ],
            "reponse": 3,
        },
        {
            "question": "Quel type de technologie actionne souvent les micro-expressions faciales de ses androïdes ?",
            "choix": [
                "Des actionneurs pneumatiques",
                "Des moteurs à combustion",
                "Des élévateurs hydrauliques",
                "Des ressorts mécaniques",
            ],
            "reponse": 0,
        },
        {
            "question": "Dans quel pays Ishiguro mène-t-il principalement ses recherches ?",
            "choix": ["Aux États-Unis", "En Allemagne", "Au Japon", "En Corée du Sud"],
            "reponse": 2,
        },
        {
            "question": "Comment Ishiguro utilise-t-il parfois son double androïde Geminoid pour ses obligations ?",
            "choix": [
                "Il l'envoie faire ses courses",
                "Il le fait donner des conférences à distance à sa place",
                "Il le pilote pour des combats",
                "Il l'utilise comme mannequin",
            ],
            "reponse": 1,
        },
    ],
}

CATEGORIE_ALEATOIRE = "Mélange aléatoire total"
CATEGORIES = list(QUESTIONS) + [CATEGORIE_ALEATOIRE]
LETTRES_CHOIX = ["A", "B", "C", "D"]


class ApplicationQuestionnaire:
    """Gère l'interface Tkinter, le déroulement du quiz QCM, le minuteur et les scores."""

    def __init__(self, fenetre):
        """Initialise la fenêtre principale, les styles, les données et l'accueil.

        @param fenetre: (tk.Tk) fenêtre racine de l'application Tkinter.
        @return: (None)
        """
        self.fenetre = fenetre
        self.fenetre.title("Quiz QCM informatique")
        self.fenetre.geometry("820x640")
        self.fenetre.minsize(680, 540)
        self.fenetre.configure(bg=COULEUR_FOND)

        self.configurer_styles()

        self.conteneur = tk.Frame(fenetre, bg=COULEUR_FOND)
        self.conteneur.pack(fill="both", expand=True, padx=36, pady=28)

        self.tache_minuteur = None
        self.fichier_classement = FICHIER_CLASSEMENT
        self.fichier_classement_txt = FICHIER_CLASSEMENT_TXT
        self.fichier_classement_valide = True
        self.classement = self.charger_classement()
        self.afficher_accueil()

    def configurer_styles(self):
        """Configure l'apparence visuelle des widgets ttk.

        @return: (None)
        """
        style = ttk.Style()
        style.configure("TButton", font=("Segoe UI", 11), padding=(14, 9))
        style.configure("TEntry", font=("Segoe UI", 12), padding=8)
        style.configure("TCombobox", font=("Segoe UI", 12), padding=7)
        style.configure(
            ".Horizontal.TProgressbar",
            troughcolor="#00fff2",
            background=COULEUR_ACCENT,
        )

    def charger_classement(self):
        """Charge et vérifie le classement depuis le fichier JSON associé.

        @return: (dict) classement des scores indexé par catégorie.
        """
        if not os.path.exists(self.fichier_classement):
            return {}

        try:
            with open(self.fichier_classement, "r", encoding="utf-8") as fichier:
                contenu = fichier.read().strip()
            if contenu == "":
                return {}
            donnees = json.loads(contenu)
        except ValueError as erreur:
            self.fichier_classement_valide = False
            messagebox.showerror(
                "Fichier de classement invalide",
                f"Le fichier de classement ne peut pas être lu : {erreur}",
            )
            return {}

        if type(donnees) is dict:
            return donnees

        self.fichier_classement_valide = False
        messagebox.showerror(
            "Fichier de classement invalide",
            "Le fichier de scores n'a pas le bon format.",
        )
        return {}

    def effacer_ecran(self):
        """Annule le minuteur actif et détruit les widgets de la zone principale.

        @return: (None)
        """
        self.annuler_minuteur()
        enfants = self.conteneur.winfo_children()
        for composant in enfants:
            composant.destroy()

    def ajouter_titre(self, sous_titre):
        """Affiche l'en-tête principal de l'application et le sous-titre d'écran.

        @param sous_titre: (str) titre spécifique à l'écran affiché.
        @return: (None)
        """
        etiquette_jeu = tk.Label(
            self.conteneur,
            text="QUIZ QCM INFORMATIQUE",
            font=("Segoe UI", 12, "bold"),
            fg=COULEUR_ACCENT,
            bg=COULEUR_FOND,
        )
        etiquette_jeu.pack(anchor="w", pady=(0, 4))

        etiquette_sous_titre = tk.Label(
            self.conteneur,
            text=sous_titre,
            font=("Segoe UI", 24, "bold"),
            fg=COULEUR_TEXTE,
            bg=COULEUR_FOND,
        )
        etiquette_sous_titre.pack(anchor="w", pady=(0, 22))

    def afficher_accueil(self):
        """Affiche l'écran d'accueil avec saisie du nom et choix de catégorie.

        @return: (None)
        """
        self.effacer_ecran()
        self.ajouter_titre("Prêt à relever le défi ?")

        carte = tk.Frame(self.conteneur, bg="white", padx=28, pady=26)
        carte.pack(fill="x")

        self.creer_formulaire_accueil(carte)
        self.creer_boutons_accueil(carte)
        self.fenetre.bind("<Return>", self.demarrer_depuis_entree)

    def creer_formulaire_accueil(self, carte):
        """Crée le champ de nom, la liste de catégories et les messages de l'accueil.

        @param carte: (tk.Frame) conteneur blanc de l'écran d'accueil.
        @return: (None)
        """
        etiquette_nom = tk.Label(
            carte,
            text="Ton nom",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
        )
        etiquette_nom.pack(anchor="w")

        self.champ_nom = ttk.Entry(carte)
        self.champ_nom.pack(fill="x", pady=(7, 18))
        self.champ_nom.focus_set()

        etiquette_categorie = tk.Label(
            carte,
            text="Choisis une catégorie",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
        )
        etiquette_categorie.pack(anchor="w")

        self.choix_categorie = ttk.Combobox(
            carte, values=CATEGORIES, state="readonly"
        )
        self.choix_categorie.current(0)
        self.choix_categorie.pack(fill="x", pady=(7, 8))

        etiquette_regle = tk.Label(
            carte,
            text=(
                f"Tu auras {TEMPS_PAR_QUESTION} secondes pour répondre "
                "à chaque question QCM."
            ),
            font=("Segoe UI", 10),
            fg="#333333",
            bg="white",
        )
        etiquette_regle.pack(anchor="w", pady=(4, 18))

        self.message_accueil = tk.Label(
            carte, text="", font=("Segoe UI", 10), fg="#d400ff", bg="white"
        )
        self.message_accueil.pack(anchor="w", pady=(0, 8))

    def creer_boutons_accueil(self, carte):
        """Crée les boutons pour lancer le quiz ou consulter le classement.

        @param carte: (tk.Frame) conteneur blanc de l'écran d'accueil.
        @return: (None)
        """
        bouton_commencer = ttk.Button(
            carte, text="Commencer le quiz", command=self.demarrer_quiz
        )
        bouton_commencer.pack(anchor="e")

        bouton_classement = ttk.Button(
            carte, text="Voir le classement", command=self.afficher_classement
        )
        bouton_classement.pack(anchor="e", pady=(8, 0))

    def demarrer_depuis_entree(self, _evenement):
        """Déclenche le démarrage du quiz lorsque la touche Entrée est pressée.

        @param _evenement: (tk.Event) événement clavier Tkinter ignoré.
        @return: (None)
        """
        if hasattr(self, "champ_nom"):
            self.demarrer_quiz()

    def melanger_choix_question(self, question_qcm):
        """Retourne une copie d'une question QCM avec les choix mélangés.

        @param question_qcm: (dict) question d'origine avec choix et réponse.
        @return: (dict) nouvelle question avec les choix dans un ordre aléatoire.
        """
        choix_copie = []
        for proposition in question_qcm["choix"]:
            choix_copie.append(proposition)

        bonne_reponse_texte = question_qcm["choix"][question_qcm["reponse"]]
        random.shuffle(choix_copie)

        nouvel_indice = 0
        index_recherche = 0
        while index_recherche < len(choix_copie):
            if choix_copie[index_recherche] == bonne_reponse_texte:
                nouvel_indice = index_recherche
                break
            index_recherche = index_recherche + 1

        return {
            "question": question_qcm["question"],
            "choix": choix_copie,
            "reponse": nouvel_indice,
        }

    def preparer_questions(self, categorie):
        """Construit et mélange les questions et leurs choix selon la catégorie.

        @param categorie: (str) catégorie sélectionnée ou mélange aléatoire.
        @return: (list) liste mélangée de dictionnaires de questions QCM.
        """
        liste_questions = []
        if categorie == CATEGORIE_ALEATOIRE:
            for questions_categorie in QUESTIONS.values():
                for question_qcm in questions_categorie:
                    qcm_melange = self.melanger_choix_question(question_qcm)
                    liste_questions.append(qcm_melange)
        else:
            for question_qcm in QUESTIONS[categorie]:
                qcm_melange = self.melanger_choix_question(question_qcm)
                liste_questions.append(qcm_melange)

        random.shuffle(liste_questions)
        return liste_questions

    def pseudo_deja_pris(self, nom, categorie):
        """Vérifie si un pseudo est déjà enregistré dans le classement de la catégorie.

        @param nom: (str) pseudo nettoyé saisi par le joueur.
        @param categorie: (str) catégorie sélectionnée pour la partie.
        @return: (bool) True si le pseudo existe déjà, False sinon.
        """
        scores_categorie = self.classement.get(categorie, [])
        nom_minuscule = nom.lower()

        for resultat in scores_categorie:
            nom_enregistre = resultat["nom"].lower()
            if nom_enregistre == nom_minuscule:
                return True

        return False

    def demarrer_quiz(self):
        """Valide le nom du joueur, prépare la liste de questions et lance le quiz.

        @return: (None)
        """
        nom_saisi = self.champ_nom.get()
        nom_nettoye = nom_saisi.strip()
        nom_ok = self.nom_est_valide(nom_nettoye)

        if not nom_ok:
            self.message_accueil.config(
                text=(
                    "Nom invalide : 3 à 20 lettres/chiffres, "
                    "commençant par une lettre."
                )
            )
            return

        categorie_choisie = self.choix_categorie.get()
        if self.pseudo_deja_pris(nom_nettoye, categorie_choisie):
            self.message_accueil.config(
                text="Ce pseudo est déjà pris dans cette catégorie."
            )
            return

        self.nom = nom_nettoye
        self.categorie = categorie_choisie
        self.questions = self.preparer_questions(self.categorie)
        self.score = 0
        self.indice = 0
        self.score_enregistre = False
        self.afficher_question()

    def nom_est_valide(self, nom):
        """Vérifie qu'un nom comporte 3 à 20 caractères alphanumériques et débute par une lettre.

        @param nom: (str) nom saisi par l'utilisateur.
        @return: (bool) True si le nom respecte les critères, False sinon.
        """
        if len(nom) < 3:
            return False
        if len(nom) > 20:
            return False
        if not nom.isalnum():
            return False
        if not nom[0].isalpha():
            return False
        return True

    def afficher_question(self):
        """Affiche la question QCM courante, les propositions, la progression et le minuteur.

        @return: (None)
        """
        self.effacer_ecran()
        self.debut_question = time.monotonic()
        self.reponse_verrouillee = False

        qcm_actuel = self.questions[self.indice]
        question_actuelle = qcm_actuel["question"]
        propositions = qcm_actuel["choix"]

        self.ajouter_titre(f"Bonjour {self.nom} !")
        self.creer_barre_infos()

        carte = tk.Frame(self.conteneur, bg="white", padx=28, pady=24)
        carte.pack(fill="both", expand=True)

        self.etiquette_question = tk.Label(
            carte,
            text=question_actuelle,
            font=("Segoe UI", 16, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
            justify="left",
        )
        self.etiquette_question.pack(anchor="w", fill="x", pady=(0, 16))

        self.creer_choix_qcm(carte, propositions)

        self.retour = tk.Label(
            carte,
            text="",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
            justify="left",
        )
        self.retour.pack(anchor="w", fill="x", pady=(12, 8))

        carte.bind("<Configure>", self.adapter_texte_question)
        self.creer_boutons_question(carte)

        self.fenetre.bind("<Return>", self.valider_depuis_entree)
        self.mettre_a_jour_minuteur()

    def creer_barre_infos(self):
        """Affiche le numéro de question, le minuteur et la barre de progression.

        @return: (None)
        """
        details = tk.Frame(self.conteneur, bg=COULEUR_FOND)
        details.pack(fill="x", pady=(0, 12))

        numero_question = self.indice + 1
        total_questions = len(self.questions)

        etiquette_numero = tk.Label(
            details,
            text=f"Question {numero_question} / {total_questions}",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_TEXTE,
            bg=COULEUR_FOND,
        )
        etiquette_numero.pack(side="left")

        self.etiquette_minuteur = tk.Label(
            details,
            text="",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_ACCENT,
            bg=COULEUR_FOND,
        )
        self.etiquette_minuteur.pack(side="right")

        barre_progression = ttk.Progressbar(
            self.conteneur,
            maximum=total_questions,
            value=self.indice,
            style="Horizontal.TProgressbar",
        )
        barre_progression.pack(fill="x", pady=(0, 22))

    def creer_choix_qcm(self, carte, propositions):
        """Crée les boutons radio correspondant aux propositions de la question.

        @param carte: (tk.Frame) conteneur de la question.
        @param propositions: (list) liste des réponses possibles.
        @return: (None)
        """
        self.choix_selectionne = tk.IntVar(value=-1)
        self.boutons_choix = []

        index_choix = 0
        while index_choix < len(propositions):
            lettre = LETTRES_CHOIX[index_choix]
            texte_proposition = f"{lettre}. {propositions[index_choix]}"
            bouton_radio = tk.Radiobutton(
                carte,
                text=texte_proposition,
                variable=self.choix_selectionne,
                value=index_choix,
                font=("Segoe UI", 12),
                fg="#111111",
                bg="white",
                activebackground="#eef2ff",
                selectcolor="white",
                anchor="w",
                justify="left",
                padx=8,
                pady=6,
            )
            bouton_radio.pack(anchor="w", fill="x", pady=2)
            self.boutons_choix.append(bouton_radio)
            index_choix = index_choix + 1

    def creer_boutons_question(self, carte):
        """Crée les boutons Quitter, Passer et Valider en bas de la carte.

        @param carte: (tk.Frame) conteneur de la question.
        @return: (None)
        """
        boutons = tk.Frame(carte, bg="white")
        boutons.pack(fill="x", side="bottom")

        bouton_quitter = ttk.Button(
            boutons, text="Quitter", command=self.terminer_quiz
        )
        bouton_passer = ttk.Button(
            boutons, text="Passer", command=self.passer_question
        )
        bouton_valider = ttk.Button(
            boutons, text="Valider", command=self.valider_reponse
        )

        self.boutons_action = [bouton_quitter, bouton_passer, bouton_valider]
        bouton_quitter.pack(side="left")
        bouton_passer.pack(side="right", padx=(8, 0))
        bouton_valider.pack(side="right")

    def valider_depuis_entree(self, _evenement):
        """Valide le choix QCM ou passe à la question suivante lors d'un appui sur Entrée.

        @param _evenement: (tk.Event) événement clavier Tkinter ignoré.
        @return: (None)
        """
        if not hasattr(self, "boutons_choix"):
            return
        if len(self.boutons_choix) == 0:
            return
        if not self.boutons_choix[0].winfo_exists():
            return

        if self.reponse_verrouillee:
            self.question_suivante()
        else:
            self.valider_reponse()

    def adapter_texte_question(self, evenement):
        """Ajuste la largeur d'habillage du texte de la question, des choix et du retour.

        @param evenement: (tk.Event) événement de redimensionnement du conteneur.
        @return: (None)
        """
        largeur_disponible = evenement.width - 72
        if largeur_disponible < 180:
            largeur_texte = 180
        else:
            largeur_texte = largeur_disponible

        self.etiquette_question.config(wraplength=largeur_texte)
        self.retour.config(wraplength=largeur_texte)
        for bouton_radio in self.boutons_choix:
            bouton_radio.config(wraplength=largeur_texte - 24)

    def texte_bonne_reponse(self, qcm):
        """Formate la bonne réponse d'un QCM avec sa lettre et son intitulé.

        @param qcm: (dict) dictionnaire décrivant la question QCM.
        @return: (str) texte de la bonne réponse formaté.
        """
        indice_bonne = qcm["reponse"]
        lettre = LETTRES_CHOIX[indice_bonne]
        intitule = qcm["choix"][indice_bonne]
        return f"{lettre}. {intitule}"

    def mettre_a_jour_minuteur(self):
        """Actualise l'affichage du temps restant et planifie le prochain tick.

        @return: (None)
        """
        self.tache_minuteur = None
        temps_ecoule = time.monotonic() - self.debut_question
        temps_restant = TEMPS_PAR_QUESTION - temps_ecoule
        if temps_restant < 0:
            temps_restant = 0

        secondes_arrondies = round(temps_restant)
        self.etiquette_minuteur.config(
            text=f"Temps restant : {secondes_arrondies} s"
        )

        if temps_restant <= 0:
            qcm_actuel = self.questions[self.indice]
            texte_bonne = self.texte_bonne_reponse(qcm_actuel)
            self.afficher_resultat_reponse(
                False, f"Temps écoulé ! La bonne réponse était : {texte_bonne}"
            )
            return

        self.tache_minuteur = self.fenetre.after(100, self.mettre_a_jour_minuteur)

    def annuler_minuteur(self):
        """Annule la tâche périodique du minuteur si elle est planifiée.

        @return: (None)
        """
        if self.tache_minuteur is not None:
            self.fenetre.after_cancel(self.tache_minuteur)
            self.tache_minuteur = None

    def valider_reponse(self):
        """Vérifie le choix sélectionné par l'utilisateur et affiche le résultat.

        @return: (None)
        """
        if self.reponse_verrouillee:
            return

        qcm_actuel = self.questions[self.indice]
        indice_bonne = qcm_actuel["reponse"]
        texte_bonne = self.texte_bonne_reponse(qcm_actuel)

        temps_ecoule = time.monotonic() - self.debut_question
        if temps_ecoule >= TEMPS_PAR_QUESTION:
            self.afficher_resultat_reponse(
                False, f"Temps écoulé ! La bonne réponse était : {texte_bonne}"
            )
            return

        indice_choisi = self.choix_selectionne.get()
        if indice_choisi == -1:
            self.retour.config(
                text="Choisis une réponse avant de valider.", fg="#c0392b"
            )
            return

        if indice_choisi == indice_bonne:
            self.afficher_resultat_reponse(True, "Bonne réponse !")
        else:
            self.afficher_resultat_reponse(
                False,
                f"Mauvaise réponse. La bonne réponse était : {texte_bonne}",
            )

    def passer_question(self):
        """Marque la question courante comme passée et révèle la bonne réponse.

        @return: (None)
        """
        if self.reponse_verrouillee:
            return

        qcm_actuel = self.questions[self.indice]
        texte_bonne = self.texte_bonne_reponse(qcm_actuel)
        self.afficher_resultat_reponse(
            False, f"Question passée. Réponse : {texte_bonne}"
        )

    def colorer_choix_apres_validation(self):
        """Colore la bonne réponse en vert et le mauvais choix éventuel en rouge.

        @return: (None)
        """
        indice_bonne = self.questions[self.indice]["reponse"]
        indice_choisi = self.choix_selectionne.get()

        index_bouton = 0
        while index_bouton < len(self.boutons_choix):
            bouton_radio = self.boutons_choix[index_bouton]
            bouton_radio.config(state="disabled")
            if index_bouton == indice_bonne:
                bouton_radio.config(disabledforeground="#218838")
            elif index_bouton == indice_choisi:
                bouton_radio.config(disabledforeground="#c0392b")
            index_bouton = index_bouton + 1

    def afficher_resultat_reponse(self, est_correcte, message):
        """Verrouille la question QCM, met à jour le score et affiche le retour.

        @param est_correcte: (bool) True si la réponse est exacte, False sinon.
        @param message: (str) message explicatif à afficher à l'utilisateur.
        @return: (None)
        """
        if self.reponse_verrouillee:
            return

        self.reponse_verrouillee = True
        self.annuler_minuteur()

        if est_correcte:
            self.score = self.score + 1
            couleur_retour = "#218838"
        else:
            couleur_retour = "#c0392b"

        self.retour.config(text=message, fg=couleur_retour)
        self.colorer_choix_apres_validation()

        for bouton in self.boutons_action:
            bouton.config(state="disabled")

        prochain_indice = self.indice + 1
        est_derniere_question = prochain_indice >= len(self.questions)

        if est_derniere_question:
            texte_bouton_suivant = "Voir les résultats"
        else:
            texte_bouton_suivant = "Continuer"

        bouton_suivant = self.boutons_action[2]
        bouton_suivant.config(
            text=texte_bouton_suivant,
            command=self.question_suivante,
            state="normal",
        )

    def question_suivante(self):
        """Passe à la question suivante ou affiche l'écran des résultats.

        @return: (None)
        """
        self.indice = self.indice + 1
        if self.indice >= len(self.questions):
            self.afficher_resultats()
        else:
            self.afficher_question()

    def terminer_quiz(self):
        """Interrompt le quiz en cours et affiche l'écran de résultats.

        @return: (None)
        """
        self.afficher_resultats()

    def obtenir_appreciation(self, score, total):
        """Retourne une appréciation personnalisée selon le score sur le total.

        @param score: (int) nombre de bonnes réponses obtenues.
        @param total: (int) nombre total de questions de la partie.
        @return: (str) message d'appréciation correspondant au résultat.
        """
        if total <= 0:
            return "Aucune question jouée, réessaie !"

        pourcentage = (score / total) * 100

        if pourcentage >= 90:
            return "Excellent ! Tu maîtrises parfaitement le sujet !"
        if pourcentage >= 70:
            return "Très bon travail ! Tes connaissances sont solides."
        if pourcentage >= 50:
            return "Pas mal ! Encore un peu de révision et ce sera parfait."
        return "Courage ! Relis la fiche sur ces figures de l'informatique et retente."

    def afficher_resultats(self):
        """Enregistre le score si nécessaire et affiche le bilan de la partie.

        @return: (None)
        """
        self.effacer_ecran()
        self.fenetre.unbind("<Return>")

        if not self.score_enregistre:
            self.enregistrer_score()
            self.score_enregistre = True

        self.ajouter_titre("Quiz terminé")

        carte = tk.Frame(self.conteneur, bg="white", padx=28, pady=34)
        carte.pack(fill="both", expand=True)

        etiquette_bravo = tk.Label(
            carte,
            text=f"Bravo {self.nom} !",
            font=("Segoe UI", 20, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
        )
        etiquette_bravo.pack(pady=(15, 8))

        total_questions = len(self.questions)
        etiquette_score = tk.Label(
            carte,
            text=f"{self.score} / {total_questions}",
            font=("Segoe UI", 36, "bold"),
            fg=COULEUR_ACCENT,
            bg="white",
        )
        etiquette_score.pack(pady=8)

        message_appreciation = self.obtenir_appreciation(self.score, total_questions)
        etiquette_appreciation = tk.Label(
            carte,
            text=message_appreciation,
            font=("Segoe UI", 12, "bold"),
            fg="#222222",
            bg="white",
            wraplength=560,
        )
        etiquette_appreciation.pack(pady=(4, 24))

        bouton_classement = ttk.Button(
            carte, text="Voir le classement", command=self.afficher_classement
        )
        bouton_classement.pack(pady=(0, 8))

        bouton_rejouer = ttk.Button(
            carte, text="Rejouer", command=self.afficher_accueil
        )
        bouton_rejouer.pack()

    def formater_classement_txt(self):
        """Construit une représentation texte lisible de tous les classements.

        @return: (str) texte formaté prêt à être écrit dans scores.txt.
        """
        lignes = ["MEILLEURS SCORES - QUIZ QCM INFORMATIQUE", ""]

        for categorie, scores_categorie in self.classement.items():
            lignes.append(f"=== {categorie} ===")
            if len(scores_categorie) == 0:
                lignes.append("Aucun score enregistré.")
            else:
                rang = 1
                for entree in scores_categorie:
                    nom_joueur = entree["nom"]
                    points = entree["score"]
                    total = entree["total"]
                    lignes.append(f"{rang}. {nom_joueur} - {points} / {total}")
                    rang = rang + 1
            lignes.append("")

        return "\n".join(lignes)

    def sauvegarder_dans_fichier(self):
        """Écrit le dictionnaire du classement en JSON et son aperçu lisible en .txt.

        @return: (None)
        """
        try:
            with open(self.fichier_classement, "w", encoding="utf-8") as fichier_json:
                json.dump(
                    self.classement, fichier_json, ensure_ascii=False, indent=4
                )

            contenu_txt = self.formater_classement_txt()
            with open(self.fichier_classement_txt, "w", encoding="utf-8") as fichier_txt:
                fichier_txt.write(contenu_txt)
        except OSError as erreur:
            messagebox.showerror(
                "Erreur de sauvegarde",
                f"Le score n'a pas pu être enregistré : {erreur}",
            )

    def inserer_score_ordonne(self, classement_categorie, nouveau_score):
        """Insère un score au bon endroit dans la liste triée et garde le top 10.

        @param classement_categorie: (list) liste des scores d'une catégorie.
        @param nouveau_score: (dict) score à insérer.
        @return: (None)
        """
        position = 0
        while position < len(classement_categorie):
            score_existant = classement_categorie[position]["score"]
            if score_existant < nouveau_score["score"]:
                break
            position = position + 1

        classement_categorie.insert(position, nouveau_score)

        while len(classement_categorie) > 10:
            classement_categorie.pop()

    def enregistrer_score(self):
        """Insère le score courant dans le top 10 de la catégorie et sauvegarde.

        @return: (None)
        """
        if not self.fichier_classement_valide:
            messagebox.showerror(
                "Sauvegarde impossible",
                (
                    "Corrige ou supprime le fichier scores.json avant "
                    "d'enregistrer un score."
                ),
            )
            return

        if self.categorie not in self.classement:
            self.classement[self.categorie] = []

        classement_categorie = self.classement[self.categorie]
        nouveau_score = {
            "nom": self.nom,
            "score": self.score,
            "total": len(self.questions),
        }

        self.inserer_score_ordonne(classement_categorie, nouveau_score)
        self.sauvegarder_dans_fichier()

    def afficher_classement(self):
        """Affiche l'écran du classement avec sélecteur de catégorie.

        @return: (None)
        """
        self.effacer_ecran()
        self.fenetre.unbind("<Return>")
        self.ajouter_titre("Classement")

        carte = tk.Frame(self.conteneur, bg="white", padx=28, pady=26)
        carte.pack(fill="both", expand=True)

        etiquette_choix = tk.Label(
            carte,
            text="Choisis une catégorie",
            font=("Segoe UI", 11, "bold"),
            fg=COULEUR_TEXTE,
            bg="white",
        )
        etiquette_choix.pack(anchor="w")

        self.choix_categorie_classement = ttk.Combobox(
            carte, values=CATEGORIES, state="readonly"
        )
        self.choix_categorie_classement.current(0)
        self.choix_categorie_classement.pack(fill="x", pady=(7, 18))
        self.choix_categorie_classement.bind(
            "<<ComboboxSelected>>", self.mettre_a_jour_classement
        )

        self.texte_classement = tk.Label(
            carte,
            text="",
            font=("Segoe UI", 12),
            fg=COULEUR_TEXTE,
            bg="white",
            justify="left",
        )
        self.texte_classement.pack(anchor="w", fill="both", expand=True)

        bouton_retour = ttk.Button(
            carte, text="Retour", command=self.afficher_accueil
        )
        bouton_retour.pack(anchor="e", pady=(16, 0))

        self.mettre_a_jour_classement()

    def mettre_a_jour_classement(self, evenement=None):
        """Met à jour la liste des scores affichée pour la catégorie sélectionnée.

        @param evenement: (tk.Event | None) événement de sélection dans la liste déroulante.
        @return: (None)
        """
        if evenement is None:
            categorie = self.choix_categorie_classement.get()
        else:
            categorie = evenement.widget.get()

        classement_categorie = self.classement.get(categorie, [])

        if len(classement_categorie) == 0:
            self.texte_classement.config(
                text="Aucun score enregistré pour cette catégorie."
            )
            return

        lignes_classement = []
        position = 1
        for resultat in classement_categorie:
            nom_joueur = resultat["nom"]
            points = resultat["score"]
            total = resultat["total"]
            ligne = f"{position}. {nom_joueur} - {points} / {total}"
            lignes_classement.append(ligne)
            position = position + 1

        texte_final = "\n".join(lignes_classement)
        self.texte_classement.config(text=texte_final)


if __name__ == "__main__":
    fenetre = tk.Tk()
    application = ApplicationQuestionnaire(fenetre)
    fenetre.mainloop()