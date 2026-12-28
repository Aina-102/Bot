import os
import subprocess
import time
import pyautogui

# ==========================================
# CONFIGURATION (DEPART 0 - ETAPE 1..44)
# ==========================================

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DOSSIER_IMAGES = os.path.join(BASE_DIR, "images")
DOSSIER_LOGIN_CHROME = os.path.join(DOSSIER_IMAGES, "login_chrome")
DOSSIER_PR_SOCIAL = os.path.join(DOSSIER_IMAGES, "pr.social")
DOSSIER_WATCHEARN = os.path.join(DOSSIER_IMAGES, "watchearn")
DOSSIER_CAPTURES = os.path.join(BASE_DIR, "captures")

URL_PR_SOCIAL = "https://pr.social/tasks"
URL_WATCHEARN = "https://watchearn.vip/watch/"

# Mode test : tsy manakatona Chrome hoazy ary tsy miandry lava rehefa tapitra ny boucle
MODE_TEST = True
FERMER_CHROME_AUTO = False
MIANDRY_FIN_PROFIL = False

# Fotoana ho an'ny watchearn aorian'ny pr.social
DUREE_WATCHEARN_TEST_SEC = 60
DUREE_WATCHEARN_PROD_SEC = 10 * 60
DUREE_WATCHEARN_SEC = DUREE_WATCHEARN_TEST_SEC if MODE_TEST else DUREE_WATCHEARN_PROD_SEC

# Fotoana ho an'ny pr.social ao anatin'ny profil (30s test / 15 min prod)
DUREE_PR_SOCIAL_TEST_SEC = 30
DUREE_PR_SOCIAL_PROD_SEC = 15 * 60
DUREE_PR_SOCIAL_SEC = DUREE_PR_SOCIAL_TEST_SEC if MODE_TEST else DUREE_PR_SOCIAL_PROD_SEC

DUREE_TEST_SEC = DUREE_PR_SOCIAL_TEST_SEC + DUREE_WATCHEARN_TEST_SEC
DUREE_PROFIL_PROD_SEC = DUREE_PR_SOCIAL_PROD_SEC + DUREE_WATCHEARN_PROD_SEC
DUREE_PROFIL_SEC = DUREE_TEST_SEC if MODE_TEST else DUREE_PROFIL_PROD_SEC

# Ratios disposition (malalaka sy mifanakaiky eo amin'ny colonne ankavanana)
# (left_ratio, top_ratio, width_ratio, height_ratio)
RATIO_GOOGLE_TASKS = (0.10, 0.20, 0.32, 0.28)
RATIO_PANNEAU_DROIT = (0.67, 0.12, 0.32, 0.86)
RATIO_BOUTON_ACTION = (0.67, 0.36, 0.32, 0.56)
RATIO_BOUTON_SKIP = (0.67, 0.32, 0.32, 0.62)
RATIO_FLECHE_INSTA = (0.67, 0.36, 0.32, 0.52)
RATIO_RESEAUX_INSTA = (0.22, 0.24, 0.20, 0.16)
# Faritra bouton Follow principal (mahafaoka Follow lava sy Follow fohy, tsy mikasika Suggested for you)
RATIO_INSTA_FOLLOW_PRINCIPAL = (0.27, 0.29, 0.43, 0.18)
# Faritra bokotra SIGN IN WITH GOOGLE eo amin'ny pejy watchearn/signin
RATIO_WATCHEARN_GOOGLE = (0.45, 0.22, 0.26, 0.14)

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
    # pr.social & instagram
    "barre_url": os.path.join(DOSSIER_PR_SOCIAL, "barre_url.png"),
    "premier_lien": os.path.join(DOSSIER_PR_SOCIAL, "premier_lien.png"),
    "verif_pr_social": os.path.join(DOSSIER_PR_SOCIAL, "verif_pr_social.png"),
    "instagram": os.path.join(DOSSIER_PR_SOCIAL, "instagram.png"),
    "commencer": os.path.join(DOSSIER_PR_SOCIAL, "commencer.png"),
    "vers_instagram": os.path.join(DOSSIER_PR_SOCIAL, "vers_instagram.png"),
    "follow": os.path.join(DOSSIER_PR_SOCIAL, "follow.png"),
    "follow_large": os.path.join(DOSSIER_PR_SOCIAL, "follow_large.png"),
    "follow_court": os.path.join(DOSSIER_PR_SOCIAL, "follow_court.png"),
    "deja_suivre": os.path.join(DOSSIER_PR_SOCIAL, "deja_suivre.png"),
    "verification": os.path.join(DOSSIER_PR_SOCIAL, "verification.png"),
    "verif_insta": os.path.join(DOSSIER_PR_SOCIAL, "verif_insta.png"),
    "return_pr": os.path.join(DOSSIER_PR_SOCIAL, "return_pr.png"),
    "verif_onglet_insta": os.path.join(DOSSIER_PR_SOCIAL, "verif_onglet_insta.png"),
    "x": os.path.join(DOSSIER_PR_SOCIAL, "x.png"),
    "tache_suivant": os.path.join(DOSSIER_PR_SOCIAL, "tache_suivant.png"),
    "autre_tache": os.path.join(DOSSIER_PR_SOCIAL, "autre_tache.png"),
    # watchearn
    "connecter_google": os.path.join(DOSSIER_WATCHEARN, "connecter_google.png"),
}

