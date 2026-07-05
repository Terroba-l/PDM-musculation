# -*- coding: utf-8 -*-
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle

ACCENT = colors.HexColor("#2b5fd9")
PUSH = colors.HexColor("#e0491f")
PULL = colors.HexColor("#2b5fd9")
LEGS = colors.HexColor("#1fa860")
GREY = colors.HexColor("#555b66")
LIGHT = colors.HexColor("#eef1f7")

styles = getSampleStyleSheet()
S = {
    "title": ParagraphStyle("t", parent=styles["Title"], fontSize=22, textColor=ACCENT, spaceAfter=2*mm),
    "sub": ParagraphStyle("s", parent=styles["Normal"], fontSize=11, textColor=GREY, alignment=1, spaceAfter=6*mm),
    "h1": ParagraphStyle("h1", parent=styles["Heading1"], fontSize=15, textColor=ACCENT, spaceBefore=6*mm, spaceAfter=3*mm),
    "h2": ParagraphStyle("h2", parent=styles["Heading2"], fontSize=12, spaceBefore=4*mm, spaceAfter=2*mm),
    "body": ParagraphStyle("b", parent=styles["Normal"], fontSize=10, leading=14, spaceAfter=2.5*mm),
    "cell": ParagraphStyle("c", parent=styles["Normal"], fontSize=9, leading=12),
    "cellb": ParagraphStyle("cb", parent=styles["Normal"], fontSize=9, leading=12, fontName="Helvetica-Bold"),
}

def h1(t): return Paragraph(t, S["h1"])
def h2(t): return Paragraph(t, S["h2"])
def p(t): return Paragraph(t, S["body"])

def day_header(title, color):
    st = ParagraphStyle("dh", parent=styles["Heading1"], fontSize=14, textColor=colors.white,
                        backColor=color, borderPadding=(4, 8, 4, 8), spaceBefore=4*mm, spaceAfter=2*mm)
    return Paragraph("&nbsp;" + title, st)

def exo_table(rows):
    data = [[Paragraph("<b>Exercice</b>", S["cellb"]), Paragraph("<b>Séries × Reps</b>", S["cellb"]),
             Paragraph("<b>Repos</b>", S["cellb"]), Paragraph("<b>Technique / consignes</b>", S["cellb"])]]
    for r in rows:
        data.append([Paragraph(r[0], S["cell"]), Paragraph(r[1], S["cell"]),
                     Paragraph(r[2], S["cell"]), Paragraph(r[3], S["cell"])])
    t = Table(data, colWidths=[38*mm, 22*mm, 16*mm, 94*mm])
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), LIGHT),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#c9cfda")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t

doc = SimpleDocTemplate("programme_ppl.pdf", pagesize=A4,
                        leftMargin=15*mm, rightMargin=15*mm, topMargin=15*mm, bottomMargin=15*mm)
story = []

# ---------- Page 1 : présentation & principes ----------
story.append(Paragraph("Programme PPL — Prise de masse", S["title"]))
story.append(Paragraph("Fiche explicative · Débutant · 3 séances/semaine · Profil longiligne (1m88, ~65 kg)", S["sub"]))

story.append(h1("1. Comment fonctionne ce programme"))
story.append(p("Le programme suit le format <b>Push / Pull / Legs</b> (pousser / tirer / jambes), réparti sur "
               "3 séances par semaine avec au moins un jour de repos entre chaque. Exemple : "
               "<b>lundi Push · mercredi Pull · vendredi Legs</b>. Chaque séance dure environ 60 à 75 minutes, "
               "échauffement compris."))
story.append(p("<b>Push</b> = pectoraux, épaules, triceps · <b>Pull</b> = dos, arrière d'épaules, biceps · "
               "<b>Legs</b> = quadriceps, ischio-jambiers, fessiers, mollets."))

story.append(h1("2. La règle de progression (le plus important)"))
story.append(p("La prise de muscle vient de la <b>surcharge progressive</b> : ajouter du poids ou des répétitions "
               "au fil des semaines. Chaque exercice a une fourchette de répétitions (ex. 8-10). La règle :"))
