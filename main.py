import os
import subprocess
import time
import pyautogui

# ==========================================
# CONFIGURATION (DEPART 0 - ETAPE 1..16)
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_LOGIN_CHROME = os.path.join(DOSSIER_IMAGES, "login_chrome")
DOSSIER_PR_SOCIAL = os.path.join(DOSSIER_IMAGES, "pr.social")
DOSSIER_CAPTURES = os.path.join(BASE_DIR, "captures")

URL_PR_SOCIAL = "https://pr.social/tasks"

# Faharetana : 15 minitra isaky ny profil (Sarobidy avy eo Kanto)
MODE_TEST = False
DUREE_TEST_SEC = 60
DUREE_PROFIL_PROD_SEC = 15 * 60
DUREE_PROFIL_SEC = DUREE_TEST_SEC if MODE_TEST else DUREE_PROFIL_PROD_SEC

# Fotoana ho an'ny pr.social ao anatin'ny profil (15 minitra feno)
DUREE_PR_SOCIAL_PROD_SEC = 15 * 60
DUREE_PR_SOCIAL_SEC = min(DUREE_PR_SOCIAL_PROD_SEC, DUREE_PROFIL_SEC)

MAX_CYCLES_PR_SOCIAL = 200
MAX_SKIPS_CONSECUTIFS = 20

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
    "commencer": os.path.join(DOSSIER_PR_SOCIAL, "commencer.png"),
    "vers_instagram": os.path.join(DOSSIER_PR_SOCIAL, "vers_instagram.png"),
    "follow": os.path.join(DOSSIER_PR_SOCIAL, "follow.png"),
    "deja_suivre": os.path.join(DOSSIER_PR_SOCIAL, "deja_suivre.png"),
    "verification": os.path.join(DOSSIER_PR_SOCIAL, "verification.png"),
    "verif_insta": os.path.join(DOSSIER_PR_SOCIAL, "verif_insta.png"),
    "return_pr": os.path.join(DOSSIER_PR_SOCIAL, "return_pr.png"),
    "verif_onglet_insta": os.path.join(DOSSIER_PR_SOCIAL, "verif_onglet_insta.png"),
    "x": os.path.join(DOSSIER_PR_SOCIAL, "x.png"),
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


def resoudre_template_optionnel(cle, anarana_hafa):
    if os.path.exists(TEMPLATES.get(cle, "")):
        return True
    for anarana in anarana_hafa:
        secours = os.path.join(DOSSIER_PR_SOCIAL, anarana)
        if os.path.exists(secours):
            TEMPLATES[cle] = secours
            return True
    return False


# ==========================================
# FIKAROHANA SARY & VERIFICATION
# ==========================================

def hitady_sary(cle, timeout=6.0, region=None, interval=0.15, confiances=CONFIANCES):
    lalan_sary = TEMPLATES.get(cle)
    if not lalan_sary or not os.path.exists(lalan_sary):
        return None

    fanombohana = time.monotonic()
    while (time.monotonic() - fanombohana) < timeout:
        for conf in confiances:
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
        time.sleep(interval)
    return None


def tsindrio_sary(
    cle,
    timeout=6.0,
    region=None,
    capturer_raha_tsy_hita=True,
    duree_deplacement=0.15,
    pause_apres=0.0,
    interval=0.15,
    confiances=CONFIANCES,
):
    pos = hitady_sary(cle, timeout=timeout, region=region, interval=interval, confiances=confiances)
    if pos is None:
        log("MISS", f"Tsy hita ny sary '{cle}' ({TEMPLATES.get(cle)})")
        if capturer_raha_tsy_hita:
            sauvegarder_ecran(f"miss_{cle}")
        return False
    pyautogui.moveTo(pos[0], pos[1], duration=duree_deplacement)
    pyautogui.click(pos)
    log("CLIC", f"'{cle}' @ ({pos[0]}, {pos[1]})")
    if pause_apres > 0:
        time.sleep(pause_apres)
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
        log("VERIF_PARTIEL", f"Tsy hita intsony ny bokotra fidirana '{cle_profil}'.")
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


def verifier_bouton_instagram_voatsindry(timeout=4.0):
    """Manamarina fa nivadika ho verif_insta.png ny bokotra Instagram taorian'ny tsindry."""
    if not os.path.exists(TEMPLATES["verif_insta"]):
        log("VERIF_PARTIEL", "Tsy misy 'verif_insta.png' -> tsy afaka manamarina fiovana lokon'ny bouton.")
        return True

    pos = hitady_sary("verif_insta", timeout=timeout)
    if pos is not None:
        log("VERIF_OK", f"Voamarina fa voatsindry ny Instagram (verif_insta @ {pos}).")
        return True

    log("VERIF_FAIL", "Tsy nivadika ho 'verif_insta.png' ny bokotra Instagram.")
    sauvegarder_ecran("verif_fail_insta")
    return False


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
# PR.SOCIAL : 15 MIN + TACHE INSTAGRAM
# ==========================================

