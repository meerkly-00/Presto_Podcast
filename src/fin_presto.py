"""
Fin de Presto : message d'adieu ajouté aux éditions jusqu'au 5 janvier 2027.

Texte fixe (pas généré par le modèle) pour que le message soit identique et
exact chaque jour. Nombres en toutes lettres pour la voix synthétique.
"""

import re
from datetime import date as _date

DEBUT_AVIS = _date(2026, 12, 27)
DERNIERE_EDITION = _date(2027, 1, 5)

_NOMBRES = {
    2: "deux", 3: "trois", 4: "quatre", 5: "cinq",
    6: "six", 7: "sept", 8: "huit", 9: "neuf", 10: "dix",
}

INTRO_AVIS = (
    " Petit avis avant de commencer : Presto tire à sa fin. La dernière édition "
    "sera diffusée le mardi cinq janvier. On vous explique tout à la fin de l'épisode."
)

INTRO_DERNIERE = (
    " Et c'est aujourd'hui la toute dernière édition de Presto. "
    "On vous en dit plus à la fin."
)


AIDE = (
    "Et si vous avez besoin d'un coup de main pour monter votre revue de presse, "
    "écrivez-nous à prestopodcast arobas gmail point com, ça va nous faire plaisir de vous aider."
)


def _decompte(jours_restants: int) -> str:
    if jours_restants == 1:
        return "Il reste une seule édition, celle de demain, la dernière."
    return f"Il reste {_NOMBRES.get(jours_restants, str(jours_restants))} éditions après celle-ci."


def _outro_avis(jours_restants: int) -> str:
    return (
        "Avant de vous laisser, une nouvelle qui nous concerne. Presto tire à sa fin : "
        "la dernière édition sera diffusée le mardi cinq janvier. "
        + _decompte(jours_restants) + " "
        "Pour continuer à recevoir votre revue de presse chaque matin, on vous suggère Muse, "
        "l'agent d'intelligence artificielle personnel de Meta, gratuit pour l'essentiel. "
        "Il peut vous préparer un briefing comme celui-ci, à votre goût. "
        "Sur prestopodcast point online, vous trouverez un texte tout prêt à copier-coller "
        "dans Muse pour qu'il vous fasse la même chose. "
        + AIDE + " "
        "Merci du fond du cœur d'avoir écouté Presto, de l'avoir partagé et de nous avoir "
        "fait une place dans vos matins. Ça a été toute une expérience. "
        "Sur ce, bonne journée, et à demain."
    )


OUTRO_DERNIERE = (
    "Voilà pour ce Presto du mardi cinq janvier deux mille vingt-sept, et c'était le dernier. "
    "Presto s'arrête ici. Pour continuer chaque matin, Muse, l'agent d'intelligence "
    "artificielle personnel de Meta, peut vous préparer votre propre revue de presse. "
    "Le texte à copier-coller vous attend sur prestopodcast point online. "
    + AIDE + " "
    "Toutes les éditions restent en ligne. "
    "Merci d'avoir écouté, d'avoir partagé et de nous avoir fait une place dans vos matins "
    "depuis le printemps. Ça a été toute une expérience. "
    "Prenez soin de vous, et bonne journée."
)


def appliquer_avis_fin(script_xml: str, jour: _date) -> str:
    """Ajoute l'avis à l'intro et remplace l'outro entre DEBUT_AVIS et DERNIERE_EDITION."""
    if not (DEBUT_AVIS <= jour <= DERNIERE_EDITION):
        return script_xml

    derniere = jour == DERNIERE_EDITION
    intro_ajout = INTRO_DERNIERE if derniere else INTRO_AVIS
    outro = OUTRO_DERNIERE if derniere else _outro_avis((DERNIERE_EDITION - jour).days)

    script_xml = re.sub(
        r"</intro>", lambda _m: intro_ajout + "</intro>", script_xml, count=1
    )
    if re.search(r"<outro>.*?</outro>", script_xml, re.DOTALL):
        script_xml = re.sub(
            r"<outro>.*?</outro>", lambda _m: f"<outro>{outro}</outro>",
            script_xml, count=1, flags=re.DOTALL,
        )
    else:
        script_xml = script_xml.replace("</script>", f"  <outro>{outro}</outro>\n</script>", 1)
    return script_xml