story.append(p("• Séance 1 : choisis une charge qui te permet d'atteindre le <b>bas</b> de la fourchette avec une "
               "bonne technique, en gardant 1-2 répétitions en réserve (tu pourrais en faire 1-2 de plus).<br/>"
               "• Séances suivantes : essaie de faire plus de répétitions avec la même charge.<br/>"
               "• Quand tu atteins le <b>haut</b> de la fourchette sur <b>toutes</b> les séries → "
               "<b>+2,5 kg</b> la séance suivante (+2,5 à 5 kg sur hack squat et presse).<br/>"
               "• Note tes charges à chaque séance (c'est le rôle de l'appli de suivi)."))
story.append(p("<b>Les 2-3 premières semaines servent à apprendre les mouvements.</b> Charges légères, technique "
               "parfaite, filme-toi si possible. La progression viendra vite ensuite."))

story.append(h1("3. Échauffement — obligatoire à chaque séance"))
story.append(p("<b>Étape 1 — Général (5 min)</b> : cardio léger (vélo, rameur ou tapis incliné) pour élever la "
               "température corporelle."))
story.append(p("<b>Étape 2 — Spécifique (5 min)</b> selon la séance :<br/>"
               "• <b>Push</b> : rotations d'épaules et cercles de bras 2×15, face pull très léger 2×15.<br/>"
               "• <b>Pull</b> : rotations d'épaules, ouvertures avec élastique 2×15, tirage vertical très léger "
               "2×15 en se concentrant sur le serrage des omoplates.<br/>"
               "• <b>Legs</b> : 10 squats au poids du corps, 10 fentes par jambe, mobilité hanches et chevilles "
               "(30 s par côté)."))
story.append(p("<b>Étape 3 — Montée en charge sur le 1er exercice</b> : barre à vide (ou charge minimale) ×15, "
               "puis 50&nbsp;% de la charge de travail ×10, puis 75&nbsp;% ×5. Ensuite, séries de travail. "
               "Pour les exercices suivants de la séance, une série légère de transition suffit."))

story.append(PageBreak())

# ---------- Page 2 : les séances ----------
story.append(day_header("SÉANCE PUSH — Pectoraux · Épaules · Triceps", PUSH))
story.append(exo_table([
    ["Développé couché barre", "3 × 8-10", "2-3 min",
     "Pieds au sol, omoplates serrées, léger cambré naturel. Barre au niveau des mamelons, "
     "descente contrôlée jusqu'à toucher la poitrine, pousser sans rebond."],
    ["Développé incliné haltères", "3 × 8-12", "90 s",
     "Banc incliné à 30°. Descendre les haltères au niveau des épaules, coudes à ~45° du corps."],
    ["Développé militaire haltères assis", "3 × 8-12", "90 s",
     "Dos contre le dossier. Pousser au-dessus de la tête sans cambrer excessivement le bas du dos."],
    ["Élévations latérales", "3 × 12-15", "90 s",
     "Haltères légers, coudes légèrement fléchis. Monter jusqu'à l'horizontale, sans élan du buste."],
    ["Extensions triceps poulie", "3 × 10-12", "90 s",
     "Coudes collés au corps, seul l'avant-bras bouge. Extension complète en bas du mouvement."],
]))

story.append(day_header("SÉANCE PULL — Dos · Arrière d'épaules · Biceps", PULL))
story.append(exo_table([
    ["Tirage vertical poulie", "3 × 8-12", "2 min",
     "Prise un peu plus large que les épaules. Tirer vers le haut de la poitrine, coudes vers le bas. "
     "Objectif long terme : passer aux tractions."],
    ["Rowing barre", "3 × 8-10", "2-3 min",
     "Buste penché à ~45°, dos droit verrouillé. Tirer la barre vers le nombril, serrer les omoplates."],
    ["Tirage horizontal poulie", "3 × 10-12", "90 s",
     "Buste droit et fixe. Tirer vers le ventre, ouvrir la poitrine en fin de mouvement."],
    ["Face pull", "3 × 12-15", "90 s",
     "Corde à hauteur du visage. Tirer vers le front en écartant les mains. Essentiel pour la posture "
     "et la santé des épaules."],
    ["Curl biceps haltères", "3 × 10-12", "90 s",
     "Coudes fixes le long du corps, pas d'élan avec le dos. Descente lente et contrôlée."],
]))