CONFIANCES = (0.90, 0.84, 0.78)
CONFIANCES_SKIP = (0.86, 0.78, 0.70, 0.64)
CONFIANCES_COMMENCER = (0.84, 0.76, 0.68, 0.60)
CONFIANCES_FLECHE = (0.92, 0.86, 0.80, 0.74, 0.68, 0.62)
CONFIANCES_FOLLOW = (0.88, 0.80, 0.72, 0.64, 0.56)

DERNIER_CLE_SKIP = None

pyautogui.FAILSAFE = True
pyautogui.PAUSE = 0.01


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


def resoudre_template_optionnel(cle, dossiers_sy_anarana):
    if os.path.exists(TEMPLATES.get(cle, "")):
        return True
    for dossier, anarana in dossiers_sy_anarana:
        secours = os.path.join(dossier, anarana)
        if os.path.exists(secours):
            TEMPLATES[cle] = secours
            return True
    return False


def region_depuis_ratio(ratio):
    if not ratio or len(ratio) != 4:
        return None
    lr, tr, wr, hr = ratio
    largeur, hauteur = pyautogui.size()
    left = max(0, min(int(largeur * lr), largeur - 1))
    top = max(0, min(int(hauteur * tr), hauteur - 1))
    width = max(1, min(int(largeur * wr), largeur - left))
    height = max(1, min(int(hauteur * hr), hauteur - top))
    return (left, top, width, height)


def copier_presse_papiers(texte):
    try:
        import pyperclip
        pyperclip.copy(texte)
        return True
    except Exception:
        pass
    if os.name == "nt":
        try:
            cmd = f'Set-Clipboard -Value "{texte}"'
            subprocess.run(
                ["powershell", "-NoProfile", "-Command", cmd],
                check=True,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL,
            )
            return True
        except Exception:
            return False
    return False


# ==========================================
# FIKAROHANA SARY & VERIFICATION
# ==========================================

def hitady_sary(cle, timeout=4.0, region=None, interval=0.06, confiances=CONFIANCES, grayscale=True):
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
                    grayscale=grayscale,
                    region=region,
                )
                if pos is not None:
                    return pos
            except pyautogui.ImageNotFoundException:
                pass
            except TypeError:
                try:
                    pos = pyautogui.locateCenterOnScreen(lalan_sary, grayscale=grayscale, region=region)
                    if pos is not None:
                        return pos
                except Exception:
                    return None
            except Exception:
                return None
        if interval > 0:
            time.sleep(min(interval, max(0.0, timeout - (time.monotonic() - fanombohana))))
    return None


def hitady_sary_multiscale_opencv(
    cle,
    region=None,
    scales=(0.75, 0.85, 0.95, 1.0, 1.08, 1.18, 1.30),
    threshold=0.60,
    log_tag="DEBUG_FLECHE",
):
    """Fallback OpenCV multi-scale raha miova kely ny zoom/DPI/disposition/sakany."""
    try:
        import cv2
        import numpy as np
    except Exception:
        return None

    lalan_sary = TEMPLATES.get(cle)
    if not lalan_sary or not os.path.exists(lalan_sary):
        return None

    tpl = cv2.imread(lalan_sary, cv2.IMREAD_GRAYSCALE)
    if tpl is None:
        return None

    shot = pyautogui.screenshot(region=region)
    screen_gray = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2GRAY)

    offset_x = region[0] if region else 0
    offset_y = region[1] if region else 0

    best_val = -1.0
    best_pt = None
    best_size = None
    best_scale = 1.0

    th, tw = tpl.shape[:2]
    sh, sw = screen_gray.shape[:2]

    for s in scales:
        nw = max(8, int(round(tw * s)))
        nh = max(8, int(round(th * s)))
        if nw >= sw or nh >= sh:
            continue
        resized = cv2.resize(tpl, (nw, nh), interpolation=cv2.INTER_AREA if s < 1.0 else cv2.INTER_LINEAR)
        res = cv2.matchTemplate(screen_gray, resized, cv2.TM_CCOEFF_NORMED)
        _, max_val, _, max_loc = cv2.minMaxLoc(res)
        if max_val > best_val:
            best_val = max_val
            best_pt = max_loc
            best_size = (nw, nh)
            best_scale = s

    if best_pt is not None and best_size is not None:
        log(log_tag, f"{cle} best_score={best_val:.3f} @ scale={best_scale}")
        if best_val >= threshold:
            cx = offset_x + best_pt[0] + best_size[0] // 2
            cy = offset_y + best_pt[1] + best_size[1] // 2
            return (cx, cy)
    return None