def manakatona_onglet_instagram_ctrl_w():
    """Manakatona ny onglet Instagram amin'ny Ctrl+W (miverina ho auto ao amin'ny pr.social)."""
    pyautogui.hotkey("ctrl", "w")
    log("ONGLET_INSTA", "Ctrl+W nalefa hanakatonana ny onglet Instagram.")
    time.sleep(0.9)

    if not os.path.exists(TEMPLATES["verif_onglet_insta"]):
        return True

    largeur_ecran, _ = pyautogui.size()
    region_barre_onglets = (0, 0, max(200, largeur_ecran - 80), 90)
    if hitady_sary("verif_onglet_insta", timeout=1.0, region=region_barre_onglets) is None:
        log("VERIF_OK", "Voafafa ny onglet Instagram ary niverina ho actif ny pr.social.")
        return True

    pos_onglet = hitady_sary("verif_onglet_insta", timeout=1.0, region=region_barre_onglets)
    if pos_onglet is not None:
        pyautogui.moveTo(pos_onglet[0], pos_onglet[1], duration=0.06)
        pyautogui.click(pos_onglet)
        time.sleep(0.3)
        pyautogui.hotkey("ctrl", "w")
        log("ONGLET_INSTA", "Ctrl+W fanindroany taorian'ny focus onglet Instagram.")
        time.sleep(0.8)

    if hitady_sary("verif_onglet_insta", timeout=1.0, region=region_barre_onglets) is None:
        return True

    log("VERIF_FAIL", "Mbola hita 'verif_onglet_insta' taorian'ny Ctrl+W.")
    sauvegarder_ecran("verif_fail_onglet_insta")
    return False


def verifier_tache_pr_social(anarana_profil, cycle):
    """Manindry verification.png ao amin'ny pr.social mba hanamarinana ny tâche (tsy manindry fleche)."""
    time.sleep(0.8)
    if not os.path.exists(TEMPLATES["verification"]):
        log("VERIF_PARTIEL", f"[{anarana_profil}] Tsy misy 'verification.png' -> skipped verification.")
        return True

    if tsindrio_sary(
        "verification",
        timeout=5.0,
        capturer_raha_tsy_hita=True,
        duree_deplacement=0.08,
        pause_apres=1.2,
        confiances=(0.90, 0.84, 0.78, 0.72),
    ):
        log("VERIF_OK", f"[{anarana_profil}] Voamarina ny tâche (verification.png, cycle {cycle}).")
        return True

    log("VERIF_FAIL", f"[{anarana_profil}] Tsy hita 'verification.png' -> skip haingana.")
    tsindrio_bouton_skip_haingana()
    return False


def tsindrio_commencer_raha_misy(timeout=3.0, pause_apres=1.2):
    """Mijery raha misy ny bouton commencer.png dia manindry azy."""
    if not os.path.exists(TEMPLATES["commencer"]):
        return False
    pos = hitady_sary("commencer", timeout=timeout, interval=0.1)
    if pos is None:
        return False
    pyautogui.moveTo(pos[0], pos[1], duration=0.08)
    pyautogui.click(pos)
    log("CLIC", f"'commencer' @ ({pos[0]}, {pos[1]})")
    if pause_apres > 0:
        time.sleep(pause_apres)
    return True


def tsindrio_bouton_skip_haingana():
    """Manindry haingana ny tache_suivant na autre_tache."""
    if os.path.exists(TEMPLATES["tache_suivant"]):
        if tsindrio_sary(
            "tache_suivant",
            timeout=1.2,
            capturer_raha_tsy_hita=False,
            duree_deplacement=0.03,
            pause_apres=0.02,
            interval=0.07,
        ):
            return True
    if os.path.exists(TEMPLATES["autre_tache"]):
        if tsindrio_sary(
            "autre_tache",
            timeout=1.2,
            capturer_raha_tsy_hita=False,
            duree_deplacement=0.03,
            pause_apres=0.02,
            interval=0.07,
        ):
            return True
    return False


def misafidy_instagram_ary_manamarina():
    resoudre_template_optionnel("instagram", ["instagarm.png", "instagram.jpg"])

    if os.path.exists(TEMPLATES["verif_insta"]) and hitady_sary("verif_insta", timeout=1.0) is not None:
        log("INSTA", "Efa ao amin'ny toetry ny verif_insta.png ny bokotra Instagram.")
        return True

    if not tsindrio_sary("instagram", timeout=5.0, capturer_raha_tsy_hita=True):
        return False

    time.sleep(0.8)
    if verifier_bouton_instagram_voatsindry(timeout=4.0):
        return True

    log("INSTA", "Manandrana manindry 'instagram' indray mba hampivadika ho verif_insta...")
    if tsindrio_sary("instagram", timeout=3.0, capturer_raha_tsy_hita=False):
        time.sleep(0.8)
        if verifier_bouton_instagram_voatsindry(timeout=4.0):
            return True

    return False