story.append(day_header("SÉANCE LEGS — Quadriceps · Ischios · Fessiers · Mollets", LEGS))
story.append(exo_table([
    ["Hack squat", "3 × 8-10", "3 min",
     "Choisi plutôt que le squat barre : pour un profil longiligne (longs fémurs), le dos est soutenu par "
     "le dossier et les quadriceps travaillent pleinement. Pieds largeur épaules au milieu du plateau, "
     "descendre au moins jusqu'à cuisses parallèles, pousser dans les talons."],
    ["Presse à cuisses", "3 × 10-12", "2 min",
     "Pieds à plat au milieu du plateau. Ne pas verrouiller complètement les genoux en haut."],
    ["Soulevé de terre roumain", "3 × 8-10", "2 min",
     "Jambes presque tendues, barre glissant le long des cuisses. Pousser les hanches en arrière, dos plat. "
     "Étirement des ischios puis remonter en contractant les fessiers."],
    ["Leg curl allongé", "3 × 10-12", "90 s",
     "Hanches plaquées au banc. Contrôler la descente, ne pas laisser la charge retomber."],
    ["Mollets debout", "4 × 12-15", "90 s",
     "Amplitude complète : étirement en bas, montée maximale sur la pointe, pause 1 s en haut."],
]))

story.append(PageBreak())

# ---------- Page 3 : nutrition & récupération ----------
story.append(h1("4. Nutrition — la clé pour un profil longiligne"))
story.append(p("À 1m88 pour ~65 kg, le corps brûle beaucoup d'énergie. <b>Sans surplus calorique, aucun programme "
               "ne fera prendre de masse.</b> C'est le point n°1."))
story.append(p("<b>Calories</b> : viser un surplus de 300 à 500 kcal/jour au-dessus de la maintenance, soit environ "
               "<b>2 800 à 3 000 kcal/jour</b> pour commencer. Se peser 1×/semaine, le matin à jeun : "
               "l'objectif est de prendre <b>+0,25 à 0,5 kg par semaine</b>. Si le poids stagne 2 semaines, "
               "ajouter 200-300 kcal."))
story.append(p("<b>Protéines</b> : 1,6 à 2 g par kg de poids de corps, soit environ <b>110 à 130 g/jour</b>. "
               "Sources : oeufs, poulet, boeuf, poisson, fromage blanc, lentilles, whey si besoin."))
story.append(p("<b>En pratique</b> : 3 repas complets + 1-2 collations denses en calories. Aliments utiles quand "
               "on a du mal à manger beaucoup : flocons d'avoine, riz, pâtes, lait entier, oléagineux "
               "(amandes, beurre de cacahuète), huile d'olive, bananes. Un shake maison "
               "(lait entier + avoine + banane + beurre de cacahuète) ajoute facilement 600-800 kcal."))

story.append(h1("5. Récupération"))
story.append(p("<b>Sommeil</b> : 7 h 30 à 9 h par nuit. C'est pendant le sommeil que le muscle se construit.<br/>"
               "<b>Repos entre les séances</b> : au moins un jour sans musculation entre deux séances. "
               "Marche, étirements légers ou cardio doux sont bienvenus.<br/>"
               "<b>Courbatures</b> : normales les premières semaines, elles diminuent. Une douleur articulaire "
               "vive ou persistante, en revanche, doit faire réduire la charge et revoir la technique."))

story.append(h1("6. Erreurs classiques du débutant"))
story.append(p("• Charger trop lourd trop vite au détriment de la technique.<br/>"
               "• Sauter l'échauffement.<br/>"
               "• Ne pas noter ses charges (impossible de progresser sans repères).<br/>"
               "• Négliger l'alimentation en pensant que l'entraînement suffit.<br/>"
               "• Changer de programme toutes les 3 semaines : celui-ci doit être suivi <b>au moins 3-4 mois</b>.<br/>"
               "• Rater des séances : 3 séances/semaine, chaque semaine, battent n'importe quel programme "
               "parfait suivi une semaine sur deux."))

story.append(Spacer(1, 6*mm))
story.append(Paragraph("Suivi des charges : utiliser l'application PPL Tracker pour enregistrer chaque séance "
                       "et visualiser la progression.", ParagraphStyle("foot", parent=S["body"],
                       textColor=GREY, fontSize=9, alignment=1)))

doc.build(story)
print("OK")