def hitady_bouton_follow_bleu_opencv(region):
    """Mikaroka mivantana ny bokotra Follow manga (na lava na fohy) ao amin'ny faritra Follow principal."""
    try:
        import cv2
        import numpy as np
    except Exception:
        return None

    shot = pyautogui.screenshot(region=region)
    img_bgr = cv2.cvtColor(np.array(shot), cv2.COLOR_RGB2BGR)
    b, g, r = cv2.split(img_bgr)

    mask = ((b.astype(np.int16) - r.astype(np.int16)) > 55) & (b > 130) & (g < 140)
    mask_u8 = mask.astype(np.uint8) * 255

    kernel = np.ones((7, 15), np.uint8)
    mask_u8 = cv2.morphologyEx(mask_u8, cv2.MORPH_CLOSE, kernel)

    contours, _ = cv2.findContours(mask_u8, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    if not contours:
        return None

    offset_x, offset_y, reg_w, _ = region
    best_box = None
    best_area = 0

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)
        area = w * h
        if w >= int(reg_w * 0.20) and 22 <= h <= 85 and area > best_area:
            best_area = area
            best_box = (x, y, w, h)

    if best_box is None:
        return None

    x, y, w, h = best_box
    cx = offset_x + x + w // 2
    cy = offset_y + y + h // 2
    return (cx, cy)


def tsindrio_sary(
    cle,
    timeout=4.0,
    region=None,
    capturer_raha_tsy_hita=True,
    duree_deplacement=0.0,
    pause_apres=0.0,
    interval=0.06,
    confiances=CONFIANCES,
):
    pos = hitady_sary(cle, timeout=timeout, region=region, interval=interval, confiances=confiances)
    if pos is None:
        log("MISS", f"Tsy hita ny sary '{cle}' ({TEMPLATES.get(cle)})")
        if capturer_raha_tsy_hita:
            sauvegarder_ecran(f"miss_{cle}")
        return False
    if duree_deplacement > 0:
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

    pos_encore_selecteur = hitady_sary(cle_profil, timeout=1.2)
    if pos_encore_selecteur is None:
        log("VERIF_PARTIEL", f"Tsy hita intsony ny bokotra fidirana '{cle_profil}'.")
        return True

    log("VERIF_FAIL", f"Mbola eo amin'ny pejy fisafidianana profil '{cle_profil}'.")
    sauvegarder_ecran(f"toujours_selecteur_{cle_profil}")
    return False


def verifier_pr_social_tafiditra(tentatives=2, capturer=True):
    """Manamarina fa tena tafiditra ao amin'ny pr.social ilay bot."""
    if os.path.exists(TEMPLATES["verif_pr_social"]):
        for i in range(1, tentatives + 1):
            pos = hitady_sary("verif_pr_social", timeout=2.2, confiances=(0.90, 0.82, 0.72, 0.65))
            if pos is not None:
                log("VERIF_OK", f"Voamarina fa ao amin'ny pr.social @ ({pos[0]}, {pos[1]}) (andrana #{i})")
                return True
            if i < tentatives:
                time.sleep(0.5)

        log("VERIF_FAIL", "Tsy hita 'verif_pr_social.png' -> tsy azo antoka fa ao amin'ny pr.social.")
        if capturer:
            sauvegarder_ecran("verif_fail_pr_social")
        return False

    return True


