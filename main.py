import os
import time
import webbrowser
import pyautogui

# ==========================================
# CONFIGURATION
# ==========================================

URL = "https://pr.social/tasks"

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_CAPTURES = os.path.join(BASE_DIR, "captures")

TEMPLATES = {
    "profil": os.path.join(DOSSIER_IMAGES, "profil_sarobidy.png"),
    "instagram": os.path.join(DOSSIER_IMAGES, "instagram.png"),
    "commencer": os.path.join(DOSSIER_IMAGES, "commencer.png"),
    "vers_instagram": os.path.join(DOSSIER_IMAGES, "vers instagram.png"),
    "tache_suivant": os.path.join(DOSSIER_IMAGES, "tache suivant.png"),
    "follow": os.path.join(DOSSIER_IMAGES, "follow.png"),
    "retour_pr_social": os.path.join(DOSSIER_IMAGES, "retour vers pr social.png"),
    "verification": os.path.join(DOSSIER_IMAGES, "verification.png"),
    "bouton": os.path.join(DOSSIER_IMAGES, "bouton.png"),
    "premier_lien": os.path.join(DOSSIER_IMAGES, "premier_lien.png"),
}

TIMEOUT_INSTAGRAM = 6.0
TIMEOUT_COMMENCER = 5.0
TIMEOUT_ACTION = 0.8
INTERVALLE_SCAN = 0.05
CONFIANCES = (0.85, 0.78, 0.70, 0.62)
MAX_CYCLES = 100
MAX_SKIPS_CONSECUTIFS = 25

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0


# ==========================================
# OUTILS : LOGS & CAPTURES
# ==========================================

def log(etape, message):
    heure = time.strftime("%H:%M:%S")
    print(f"[{heure}] [{etape}] {message}")


def sauvegarder_ecran(raison, nom_fichier="ecran.png"):
    os.makedirs(DOSSIER_CAPTURES, exist_ok=True)
    chemin_capture = os.path.join(DOSSIER_CAPTURES, nom_fichier)
    try:
        pyautogui.screenshot().save(chemin_capture)
        log("CAPTURE", f"Sauvegardée -> {chemin_capture} ({raison})")
    except Exception as exc:
        log("CAPTURE", f"Échec capture : {exc}")


def verifier_templates(cles_requises):
    manquants = [cle for cle in cles_requises if not os.path.exists(TEMPLATES[cle])]
    if manquants:
        log("INIT", f"Templates manquants : {', '.join(manquants)}")
        return False
    return True


# ==========================================
# FONCTIONS : RECHERCHE & CLIC
# ==========================================

def trouver_image(cle, timeout=TIMEOUT_ACTION, confidences=CONFIANCES, scroll_max=0):
    chemin = TEMPLATES[cle]
    debut = time.time()
    scrolls = 0

    while time.time() - debut < timeout:
        for conf in confidences:
            try:
                pos = pyautogui.locateCenterOnScreen(chemin, confidence=conf, grayscale=True)
                if pos is not None:
                    return pos
            except pyautogui.ImageNotFoundException:
                pass
            except TypeError:
                try:
                    pos = pyautogui.locateCenterOnScreen(chemin, grayscale=True)
                    if pos is not None:
                        return pos
                except Exception:
                    return None
            except Exception:
                return None

        if scroll_max > 0 and scrolls < scroll_max and (time.time() - debut) > (scrolls + 1) * (timeout / (scroll_max + 1)):
            pyautogui.scroll(-350 if scrolls % 2 == 0 else 350)
            scrolls += 1

        if INTERVALLE_SCAN > 0:
            time.sleep(INTERVALLE_SCAN)

    return None


def cliquer(cle, timeout=TIMEOUT_ACTION, confidences=CONFIANCES, scroll_max=0, capturer=False):
    pos = trouver_image(cle, timeout=timeout, confidences=confidences, scroll_max=scroll_max)
    if pos is None:
        log("MISS", f"'{cle}' non trouvé ({timeout}s)")
        if capturer:
            sauvegarder_ecran(f"miss_{cle}")
        return False
    pyautogui.moveTo(pos[0], pos[1])
    pyautogui.click(pos)
    log("CLIC", f"'{cle}' @ {pos}")
    return True


# ==========================================
# PARCOURS PRINCIPAL
# ==========================================

def traiter_boucle_taches():
    validees = 0
    skips = 0

    for cycle in range(1, MAX_CYCLES + 1):
        log("CYCLE", f"{cycle}/{MAX_CYCLES} | ok={validees}")

        timeout_c = TIMEOUT_COMMENCER if cycle == 1 else max(TIMEOUT_ACTION, 2.0)
        if not cliquer("commencer", timeout=timeout_c, scroll_max=2, capturer=(cycle == 1)):
            if not cliquer("tache_suivant", timeout=TIMEOUT_ACTION, scroll_max=1):
                log("STOP", "Ni 'commencer' ni 'tache_suivant'.")
                sauvegarder_ecran("stop_boucle")
                return
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                log("STOP", "Trop de skips.")
                sauvegarder_ecran("trop_de_skips")
                return
            continue

        if cliquer("vers_instagram", timeout=max(TIMEOUT_ACTION, 2.5), scroll_max=1):
            skips = 0

            if not (
                cliquer("follow", timeout=max(TIMEOUT_ACTION, 3.0), capturer=True)
                and cliquer("retour_pr_social", timeout=max(TIMEOUT_ACTION, 2.5), capturer=True)
                and cliquer("verification", timeout=max(TIMEOUT_ACTION, 2.5), capturer=True)
            ):
                cliquer("tache_suivant", timeout=TIMEOUT_ACTION)
                continue

            validees += 1
            log("OK", f"#{cycle} validée (total={validees})")

            if trouver_image("commencer", timeout=max(TIMEOUT_ACTION, 2.0)) is None:
                if not cliquer("tache_suivant", timeout=TIMEOUT_ACTION):
                    sauvegarder_ecran("miss_suivant_apres_verif")
                    return
        else:
            if not cliquer("tache_suivant", timeout=TIMEOUT_ACTION, capturer=True):
                sauvegarder_ecran("miss_suivant_fallback")
                return
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                log("STOP", "Trop de skips (pas de vers_instagram).")
                sauvegarder_ecran("aucun_vers_instagram")
                return

    log("FIN", f"Terminé ({validees} validée(s)).")


def main():
    cles = [
        "instagram",
        "commencer",
        "vers_instagram",
        "tache_suivant",
        "follow",
        "retour_pr_social",
        "verification",
    ]
    if not verifier_templates(cles):
        return

    if os.path.exists(TEMPLATES["profil"]):
        trouver_image("profil", timeout=0.6)

    webbrowser.open(URL)

    if not cliquer("instagram", timeout=TIMEOUT_INSTAGRAM, scroll_max=2, capturer=True):
        log("STOP", "Instagram introuvable.")
        return

    traiter_boucle_taches()


if __name__ == "__main__":
    try:
        main()
    except pyautogui.FailSafeException:
        log("STOP", "FailSafe déclenché.")
    except Exception as exc:
        log("ERREUR", str(exc))
        sauvegarder_ecran("exception")