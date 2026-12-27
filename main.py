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

TIMEOUT_INSTAGRAM = 12.0      # Chargement pr.social + bouton Instagram
TIMEOUT_ACTION = 1.0          # Attente max par action en boucle
INTERVALLE_SCAN = 0.05        # Scan écran toutes les 50 ms
PAUSE_APRES_CLIC = 0.0
CONFIANCES = (0.85, 0.75, 0.65)
SCROLL_SI_ABSENT = True
MAX_CYCLES = 50
MAX_SKIPS_CONSECUTIFS = 15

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
        log("CAPTURE", f"Échec sauvegarde capture : {exc}")


def verifier_templates(cles_requises):
    manquants = [
        cle for cle in cles_requises
        if not os.path.exists(TEMPLATES[cle])
    ]
    if manquants:
        log("INIT", f"Templates manquants dans {DOSSIER_IMAGES} : {', '.join(manquants)}")
        return False

    log("INIT", "Templates requis présents.")
    return True


# ==========================================
# FONCTIONS : RECHERCHE & CLIC
# ==========================================

def tenter_localiser(chemin, confidences):
    for conf in confidences:
        try:
            pos = pyautogui.locateCenterOnScreen(
                chemin,
                confidence=conf,
                grayscale=True,
            )
            if pos is not None:
                return pos, conf
        except pyautogui.ImageNotFoundException:
            pass
        except TypeError:
            # Repli si opencv/confidence n'est pas supporté
            try:
                pos = pyautogui.locateCenterOnScreen(chemin, grayscale=True)
                if pos is not None:
                    return pos, None
            except Exception:
                return None, None
        except Exception:
            return None, None
    return None, None


def attendre_image(
    cle,
    timeout=TIMEOUT_ACTION,
    intervalle=INTERVALLE_SCAN,
    confidences=CONFIANCES,
    capturer_si_absent=True,
    autoriser_scroll=False,
):
    chemin = TEMPLATES[cle]
    debut = time.time()
    scroll_fait = 0

    while time.time() - debut < timeout:
        pos, conf_utilisee = tenter_localiser(chemin, confidences)
        if pos is not None:
            log("OK", f"'{cle}' en {pos} (conf={conf_utilisee})")
            return pos

        if autoriser_scroll and SCROLL_SI_ABSENT and scroll_fait < 4:
            elapsed = time.time() - debut
            if elapsed > (scroll_fait + 1) * (timeout / 5):
                direction = -350 if scroll_fait < 2 else 350
                pyautogui.scroll(direction)
                scroll_fait += 1

        time.sleep(intervalle)

    log("TIMEOUT", f"'{cle}' introuvable ({timeout}s)")
    if capturer_si_absent:
        sauvegarder_ecran(f"timeout sur {cle}")
    return None


def cliquer_template(
    cle,
    timeout=TIMEOUT_ACTION,
    confidences=CONFIANCES,
    capturer_si_absent=True,
    pause_apres=PAUSE_APRES_CLIC,
    autoriser_scroll=False,
):
    position = attendre_image(
        cle,
        timeout=timeout,
        confidences=confidences,
        capturer_si_absent=capturer_si_absent,
        autoriser_scroll=autoriser_scroll,
    )
    if position is None:
        return False
    pyautogui.click(position)
    log("CLIC", f"'{cle}'")
    if pause_apres > 0:
        time.sleep(pause_apres)
    return True


# ==========================================
# PARCOURS PRINCIPAL
# ==========================================

def ouvrir_chrome_pr_social():
    log("CHROME", f"Ouverture {URL}")
    webbrowser.open(URL)


def traiter_boucle_taches():
    taches_validees = 0
    skips_consecutifs = 0

    for cycle in range(1, MAX_CYCLES + 1):
        log("CYCLE", f"#{cycle}/{MAX_CYCLES} (validées: {taches_validees})")

        if not cliquer_template("commencer", timeout=TIMEOUT_ACTION, capturer_si_absent=False):
            if not cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION):
                log("STOP", "Ni 'commencer' ni 'tache_suivant' trouvé.")
                return
            skips_consecutifs += 1
            if skips_consecutifs >= MAX_SKIPS_CONSECUTIFS:
                log("STOP", "Trop de tâches ignorées d'affilée.")
                sauvegarder_ecran("trop de skips consecutifs")
                return
            continue

        if cliquer_template("vers_instagram", timeout=TIMEOUT_ACTION, capturer_si_absent=False):
            skips_consecutifs = 0

            if not cliquer_template("follow", timeout=TIMEOUT_ACTION):
                cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION, capturer_si_absent=False)
                continue

            if not cliquer_template("retour_pr_social", timeout=TIMEOUT_ACTION):
                cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION, capturer_si_absent=False)
                continue

            if not cliquer_template("verification", timeout=TIMEOUT_ACTION):
                cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION, capturer_si_absent=False)
                continue

            taches_validees += 1
            log("OK", f"Tâche validée ({taches_validees})")

            if attendre_image("commencer", timeout=TIMEOUT_ACTION, capturer_si_absent=False) is not None:
                continue

            if not cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION):
                log("STOP", "'tache_suivant' introuvable après vérification.")
                return
        else:
            if not cliquer_template("tache_suivant", timeout=TIMEOUT_ACTION):
                log("STOP", "'tache_suivant' introuvable.")
                return

            skips_consecutifs += 1
            if skips_consecutifs >= MAX_SKIPS_CONSECUTIFS:
                log("STOP", "Trop de tâches ignorées d'affilée.")
                sauvegarder_ecran("aucun vers_instagram")
                return

    log("FIN", f"MAX_CYCLES atteint ({taches_validees} validée(s)).")


def main():
    print("=" * 56)
    print("  BOT PR.SOCIAL -> INSTAGRAM (INSTAGRAM DÉBLOQUÉ + 1s)")
    print("=" * 56)

    cles_essentielles = [
        "instagram",
        "commencer",
        "vers_instagram",
        "tache_suivant",
        "follow",
        "retour_pr_social",
        "verification",
    ]
    if not verifier_templates(cles_essentielles):
        sauvegarder_ecran("template manquant")
        return

    # 1. Chrome -> profil (optionnel)
    if os.path.exists(TEMPLATES["profil"]):
        attendre_image("profil", timeout=1.5, capturer_si_absent=False)

    # 2. Ouverture pr.social
    ouvrir_chrome_pr_social()

    # 3. Sélection Instagram (attente élargie + scroll + confidences souples)
    if not cliquer_template(
        "instagram",
        timeout=TIMEOUT_INSTAGRAM,
        autoriser_scroll=True,
    ):
        log("STOP", "Instagram introuvable (voir captures/ecran.png).")
        return

    # 4. Boucle principale
    traiter_boucle_taches()

    print("=" * 56)


if __name__ == "__main__":
    try:
        main()
    except pyautogui.FailSafeException:
        log("STOP", "Bot arrêté par sécurité (FailSafe).")
    except Exception as erreur:
        log("ERREUR", str(erreur))
        sauvegarder_ecran("exception non gérée")