def verifier_bouton_instagram_voatsindry(timeout=2.0):
    """Manamarina fa nivadika ho verif_insta.png ny bokotra Instagram taorian'ny tsindry."""
    if not os.path.exists(TEMPLATES["verif_insta"]):
        return True

    region_insta = region_depuis_ratio(RATIO_RESEAUX_INSTA)
    pos = hitady_sary("verif_insta", timeout=timeout, region=region_insta, interval=0.05)
    if pos is not None:
        log("VERIF_OK", f"Voamarina fa voatsindry ny Instagram (verif_insta @ {pos}).")
        return True

    pos_global = hitady_sary("verif_insta", timeout=0.6, interval=0.05)
    if pos_global is not None:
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
            time.sleep(1.5)
            return True

    for chemin in CHEMINS_CHROME_WINDOWS:
        if os.path.exists(chemin):
            subprocess.Popen([chemin, "--profile-picker"])
            time.sleep(2.0)
            return True

    log("ERREUR", "Tsy hita ny Chrome (na chrome_icone.png na chrome.exe).")
    sauvegarder_ecran("chrome_tsy_hita")
    return False


def akatony_chrome(force=False):
    if not FERMER_CHROME_AUTO and not force:
        log("CHROME", "FERMER_CHROME_AUTO=False -> tsy akatona hoazy ny Chrome (mode test).")
        return
    log("CHROME", "Manakatona Chrome...")
    if os.path.exists(TEMPLATES["fermer_chrome"]):
        if tsindrio_sary("fermer_chrome", timeout=2.0, capturer_raha_tsy_hita=False):
            time.sleep(1.2)
            return

    pyautogui.hotkey("alt", "F4")
    time.sleep(1.2)


def miandry_ao_amin_ny_profil(anarana_profil, duree_sec):
    if not MIANDRY_FIN_PROFIL:
        log("WAIT", f"MIANDRY_FIN_PROFIL=False -> mandalo ny fiandrasana {duree_sec:.1f}s.")
        return
    fanombohana = time.monotonic()
    log("WAIT", f"Mijanona ao amin'ny profil '{anarana_profil}' mandritra ny {duree_sec}s...")
    while True:
        sisa = duree_sec - (time.monotonic() - fanombohana)
        if sisa <= 0:
            break
        time.sleep(min(5.0, sisa))
    log("DONE", f"Tapitra ny {duree_sec}s tao amin'ny profil '{anarana_profil}'.")


# ==========================================
# PR.SOCIAL + WATCHEARN
# ==========================================

def manokatra_url_ao_amin_ny_chrome(url, label):
    log(label, f"Manokatra barre d'adresse -> {url}")
    if os.path.exists(TEMPLATES["barre_url"]):
        if not tsindrio_sary("barre_url", timeout=2.0, capturer_raha_tsy_hita=False):
            pyautogui.hotkey("ctrl", "l")
    else:
        pyautogui.hotkey("ctrl", "l")

    time.sleep(0.25)
    pyautogui.hotkey("ctrl", "a")
    time.sleep(0.1)

    if copier_presse_papiers(url):
        pyautogui.hotkey("ctrl", "v")
        time.sleep(0.25)
    else:
        pyautogui.write(url, interval=0.012)
        time.sleep(0.25)

    pyautogui.press("escape")
    time.sleep(0.1)
    pyautogui.press("enter")
    time.sleep(2.5)


def manakatona_onglet_instagram_ctrl_w():
    """Manakatona ny onglet Instagram amin'ny Ctrl+W raha tena misy onglet Instagram."""
    largeur_ecran, _ = pyautogui.size()
    region_barre_onglets = (0, 0, max(200, largeur_ecran - 80), 90)

    if os.path.exists(TEMPLATES["verif_onglet_insta"]):
        pos_onglet = hitady_sary("verif_onglet_insta", timeout=0.6, region=region_barre_onglets, interval=0.05)
        if pos_onglet is None:
            log("ONGLET_INSTA", "Tsy hita 'verif_onglet_insta' -> tsy manao Ctrl+W mba tsy hikatona ny pr.social.")
            return False

    pyautogui.hotkey("ctrl", "w")
    log("ONGLET_INSTA", "Ctrl+W nalefa hanakatonana ny onglet Instagram.")
    time.sleep(0.6)

    if not os.path.exists(TEMPLATES["verif_onglet_insta"]):
        return True

    if hitady_sary("verif_onglet_insta", timeout=0.35, region=region_barre_onglets, interval=0.05) is None:
        return True

    sauvegarder_ecran("verif_fail_onglet_insta")
    return False


