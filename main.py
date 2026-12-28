import os
import subprocess
import time
import pyautogui

# ==========================================
# CONFIGURATION (DEPART 0 - ETAPE 1 + 2)
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_LOGIN_CHROME = os.path.join(DOSSIER_IMAGES, "login_chrome")
DOSSIER_PR_SOCIAL = os.path.join(DOSSIER_IMAGES, "pr.social")
DOSSIER_CAPTURES = os.path.join(BASE_DIR, "captures")

URL_PR_SOCIAL = "https://pr.social/tasks"

# Fitsapana : 1 minitra isaky ny profil (avy eo ovaina 30 * 60 rehefa vonona)
DUREE_TEST_SEC = 60
DUREE_PRODUCTION_SEC = 30 * 60
DUREE_PROFIL_SEC = DUREE_TEST_SEC

# Fotoana ho an'ny pr.social ao anatin'ny profil (15 minitra amin'ny production)
DUREE_PR_SOCIAL_PROD_SEC = 15 * 60
DUREE_PR_SOCIAL_SEC = min(DUREE_PR_SOCIAL_PROD_SEC, DUREE_PROFIL_SEC)

CHEMINS_CHROME_WINDOWS = [
    r"C:\Program Files\Google\Chrome\Application\chrome.exe",
    r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
]

TEMPLATES = {
    # login_chrome
    "chrome_icone": os.path.join(DOSSIER_LOGIN_CHROME, "chrome_icone.png"),
    "profil_sarobidy": os.path.join(DOSSIER_LOGIN_CHROME, "profil_sarobidy.png"),
    "profil_kanto": os.path.join(DOSSIER_LOGIN_CHROME, "profil_kanto.png"),
    "verif_sarobidy": os.path.join(DOSSIER_LOGIN_CHROME, "verif_sarobidy.png"),
    "verif_kanto": os.path.join(DOSSIER_LOGIN_CHROME, "verif_kanto.png"),
    "fermer_chrome": os.path.join(DOSSIER_LOGIN_CHROME, "fermer_chrome.png"),
    # pr.social
    "barre_url": os.path.join(DOSSIER_PR_SOCIAL, "barre_url.png"),
    "premier_lien": os.path.join(DOSSIER_PR_SOCIAL, "premier_lien.png"),
    "verif_pr_social": os.path.join(DOSSIER_PR_SOCIAL, "verif_pr_social.png"),
    "instagram": os.path.join(DOSSIER_PR_SOCIAL, "instagram.png"),
    "vers_instagram": os.path.join(DOSSIER_PR_SOCIAL, "vers_instagram.png"),
    "follow": os.path.join(DOSSIER_PR_SOCIAL, "follow.png"),
    "verif_insta": os.path.join(DOSSIER_PR_SOCIAL, "verif_insta.png"),
    "return_pr": os.path.join(DOSSIER_PR_SOCIAL, "return_pr.png"),
    "tache_suivant": os.path.join(DOSSIER_PR_SOCIAL, "tache_suivant.png"),
    "autre_tache": os.path.join(DOSSIER_PR_SOCIAL, "autre_tache.png"),
}

CONFIANCES = (0.92, 0.87, 0.82, 0.76)

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.05


# ==========================================
# LOGS & CAPTURES
# ==========================================

def log(dingana, hafatra):
    ora = time.strftime("%H:%M:%S")
    print(f"[{ora}] [{dingana}] {hafatra}")


def sauvegarder_ecran(antony):
    os.makedirs(DOSSIER_CAPTURES, exist_ok=True)
    lalan_sary = os.path.join(DOSSIER_CAPTURES, f"{antony}_{time.strftime('%H%M%S')}.png")
    try:
        pyautogui.screenshot().save(lalan_sary)
        log("CAPTURE", f"Voatahiry -> {lalan_sary}")
    except Exception as exc:
        log("CAPTURE", f"Tsy nahomby ny capture : {exc}")


# ==========================================
# FIKAROHANA SARY & VERIFICATION
# ==========================================

def hitady_sary(cle, timeout=6.0, region=None):
    lalan_sary = TEMPLATES.get(cle)
    if not lalan_sary or not os.path.exists(lalan_sary):
        return None

    fanombohana = time.monotonic()
    while (time.monotonic() - fanombohana) < timeout:
        for conf in CONFIANCES:
            try:
                pos = pyautogui.locateCenterOnScreen(
                    lalan_sary,
                    confidence=conf,
                    grayscale=True,
                    region=region,
                )
                if pos is not None:
                    return pos
            except pyautogui.ImageNotFoundException:
                pass
            except TypeError:
                try:
                    pos = pyautogui.locateCenterOnScreen(lalan_sary, grayscale=True, region=region)
                    if pos is not None:
                        return pos
                except Exception:
                    return None
            except Exception:
                return None
        time.sleep(0.15)
    return None