def traiter_action_instagram(anarana_profil, cycle, mode_label):
    """Mijery deja_suivre na follow -> Ctrl+W -> verifier_tache_pr_social (verification.png)."""
    time.sleep(2.5)

    if os.path.exists(TEMPLATES["deja_suivre"]) and hitady_sary(
        "deja_suivre",
        timeout=2.5,
        interval=0.1,
        confiances=(0.90, 0.82, 0.72),
    ) is not None:
        log("DEJA_SUIVRE", f"[{anarana_profil}] Efa deja suivre (Following) -> Ctrl+W + verification.")
        manakatona_onglet_instagram_ctrl_w()
        verifier_tache_pr_social(anarana_profil, cycle)
        return "deja_suivre"

    if tsindrio_sary("follow", timeout=6.0, capturer_raha_tsy_hita=False):
        time.sleep(1.5)
        manakatona_onglet_instagram_ctrl_w()
        verif_ok = verifier_tache_pr_social(anarana_profil, cycle)
        log("COMPLETED", f"[{anarana_profil}] Tâche Instagram vita ({mode_label}, cycle {cycle}, verif={verif_ok}).")
        return "followed"

    log("MISS", f"[{anarana_profil}] Tsy hita 'follow.png' -> Ctrl+W miverina ao amin'ny pr.social.")
    manakatona_onglet_instagram_ctrl_w()
    return "miss"


def manao_boucle_tache_instagram(anarana_profil, date_fin_pr_social):
    validees = 0
    skips = 0

    for cycle in range(1, MAX_CYCLES_PR_SOCIAL + 1):
        if time.monotonic() >= date_fin_pr_social:
            break

        if not verifier_pr_social_tafiditra(tentatives=1):
            log("PR_SOCIAL", "Tsy ao amin'ny pr.social intsony -> mijanona ny boucle.")
            break

        if not misafidy_instagram_ary_manamarina():
            tsindrio_bouton_skip_haingana()
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                log("PR_SOCIAL", "Be loatra ny skips -> ajanona ny boucle Instagram.")
                break
            time.sleep(0.5)
            continue

        if time.monotonic() >= date_fin_pr_social:
            break

        tsindrio_commencer_raha_misy(timeout=2.0, pause_apres=0.8)

        # Cas 1 : misy vers_instagram.png
        if hitady_sary("vers_instagram", timeout=3.0, interval=0.1) is not None:
            if not tsindrio_sary("vers_instagram", timeout=1.5, capturer_raha_tsy_hita=False, duree_deplacement=0.08):
                skips += 1
                continue

            etat = traiter_action_instagram(anarana_profil, cycle, "cas 1")
            if etat == "followed":
                skips = 0
                validees += 1
            elif etat == "deja_suivre":
                skips = 0
            else:
                skips += 1
                if skips >= MAX_SKIPS_CONSECUTIFS:
                    break
        else:
            # Cas 2 : tsy hita vers_instagram.png -> tache_suivant / autre_tache haingana, dia mijery commencer indray
            log("CAS_2", f"[{anarana_profil}] Tsy hita 'vers_instagram.png' -> skip haingana.")
            nitsindry_suivant = tsindrio_bouton_skip_haingana()

            if nitsindry_suivant:
                time.sleep(0.45)
                tsindrio_commencer_raha_misy(timeout=2.0, pause_apres=0.6)
                if hitady_sary("vers_instagram", timeout=2.5, interval=0.1) is not None:
                    if tsindrio_sary("vers_instagram", timeout=1.5, capturer_raha_tsy_hita=False, duree_deplacement=0.08):
                        etat = traiter_action_instagram(anarana_profil, cycle, "cas 2")
                        if etat == "followed":
                            skips = 0
                            validees += 1
                            continue
                        if etat == "deja_suivre":
                            skips = 0
                            continue
                skips = 0
            else:
                skips += 1
                if skips >= MAX_SKIPS_CONSECUTIFS:
                    break

        time.sleep(0.4)

    log("PR_SOCIAL", f"[{anarana_profil}] Vita ny boucle Instagram (ok={validees}).")
    return validees


def mandeha_pr_social(anarana_profil, duree_sec):
    fanombohana = time.monotonic()
    date_fin = fanombohana + duree_sec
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

    if os.path.exists(TEMPLATES["verif_pr_social"]) and hitady_sary("verif_pr_social", timeout=1.5) is not None:
        log("PR_SOCIAL", "Cas 1 : efa tafiditra mivantana ao amin'ny pr.social.")
    else:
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
    manao_boucle_tache_instagram(anarana_profil, date_fin)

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

    duree_pr = min(duree_pr_social_sec, duree_profil_sec)
    mandeha_pr_social(anarana_profil, duree_pr)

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

    ok_sarobidy = executer_profil(
        anarana_profil="profil_sarobidy",
        cle_profil="profil_sarobidy",
        cle_verif="verif_sarobidy",
        duree_profil_sec=DUREE_PROFIL_SEC,
        duree_pr_social_sec=DUREE_PR_SOCIAL_SEC,
    )
    if not ok_sarobidy:
        return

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