def verifier_tache_pr_social(anarana_profil, cycle, capturer_raha_tsy_hita=False):
    """Miandry kely ny countdown Vérifier dans Xs dia manindry verification.png."""
    if not os.path.exists(TEMPLATES["verification"]):
        return False

    reg_action = region_depuis_ratio(RATIO_BOUTON_ACTION)
    if tsindrio_sary(
        "verification",
        timeout=7.0,
        region=reg_action,
        capturer_raha_tsy_hita=False,
        duree_deplacement=0.0,
        pause_apres=0.5,
        interval=0.1,
        confiances=(0.90, 0.82, 0.72),
    ):
        log("VERIF_OK", f"[{anarana_profil}] Voamarina ny tâche (verification.png, cycle {cycle}).")
        return True

    if tsindrio_sary(
        "verification",
        timeout=1.0,
        capturer_raha_tsy_hita=capturer_raha_tsy_hita,
        duree_deplacement=0.0,
        pause_apres=0.5,
        interval=0.08,
        confiances=(0.88, 0.78, 0.70),
    ):
        return True

    return False


def tsindrio_commencer_raha_misy(timeout=0.35, pause_apres=0.12):
    """Mijery haingana ny bouton commencer.png ao amin'ny colonne 3 dia manindry azy."""
    if not os.path.exists(TEMPLATES["commencer"]):
        log("MISS", "Tsy misy ny fichier 'commencer.png'.")
        return False

    reg_panneau = region_depuis_ratio(RATIO_PANNEAU_DROIT)

    pos = hitady_sary(
        "commencer",
        timeout=timeout,
        region=reg_panneau,
        interval=0.02,
        confiances=CONFIANCES_COMMENCER,
        grayscale=True,
    )
    if pos is None:
        pos = hitady_sary_multiscale_opencv(
            "commencer",
            region=reg_panneau,
            scales=(0.84, 0.94, 1.0, 1.08),
            threshold=0.60,
            log_tag="DEBUG_COMMENCER",
        )
    if pos is None:
        log("MISS", f"Tsy hita ny sary 'commencer' ({TEMPLATES.get('commencer')})")
        return False

    pyautogui.click(pos)
    log("CLIC", f"'commencer' @ ({pos[0]}, {pos[1]})")
    if pause_apres > 0:
        time.sleep(pause_apres)
    return True


def tsindrio_bouton_skip_haingana():
    """Mijery eo amin'ny panneau ankavanana (malalaka ny haavony)."""
    global DERNIER_CLE_SKIP
    reg_skip = region_depuis_ratio(RATIO_BOUTON_SKIP)

    ordre = ["tache_suivant", "autre_tache"]
    if DERNIER_CLE_SKIP in ordre:
        ordre.remove(DERNIER_CLE_SKIP)
        ordre.insert(0, DERNIER_CLE_SKIP)

    for cle in ordre:
        if os.path.exists(TEMPLATES[cle]):
            if tsindrio_sary(
                cle,
                timeout=0.24,
                region=reg_skip,
                capturer_raha_tsy_hita=False,
                duree_deplacement=0.0,
                pause_apres=0.0,
                interval=0.015,
                confiances=CONFIANCES_SKIP,
            ):
                DERNIER_CLE_SKIP = cle
                return True
    return False


def misafidy_instagram_ary_manamarina():
    resoudre_template_optionnel(
        "instagram",
        [(DOSSIER_PR_SOCIAL, "instagarm.png"), (DOSSIER_PR_SOCIAL, "instagram.jpg")],
    )

    reg_insta = region_depuis_ratio(RATIO_RESEAUX_INSTA)
    if os.path.exists(TEMPLATES["verif_insta"]) and hitady_sary("verif_insta", timeout=0.3, region=reg_insta, interval=0.04) is not None:
        return True

    if not tsindrio_sary("instagram", timeout=2.5, region=reg_insta, capturer_raha_tsy_hita=False, duree_deplacement=0.0, interval=0.05):
        if not tsindrio_sary("instagram", timeout=1.0, capturer_raha_tsy_hita=True, duree_deplacement=0.0, interval=0.05):
            return False

    time.sleep(0.25)
    if verifier_bouton_instagram_voatsindry(timeout=1.8):
        return True

    return False