def tsindrio_sary(cle, timeout=6.0, region=None, capturer_raha_tsy_hita=True):
    pos = hitady_sary(cle, timeout=timeout, region=region)
    if pos is None:
        log("MISS", f"Tsy hita ny sary '{cle}' ({TEMPLATES.get(cle)})")
        if capturer_raha_tsy_hita:
            sauvegarder_ecran(f"miss_{cle}")
        return False
    pyautogui.moveTo(pos[0], pos[1], duration=0.15)
    pyautogui.click(pos)
    log("CLIC", f"'{cle}' @ ({pos[0]}, {pos[1]})")
    return True


def verifier_profil_tafiditra(cle_profil, cle_verif):
    """Manamarina fa tena tafiditra ao amin'ny profil marina ilay bot."""
    if os.path.exists(TEMPLATES[cle_verif]):
        pos = hitady_sary(cle_verif, timeout=5.0)
        if pos is not None:
            log("VERIF_OK", f"Voamarina '{cle_verif}' @ ({pos[0]}, {pos[1]})")
            return True
        log("VERIF_FAIL", f"Tsy hita '{cle_verif}' -> mety tsy mbola tafiditra ao amin'ny profil marina.")
        sauvegarder_ecran(f"verif_fail_{cle_profil}")
        return False

    pos_encore_selecteur = hitady_sary(cle_profil, timeout=1.5)
    if pos_encore_selecteur is None:
        log("VERIF_PARTIEL", f"Tsy hita intsony ny bokotra fidirana '{cle_profil}' (tsy misy verif_* ka araho maso).")
        return True

    log("VERIF_FAIL", f"Mbola eo amin'ny pejy fisafidianana profil '{cle_profil}'.")
    sauvegarder_ecran(f"toujours_selecteur_{cle_profil}")
    return False


def verifier_pr_social_tafiditra(tentatives=2):
    """Manamarina fa tena tafiditra ao amin'ny pr.social ilay bot."""
    if os.path.exists(TEMPLATES["verif_pr_social"]):
        for i in range(1, tentatives + 1):
            pos = hitady_sary("verif_pr_social", timeout=5.0)
            if pos is not None:
                log("VERIF_OK", f"Voamarina fa ao amin'ny pr.social @ ({pos[0]}, {pos[1]}) (andrana #{i})")
                return True
            if i < tentatives:
                log("VERIF_RETRY", "Mbola tsy hita 'verif_pr_social.png' -> miandry kely dia manandrana indray...")
                time.sleep(2.0)

        log("VERIF_FAIL", "Tsy hita 'verif_pr_social.png' -> tsy azo antoka fa ao amin'ny pr.social.")
        sauvegarder_ecran("verif_fail_pr_social")
        return False

    log("VERIF_PARTIEL", "Tsy misy 'verif_pr_social.png' -> miandry kely dia manohy.")
    return True


# ==========================================
# CHROME : SOKAFANA, SAFIDY PROFIL, AKATONY
# ==========================================

def sokafana_chrome():
    log("CHROME", "Manokatra Chrome...")
    if os.path.exists(TEMPLATES["chrome_icone"]):
        if tsindrio_sary("chrome_icone", timeout=4.0, capturer_raha_tsy_hita=False):
            time.sleep(2.0)
            return True

    for chemin in CHEMINS_CHROME_WINDOWS:
        if os.path.exists(chemin):
            subprocess.Popen([chemin, "--profile-picker"])
            time.sleep(2.5)
            return True

    log("ERREUR", "Tsy hita ny Chrome (na chrome_icone.png na chrome.exe).")
    sauvegarder_ecran("chrome_tsy_hita")
    return False


def akatony_chrome():
    log("CHROME", "Manakatona Chrome...")
    if os.path.exists(TEMPLATES["fermer_chrome"]):
        if tsindrio_sary("fermer_chrome", timeout=2.5, capturer_raha_tsy_hita=False):
            time.sleep(1.5)
            return

    pyautogui.hotkey("alt", "F4")
    time.sleep(1.5)


def miandry_ao_amin_ny_profil(anarana_profil, duree_sec):
    fanombohana = time.monotonic()
    log("WAIT", f"Mijanona ao amin'ny profil '{anarana_profil}' mandritra ny {duree_sec}s...")
    while True:
        sisa = duree_sec - (time.monotonic() - fanombohana)
        if sisa <= 0:
            break
        time.sleep(min(5.0, sisa))
    log("DONE", f"Tapitra ny {duree_sec}s tao amin'ny profil '{anarana_profil}'.")


# ==========================================
# PR.SOCIAL : 15 MIN VOALOHANY
# ==========================================