def tsindrio_follow_instagram():
    """Manindry ny Follow principal (na lava na fohy) ao amin'ny RATIO_INSTA_FOLLOW_PRINCIPAL."""
    reg_follow = region_depuis_ratio(RATIO_INSTA_FOLLOW_PRINCIPAL)
    cles_follow = ("follow", "follow_large", "follow_court")

    for cle in cles_follow:
        if os.path.exists(TEMPLATES.get(cle, "")):
            pos = hitady_sary(
                cle,
                timeout=0.8,
                region=reg_follow,
                interval=0.04,
                confiances=CONFIANCES_FOLLOW,
                grayscale=True,
            )
            if pos is not None:
                pyautogui.click(pos)
                log("CLIC", f"'{cle}' @ ({pos[0]}, {pos[1]})")
                return True

    for cle in cles_follow:
        if os.path.exists(TEMPLATES.get(cle, "")):
            pos = hitady_sary_multiscale_opencv(
                cle,
                region=reg_follow,
                scales=(0.65, 0.78, 0.90, 1.0, 1.12, 1.25, 1.40),
                threshold=0.58,
                log_tag="DEBUG_FOLLOW",
            )
            if pos is not None:
                pyautogui.click(pos)
                log("CLIC", f"'{cle}' (multi-scale) @ ({pos[0]}, {pos[1]})")
                return True

    pos_bleu = hitady_bouton_follow_bleu_opencv(reg_follow)
    if pos_bleu is not None:
        pyautogui.click(pos_bleu)
        log("CLIC", f"'follow_bleu_fallback' @ ({pos_bleu[0]}, {pos_bleu[1]})")
        return True

    return False


def traiter_action_instagram(anarana_profil, cycle, mode_label):
    """Mijery deja_suivre na follow (lava & fohy) -> miandry 2s -> Ctrl+W -> verifier_tache_pr_social."""
    time.sleep(1.2)

    reg_follow = region_depuis_ratio(RATIO_INSTA_FOLLOW_PRINCIPAL)
    if os.path.exists(TEMPLATES["deja_suivre"]):
        pos_deja = hitady_sary(
            "deja_suivre",
            timeout=0.7,
            region=reg_follow,
            interval=0.05,
            confiances=(0.90, 0.80, 0.70, 0.62),
        )
        if pos_deja is None:
            pos_deja = hitady_sary_multiscale_opencv(
                "deja_suivre",
                region=reg_follow,
                scales=(0.75, 0.90, 1.0, 1.15, 1.35),
                threshold=0.64,
                log_tag="DEBUG_DEJA",
            )
        if pos_deja is not None:
            log("DEJA_SUIVRE", f"[{anarana_profil}] Efa deja suivre -> miandry 2s + Ctrl+W + verification.")
            time.sleep(2.0)
            manakatona_onglet_instagram_ctrl_w()
            verifier_tache_pr_social(anarana_profil, cycle)
            return "deja_suivre"

    if tsindrio_follow_instagram():
        time.sleep(2.0)
        manakatona_onglet_instagram_ctrl_w()
        verif_ok = verifier_tache_pr_social(anarana_profil, cycle)
        log("COMPLETED", f"[{anarana_profil}] Tâche Instagram vita ({mode_label}, cycle {cycle}, verif={verif_ok}).")
        return "followed"

    log("MISS", f"[{anarana_profil}] Tsy hita 'follow' -> miandry 2s + fanamarinana onglet alohan'ny Ctrl+W.")
    time.sleep(2.0)
    manakatona_onglet_instagram_ctrl_w()
    return "miss"


def hitady_vers_instagram(reg_fleche, timeout=1.0):
    if not os.path.exists(TEMPLATES.get("vers_instagram", "")):
        log("MISS", "Tsy misy ny fichier 'vers_instagram.png'.")
        return None

    pos = hitady_sary(
        "vers_instagram",
        timeout=timeout,
        region=reg_fleche,
        interval=0.035,
        confiances=CONFIANCES_FLECHE,
        grayscale=True,
    )
    if pos is None:
        pos = hitady_sary(
            "vers_instagram",
            timeout=0.35,
            region=reg_fleche,
            interval=0.035,
            confiances=CONFIANCES_FLECHE,
            grayscale=False,
        )
    if pos is None:
        pos = hitady_sary_multiscale_opencv("vers_instagram", region=reg_fleche, threshold=0.64)
        if pos is not None:
            log("DEBUG_FLECHE", f"Hita tamin'ny OpenCV multi-scale @ {pos}")
    if pos is None:
        log("MISS", f"Tsy hita ny sary 'vers_instagram' ({TEMPLATES.get('vers_instagram')})")
    return pos