def mandeha_pr_social(anarana_profil, duree_sec):
    fanombohana = time.monotonic()
    log("PR_SOCIAL", f"[{anarana_profil}] Manokatra barre d'adresse -> {URL_PR_SOCIAL}")

    if os.path.exists(TEMPLATES["barre_url"]):
        if not tsindrio_sary("barre_url", timeout=2.0, capturer_raha_tsy_hita=False):
            pyautogui.hotkey("ctrl", "l")
    else:
        pyautogui.hotkey("ctrl", "l")

    time.sleep(0.3)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(URL_PR_SOCIAL, interval=0.02)
    time.sleep(0.8)

    # Cas 1 : efa tafiditra mivantana ao amin'ny pr.social
    if os.path.exists(TEMPLATES["verif_pr_social"]) and hitady_sary("verif_pr_social", timeout=1.5) is not None:
        log("PR_SOCIAL", "Cas 1 : efa tafiditra mivantana ao amin'ny pr.social.")
    else:
        # Cas 2 : tsindrina ny premier_lien.png (resultat/suggestion voalohany)
        pyautogui.press("escape")
        time.sleep(0.2)
        if os.path.exists(TEMPLATES["premier_lien"]):
            if tsindrio_sary("premier_lien", timeout=3.0, capturer_raha_tsy_hita=False):
                log("PR_SOCIAL", "Cas 2 : voatsindry ny premier_lien.png.")
                time.sleep(2.5)
            else:
                pyautogui.press("enter")
                time.sleep(2.5)
                if os.path.exists(TEMPLATES["verif_pr_social"]) and hitady_sary("verif_pr_social", timeout=1.0) is None:
                    tsindrio_sary("premier_lien", timeout=2.5, capturer_raha_tsy_hita=True)
                    time.sleep(2.5)
        else:
            pyautogui.press("enter")
            time.sleep(2.5)

    if not verifier_pr_social_tafiditra():
        return False

    log("PR_SOCIAL", f"[{anarana_profil}] Miasa ao amin'ny pr.social mandritra ny {duree_sec}s...")
    while True:
        sisa = duree_sec - (time.monotonic() - fanombohana)
        if sisa <= 0:
            break
        time.sleep(min(5.0, sisa))

    log("PR_SOCIAL", f"[{anarana_profil}] Tapitra ny fotoana tao amin'ny pr.social.")
    return True


def executer_profil(anarana_profil, cle_profil, cle_verif, duree_profil_sec, duree_pr_social_sec):
    if not sokafana_chrome():
        return False

    if not tsindrio_sary(cle_profil, timeout=8.0):
        akatony_chrome()
        return False

    time.sleep(2.0)

    if not verifier_profil_tafiditra(cle_profil, cle_verif):
        log("STOP", f"Tsy voamarina ny fidirana tao amin'ny '{anarana_profil}'.")
        akatony_chrome()
        return False

    fanombohana_profil = time.monotonic()

    # 1. 15 minitra voalohany : pr.social
    duree_pr = min(duree_pr_social_sec, duree_profil_sec)
    mandeha_pr_social(anarana_profil, duree_pr)

    # 2. Fotoana sisa ao anatin'ny profil (hatramin'ny 30 min)
    sisa_profil = duree_profil_sec - (time.monotonic() - fanombohana_profil)
    if sisa_profil > 0:
        miandry_ao_amin_ny_profil(anarana_profil, sisa_profil)

    akatony_chrome()
    return True


def main():
    if not os.path.exists(TEMPLATES["profil_sarobidy"]):
        log("INIT", f"Tsy hita ny {TEMPLATES['profil_sarobidy']}")
        return
    if not os.path.exists(TEMPLATES["profil_kanto"]):
        log("INIT", f"Tsy hita ny {TEMPLATES['profil_kanto']}")
        return

    # 1. Profil voalohany : Sarobidy
    ok_sarobidy = executer_profil(
        anarana_profil="profil_sarobidy",
        cle_profil="profil_sarobidy",
        cle_verif="verif_sarobidy",
        duree_profil_sec=DUREE_PROFIL_SEC,
        duree_pr_social_sec=DUREE_PR_SOCIAL_SEC,
    )
    if not ok_sarobidy:
        return

    # 2. Profil faharoa : Kanto
    executer_profil(
        anarana_profil="profil_kanto",
        cle_profil="profil_kanto",
        cle_verif="verif_kanto",
        duree_profil_sec=DUREE_PROFIL_SEC,
        duree_pr_social_sec=DUREE_PR_SOCIAL_SEC,
    )


if __name__ == "__main__":
    try:
        main()
    except pyautogui.FailSafeException:
        log("STOP", "FailSafe nirehitra (mouse teny amin'ny zoro).")
    except Exception as exc:
        log("ERREUR", str(exc))
        sauvegarder_ecran("exception")