def manao_boucle_tache_instagram(anarana_profil, date_fin_pr_social):
    validees = 0
    skips = 0
    verif_fail_streak = 0
    reg_fleche = region_depuis_ratio(RATIO_FLECHE_INSTA)

    for cycle in range(1, MAX_CYCLES_PR_SOCIAL + 1):
        if time.monotonic() >= date_fin_pr_social:
            break

        if not verifier_pr_social_tafiditra(tentatives=3, capturer=False):
            verif_fail_streak += 1
            time.sleep(0.8)
            if verif_fail_streak >= 5:
                log("PR_SOCIAL", "Tsy ao amin'ny pr.social intsony (5x) -> mijanona ny boucle.")
                break
            continue
        verif_fail_streak = 0

        if not misafidy_instagram_ary_manamarina():
            if tsindrio_bouton_skip_haingana():
                skips = 0
                time.sleep(0.08)
                continue
            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                log("PR_SOCIAL", "Be loatra ny skips -> ajanona ny boucle Instagram.")
                break
            time.sleep(0.06)
            continue

        if time.monotonic() >= date_fin_pr_social:
            break

        nitsindry_commencer = tsindrio_commencer_raha_misy(timeout=0.35, pause_apres=0.12)

        if tsindrio_bouton_skip_haingana():
            skips = 0
            time.sleep(0.12)
            continue

        pos_fleche = hitady_vers_instagram(reg_fleche, timeout=1.0 if nitsindry_commencer else 0.7)

        if pos_fleche is not None:
            pyautogui.click(pos_fleche)
            log("CLIC", f"'vers_instagram' @ ({pos_fleche[0]}, {pos_fleche[1]})")

            etat = traiter_action_instagram(anarana_profil, cycle, "lien_apres_commencer")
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
            if verifier_tache_pr_social(anarana_profil, cycle, capturer_raha_tsy_hita=False):
                skips = 0
                continue

            skips += 1
            if skips >= MAX_SKIPS_CONSECUTIFS:
                break

        time.sleep(0.05)

    log("PR_SOCIAL", f"[{anarana_profil}] Vita ny boucle Instagram (ok={validees}).")
    return validees


def tsindrio_premier_lien_tasks():
    """Mikaroka sy manindry ny premier_lien.png (Tasks) eo amin'ny résultat Google aloha."""
    if not os.path.exists(TEMPLATES["premier_lien"]):
        return False

    conf_tasks = (0.90, 0.84, 0.78, 0.70, 0.64)
    reg_google = region_depuis_ratio(RATIO_GOOGLE_TASKS)

    if tsindrio_sary(
        "premier_lien",
        timeout=2.5,
        region=reg_google,
        capturer_raha_tsy_hita=False,
        duree_deplacement=0.0,
        pause_apres=2.0,
        interval=0.05,
        confiances=conf_tasks,
    ):
        return True

    return tsindrio_sary(
        "premier_lien",
        timeout=2.0,
        region=None,
        capturer_raha_tsy_hita=True,
        duree_deplacement=0.0,
        pause_apres=2.0,
        interval=0.06,
        confiances=conf_tasks,
    )


def mandeha_pr_social(anarana_profil, duree_sec):
    fanombohana = time.monotonic()
    date_fin = fanombohana + duree_sec
    log("PR_SOCIAL", f"[{anarana_profil}] Manokatra barre d'adresse -> {URL_PR_SOCIAL}")

    if os.path.exists(TEMPLATES["barre_url"]):
        if not tsindrio_sary("barre_url", timeout=2.0, capturer_raha_tsy_hita=False):
            pyautogui.hotkey("ctrl", "l")
    else:
        pyautogui.hotkey("ctrl", "l")

    time.sleep(0.25)
    pyautogui.hotkey("ctrl", "a")
    pyautogui.write(URL_PR_SOCIAL, interval=0.015)
    time.sleep(0.6)

    if os.path.exists(TEMPLATES["verif_pr_social"]) and hitady_sary(
        "verif_pr_social", timeout=1.2, confiances=(0.90, 0.82, 0.72, 0.65)
    ) is not None:
        log("PR_SOCIAL", "Cas 1 : efa tafiditra mivantana ao amin'ny pr.social.")
    else:
        pyautogui.press("escape")
        time.sleep(0.15)
        if not tsindrio_premier_lien_tasks():
            pyautogui.press("enter")
            time.sleep(2.2)
            if os.path.exists(TEMPLATES["verif_pr_social"]) and hitady_sary("verif_pr_social", timeout=1.0) is None:
                tsindrio_premier_lien_tasks()

    if not verifier_pr_social_tafiditra():
        return False

    log("PR_SOCIAL", f"[{anarana_profil}] Miasa ao amin'ny pr.social mandritra ny {duree_sec}s...")
    manao_boucle_tache_instagram(anarana_profil, date_fin)

    log("PR_SOCIAL", f"[{anarana_profil}] Tapitra ny fotoana tao amin'ny pr.social.")
    return True


def tsindrio_connecter_google_watchearn(anarana_profil):
    """Manindry ny bokotra SIGN IN WITH GOOGLE eo amin'ny pejy WatchEarn."""
    resoudre_template_optionnel(
        "connecter_google",
        [
            (DOSSIER_WATCHEARN, "connecter_google.png"),
            (DOSSIER_PR_SOCIAL, "connecter_google.png"),
            (DOSSIER_IMAGES, "connecter_google.png"),
        ],
    )

    reg_google = region_depuis_ratio(RATIO_WATCHEARN_GOOGLE)

    if os.path.exists(TEMPLATES.get("connecter_google", "")):
        pos = hitady_sary(
            "connecter_google",
            timeout=2.5,
            region=reg_google,
            interval=0.06,
            confiances=(0.90, 0.82, 0.74, 0.66, 0.58),
        )
        if pos is None:
            pos = hitady_sary_multiscale_opencv(
                "connecter_google",
                region=reg_google,
                scales=(0.78, 0.88, 0.96, 1.0, 1.08, 1.18),
                threshold=0.58,
                log_tag="DEBUG_WATCHEARN_GOOGLE",
            )
        if pos is not None:
            pyautogui.click(pos)
            log("CLIC", f"[{anarana_profil}] 'connecter_google' @ ({pos[0]}, {pos[1]})")
            return True

    # Fallback raha mbola tsy misy sary voarakitra : tsindrio eo amin'ny faritra SIGN IN WITH GOOGLE
    if reg_google is not None:
        cx = reg_google[0] + int(reg_google[2] * 0.45)
        cy = reg_google[1] + int(reg_google[3] * 0.45)
        pyautogui.click(cx, cy)
        log("CLIC", f"[{anarana_profil}] 'connecter_google_fallback' @ ({cx}, {cy})")
        return True

    return False


def mandeha_watchearn(anarana_profil, duree_sec):
    """Miova URL mankany amin'ny watchearn rehefa tapitra ny pr.social."""
    fanombohana = time.monotonic()
    date_fin = fanombohana + duree_sec
    log("WATCHEARN", f"[{anarana_profil}] Miova URL -> {URL_WATCHEARN} ({duree_sec}s)")
    manokatra_url_ao_amin_ny_chrome(URL_WATCHEARN, "WATCHEARN")

    tsindrio_connecter_google_watchearn(anarana_profil)

    while time.monotonic() < date_fin:
        sisa = date_fin - time.monotonic()
        time.sleep(min(5.0, max(0.1, sisa)))

    log("WATCHEARN", f"[{anarana_profil}] Tapitra ny fotoana tao amin'ny watchearn.")
    return True


def executer_profil(anarana_profil, cle_profil, cle_verif, duree_pr_social_sec, duree_watchearn_sec):
    if not sokafana_chrome():
        return False

    if not tsindrio_sary(cle_profil, timeout=8.0):
        akatony_chrome()
        return False

    time.sleep(1.5)

    if not verifier_profil_tafiditra(cle_profil, cle_verif):
        log("STOP", f"Tsy voamarina ny fidirana tao amin'ny '{anarana_profil}'.")
        akatony_chrome()
        return False

    mandeha_pr_social(anarana_profil, duree_pr_social_sec)
    mandeha_watchearn(anarana_profil, duree_watchearn_sec)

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
        duree_pr_social_sec=DUREE_PR_SOCIAL_SEC,
        duree_watchearn_sec=DUREE_WATCHEARN_SEC,
    )
    if not ok_sarobidy:
        return

    if MODE_TEST:
        log("TEST", "MODE_TEST=True -> ajanona aorian'ny profil_sarobidy mba hamerenana test.")
        return

    executer_profil(
        anarana_profil="profil_kanto",
        cle_profil="profil_kanto",
        cle_verif="verif_kanto",
        duree_pr_social_sec=DUREE_PR_SOCIAL_SEC,
        duree_watchearn_sec=DUREE_WATCHEARN_SEC,
    )


if __name__ == "__main__":
    try:
        main()
    except pyautogui.FailSafeException:
        log("STOP", "FailSafe nirehitra (mouse teny amin'ny zoro).")
    except Exception as exc:
        log("ERREUR", str(exc))
        sauvegarder_ecran("exception")