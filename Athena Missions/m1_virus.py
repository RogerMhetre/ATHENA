import os;
"""
PROJECT ATHENA - Mission 01: INFECTED PENDRIVE      (mission01.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python mission01.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
"""
from athena_theme import *

LEARNING_POINTS = [
    "Avoid opening files from unknown USB drives.",
    "Scan untrusted files before interacting with them.",
    "Treat antivirus warnings seriously.",
    "Quarantine suspicious files rather than executing or sharing them.",
    "A clean scan does not guarantee absolute safety.",
]
INTRO_PARAS = [
    ("PROJECT ATHENA \u2014 SECURE SYSTEM INITIALIZED", CYAN, 24, True),
    ("Hello, Raj. This is Athena, your virtual cybersecurity assistant.", WHITE, 20, False),
    ("An unknown USB drive has been connected to your laptop. The drive contains several "
     "suspicious files, and the system has detected unusual activity.", WHITE, 20, False),
    ("Your task is to investigate the drive, identify the potential threat, and prevent "
     "the malware from infecting the system.", WHITE, 20, False),
]
INTRO_CHARS = sum(len(p[0]) for p in INTRO_PARAS)
OPTIONS = [
    ("A", "Open the suspicious setup file to check what it does."),
    ("B", "Copy the suspicious files to another computer."),
    ("C", "Quarantine the detected suspicious files."),
    ("D", "Ignore the warning and continue using the USB drive."),
]
WRONG = {
    "A": "Opening a suspicious executable can cause malicious code to run.",
    "B": "Copying suspicious files may spread the threat to another device.",
    "D": "Ignoring security warnings may leave a potential threat uncontained.",
}


# ------------------------------------------------------------------ sim file
class SimFile:
    def __init__(self, name, ftype, kind, suspicious, info, col, row):
        self.name, self.ftype, self.kind = name, ftype, kind
        self.suspicious, self.info = suspicious, info
        self.home = pygame.Rect(400 + col * 145, 155 + row * 160, 140, 150)
        self.scanned = False
        self.offset = (0, 0)


def make_files():
    ok = "Passed this simulated scan. No malicious signatures found."
    bad = " Flagged as potentially malicious."
    return [
        SimFile("GTA_FAN_ANDREAS.exe", "Application", "exe", True,
                "Pirated-game style program from an unknown source." + bad, 0, 0),
        SimFile("setup.exe", "Application", "exe", True,
                "Unknown installer with no trusted publisher." + bad, 1, 0),
        SimFile("ReadMe.txt", "Text Document", "txt", False, ok, 2, 0),
        SimFile("Raj_Project.pdf", "PDF Document", "pdf", False, ok, 0, 1),
        SimFile("Photos", "File Folder", "folder", False, ok, 1, 1),
        SimFile("system_update.exe", "Application", "exe", True,
                "Fake 'system update' tool, a common disguise for malware." + bad, 2, 1),
    ]


# ---------------------------------------------------------------------- game
class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Mission 01: Infected Pendrive")
        info = pygame.display.Info()
        s = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * s), int(H * s)), pygame.RESIZABLE)
        self.canvas = pygame.Surface((W, H))
        self.scale, self.off = 1.0, (0, 0)
        self.mouse = (0, 0)
        self.snd = Sound()
        self.clock_t = 0.0

        # pre-built background (gradient + grid)
        self.bg = make_bg()
        self.scanline = pygame.Surface((W, 3), pygame.SRCALPHA)
        self.scanline.fill((*CYAN, 34))
        self.particles = [[random.uniform(0, W), random.uniform(0, H), random.uniform(8, 30)] for _ in range(60)]
        self.rain = [[x, random.uniform(-400, 0), random.uniform(60, 160), "0"] for x in range(10, W, 32)]

        # buttons
        self.btn_sound = Button((1120, 9, 140, 34), "SOUND: ON", GREY, 15)
        self.btn_start = Button((490, 585, 300, 52), "START MISSION")
        self.btn_continue = Button((910, 605, 330, 42), "CONTINUE", GREEN, 20)
        self.btn_opts = [Button((230, 250 + i * 85, 820, 70), f"{k}.  {t}", CYAN, 21, left=True)
                         for i, (k, t) in enumerate(OPTIONS)]
        self.btn_complete = Button((490, 545, 300, 50), "COMPLETE MISSION", GREEN)
        self.btn_retry = Button((490, 520, 300, 50), "TRY AGAIN", RED)
        self.btn_return = Button((490, 628, 300, 44), "RETURN TO ATHENA")
        self.btn_replay = Button((490, 400, 300, 50), "REPLAY MISSION 01")
        self.btn_quit = Button((490, 470, 300, 50), "EXIT MISSION", GREY)

        self.state, self.t = "INTRO", 0.0
        self.fade, self.next = 255.0, None
        self.reset_mission()

    # ----- mission data ---------------------------------------------------
    def reset_mission(self):
        self.files = make_files()
        self.drag = None
        self.scan_file, self.scan_t, self.shown_prog = None, 0.0, 0.0
        self.threats = set()
        self.result = None            # last scanned file (for the result card)
        self.notice, self.notice_t = "", 0.0
        self.flash = 0.0
        self.fail_choice = None
        self.quarantined = False
        self.say("Raj, the USB drive is untrusted. Never open unknown files before scanning them.")

    def say(self, msg):
        self.ath_text, self.ath_t = msg, 0.0

    @property
    def n_scanned(self):
        return sum(f.scanned for f in self.files)

    @property
    def all_scanned(self):
        return self.n_scanned == len(self.files) and self.scan_file is None

    @property
    def correct_id(self):
        return self.threats == {f.name for f in self.files if f.suspicious}

    # ----- state changes ----------------------------------------------------
    def go(self, state):
        if self.next is None:
            self.next = state

    def enter(self, state):
        self.state, self.t = state, 0.0
        if state == "FAILURE":
            self.say("Don't worry, Raj. Cybersecurity is about learning from mistakes. "
                     "Let's review the situation and try again.")
            self.snd.play("alert")
        elif state == "SUCCESS":
            self.quarantined = True
            self.say("Excellent work, Raj! The suspicious files have been isolated. Quarantining a "
                     "suspected threat helps prevent it from being accessed or executed. Remember to "
                     "follow your organization's security procedures.")
            self.snd.play("ok")

    # ----- coordinates -------------------------------------------------------
    def to_canvas(self, pos):
        return ((pos[0] - self.off[0]) / self.scale, (pos[1] - self.off[1]) / self.scale)

    def present(self):
        ww, wh = self.screen.get_size()
        self.scale = min(ww / W, wh / H)
        size = (int(W * self.scale), int(H * self.scale))
        self.off = ((ww - size[0]) // 2, (wh - size[1]) // 2)
        self.screen.fill((0, 0, 0))
        if size == (W, H):
            self.screen.blit(self.canvas, self.off)
        else:
            self.screen.blit(pygame.transform.smoothscale(self.canvas, size), self.off)
        pygame.display.flip()

    # ----- events ---------------------------------------------------------------
    def on_down(self, pos):
        if self.btn_sound.hit(pos):
            self.toggle_sound()
            return
        st = self.state
        if st == "INTRO":
            if self.intro_done() and self.btn_start.hit(pos):
                self.snd.play("click")
                self.reset_mission()
                self.go("SCANNING")
            else:   # click = skip the typing effect
                self.t = max(self.t, 3.0 + INTRO_CHARS / 45 + 0.1)
        elif st == "SCANNING":
            if self.all_scanned and self.btn_continue.hit(pos):
                self.snd.play("click")
                self.say("Well done, Raj. We have identified suspicious files. Now we must decide how to handle them.")
                self.go("DECISION")
                return
            for f in reversed(self.files):
                if f.home.collidepoint(pos):
                    self.drag = f
                    f.offset = (pos[0] - f.home.centerx, pos[1] - f.home.centery)
                    break
        elif st == "DECISION":
            for (key, _), b in zip(OPTIONS, self.btn_opts):
                if b.hit(pos):
                    self.snd.play("click")
                    if key == "C":
                        self.go("SUCCESS")
                    else:
                        self.fail_choice = key
                        self.go("FAILURE")
        elif st == "SUCCESS" and self.t > 3.4 and self.btn_complete.hit(pos):
            self.snd.play("win")
            self.go("COMPLETE")

        elif st == "COMPLETE" and self.btn_return.hit(pos):
            self.snd.play("click")

            status_path = os.path.join(
                os.path.dirname(os.path.abspath(__file__)),
                "mission_status.txt"
            )

            try:
                with open(status_path, "w", encoding="utf-8") as status_file:
                    tatus_file.write("SUCCESS")

                print("MISSION_SUCCESS: Returning to ATHENA.")

            except OSError as e:
                print("Could not notify Unity:", e)
                return

            raise BackToHub()
        elif st == "FAILURE" and self.btn_retry.hit(pos):
            self.snd.play("click")
            self.reset_mission()
            self.go("SCANNING")
        
        elif st == "MENU":
            if self.btn_replay.hit(pos):
                self.snd.play("click")
                self.reset_mission()
                self.go("INTRO")
            elif self.btn_quit.hit(pos):
                raise BackToHub()

    def on_up(self, pos):
        f, self.drag = self.drag, None
        if f is None or self.state != "SCANNING":
            return
        ghost = f.home.move(pos[0] - f.home.centerx - f.offset[0], pos[1] - f.home.centery - f.offset[1])
        if not ghost.colliderect(pygame.Rect(910, 205, 330, 130)):
            return
        if f.scanned:
            self.set_notice(f"{f.name} was already scanned.")
        elif self.scan_file:
            self.set_notice("Scanner busy - wait for the current scan.")
        else:
            self.scan_file, self.scan_t = f, 0.0
            self.snd.play("scan")

    def toggle_sound(self):
        self.snd.enabled = not self.snd.enabled
        self.btn_sound.label = "SOUND: ON" if self.snd.enabled else "SOUND: OFF"
        self.snd.play("click")

    def set_notice(self, msg):
        self.notice, self.notice_t = msg, 2.5

    def intro_done(self):
        return (self.t - 3.0) * 45 >= INTRO_CHARS

    # ----- update -----------------------------------------------------------------
    def update(self, dt):
        self.t += dt
        self.clock_t += dt
        self.ath_t += dt
        self.notice_t = max(0, self.notice_t - dt)
        self.flash = max(0, self.flash - dt * 1.5)
        for p in self.particles:
            p[1] -= p[2] * dt
            if p[1] < 0:
                p[0], p[1] = random.uniform(0, W), H
        # fade transitions
        if self.next:
            self.fade = min(255, self.fade + dt * 700)
            if self.fade >= 255:
                self.enter(self.next)
                self.next = None
        else:
            self.fade = max(0, self.fade - dt * 500)
        # button hover
        groups = {"INTRO": [self.btn_start], "SCANNING": [self.btn_continue], "DECISION": self.btn_opts,
                  "SUCCESS": [self.btn_complete], "FAILURE": [self.btn_retry], "COMPLETE": [self.btn_return],
                  "MENU": [self.btn_replay, self.btn_quit]}
        for b in groups.get(self.state, []) + [self.btn_sound]:
            b.update(self.mouse, dt)
        if self.state == "SCANNING":
            self.update_scan(dt)

    def update_scan(self, dt):
        target = 0.0
        if self.scan_file:
            self.scan_t += dt
            target = min(1.0, self.scan_t / SCAN_TIME)
            self.shown_prog += (target - self.shown_prog) * min(1, dt * 10)
            if self.scan_t >= SCAN_TIME:
                self.finish_scan(self.scan_file)
        else:
            self.shown_prog += (0 - self.shown_prog) * min(1, dt * 4)

    def finish_scan(self, f):
        f.scanned, self.result, self.scan_file = True, f, None
        self.shown_prog = 1.0
        if f.suspicious:
            first = not self.threats
            self.threats.add(f.name)
            self.flash = 1.0
            self.snd.play("alert")
            self.say("Warning! This file has been flagged as suspicious. Do not execute it." if first
                     else f"Another threat: {f.name} is suspicious too. Keep it unopened.")
        else:
            self.snd.play("ok")
            self.say("This file passed our simulated scan. Remember, a clean scan does not "
                     "guarantee that a file is completely safe.")
        if self.n_scanned == len(self.files):
            self.say("Well done, Raj. We have identified suspicious files. Now we must decide how to handle them.")

    # ----- drawing: shared pieces -----------------------------------------------------
    def draw_bg(self, s):
        s.blit(self.bg, (0, 0))
        for x, y, sp in self.particles:
            pygame.draw.rect(s, (158, 192, 207), (x, y, 2, 2))
        s.blit(self.scanline, (0, (self.clock_t * 90) % H))

    def draw_bars(self, s):
        pygame.draw.rect(s, (255, 255, 255), (0, 0, W, 52))
        pygame.draw.line(s, CYAN, (0, 52), (W, 52), 2)
        text(s, "PROJECT ATHENA", font(22, True), CYAN, (20, 13))
        text(s, "|  MISSION 01  |  INFECTED PENDRIVE", font(22, True), WHITE, (230, 13))
        self.btn_sound.draw(s)
        pygame.draw.rect(s, (255, 255, 255), (0, 680, W, 40))
        pygame.draw.line(s, BLUE, (0, 680), (W, 680), 2)
        if self.quarantined:
            msg, col = "SYSTEM STATUS: SECURE - THREAT QUARANTINED", GREEN
        elif self.threats:
            msg, col = f"SYSTEM STATUS: ALERT - {len(self.threats)} THREAT(S) DETECTED", RED
        else:
            msg, col = "SYSTEM STATUS: MONITORING - USB DRIVE UNTRUSTED", AMBER
        pygame.draw.circle(s, col, (28, 700), 6 + int(1.5 * math.sin(self.clock_t * 5)))
        text(s, msg, font(16, True), col, (46, 691))
        text(s, f"FILES SCANNED {self.n_scanned}/6   |   THREATS {len(self.threats)}",
             font(16), GREY, (900, 691))

    def avatar(self, s, cx, cy, r=28):
        pulse = 3 * math.sin(self.clock_t * 3)
        pygame.draw.circle(s, (229, 235, 238), (cx, cy), int(r + 6 + pulse), 2)
        pygame.draw.circle(s, (230, 233, 236), (cx, cy), r)
        pygame.draw.circle(s, CYAN, (cx, cy), r, 2)
        for dx in (-9, 9):
            pygame.draw.circle(s, CYAN, (cx + dx, cy - 4), 4)
        pygame.draw.arc(s, CYAN, (cx - 12, cy - 2, 24, 16), math.pi * 1.15, math.pi * 1.85, 2)

    # ----- drawing: screens --------------------------------------------------------------
    def draw(self):
        s = self.canvas
        self.draw_bg(s)
        getattr(self, "draw_" + self.state.lower())(s)
        if self.flash > 0:      # subtle red flash on threat detection
            f = pygame.Surface((W, H), pygame.SRCALPHA)
            f.fill((255, 0, 30, int(55 * self.flash)))
            s.blit(f, (0, 0))
        if self.fade > 0:
            f = fade_surface(self.fade)
            s.blit(f, (0, 0))

    def draw_intro(self, s):
        t = self.t
        # digital rain
        for col in self.rain:
            col[1] += col[2] * 0.016
            if col[1] > H + 200:
                col[1] = random.uniform(-300, 0)
            for i in range(8):
                a = max(0, 90 - i * 12)
                text(s, random.choice("0123456789ABCDEF") if i == 0 else "01"[(i + int(col[1])) % 2],
                     font(14), CYAN, (col[0], col[1] - i * 16), alpha=a)
        la = int(255 * ease((t - 1.0) / 1.5))
        pygame.draw.polygon(s, CYAN, [(640 + 45 * math.cos(math.pi / 3 * k - math.pi / 2),
                                       95 + 45 * math.sin(math.pi / 3 * k - math.pi / 2)) for k in range(6)], 3)
        text(s, "A", font(40, True), CYAN, (640, 95), center=True, alpha=la)
        text(s, "PROJECT ATHENA", font(60, True), (158, 199, 215), (643, 172), center=True, alpha=la)
        text(s, "PROJECT ATHENA", font(60, True), WHITE, (640, 170), center=True, alpha=la)
        text(s, "CYBERSECURITY TRAINING SIMULATION", font(16), GREY, (640, 215), center=True, alpha=la)
        if t > 2.8:
            panel(s, (170, 250, 940, 310))
            n, y = int((t - 3.0) * 45), 270
            for txt, col, size, bold in INTRO_PARAS:
                if n <= 0:
                    break
                y = paragraph(s, txt, font(size, bold), col, 195, y, 890, n) + 12
                n -= len(txt)
        if self.intro_done():
            self.btn_start.draw(s)

    def draw_athena_panel(self, s, rect):
        panel(s, rect, CYAN)
        self.avatar(s, rect[0] + 50, rect[1] + 55)
        text(s, "ATHENA", font(24, True), CYAN, (rect[0] + 95, rect[1] + 32))
        text(s, "Virtual Security Assistant", font(14), GREY, (rect[0] + 95, rect[1] + 62))
        pygame.draw.line(s, (158, 192, 207), (rect[0] + 14, rect[1] + 102), (rect[0] + rect[2] - 14, rect[1] + 102))
        paragraph(s, self.ath_text, font(17), WHITE, rect[0] + 16, rect[1] + 114, rect[2] - 32, int(self.ath_t * 55), 22)

    def draw_scanning(self, s):
        self.draw_bars(s)
        self.draw_athena_panel(s, (20, 70, 340, 350))
        # objective panel
        panel(s, (20, 435, 340, 225), BLUE)
        text(s, "MISSION OBJECTIVE", font(18, True), CYAN, (36, 448))
        paragraph(s, "OBJECTIVE: Scan the USB drive, identify suspicious files, and quarantine the "
                  "threat before it can infect Raj's laptop.", font(15), WHITE, 36, 478, 308, lh=19)
        text(s, f"Files scanned:  {self.n_scanned} / 6", font(16, True), GREEN, (36, 585))
        text(s, f"Threats flagged: {len(self.threats)}", font(16, True), RED if self.threats else GREY, (36, 607))
        text(s, "Drag a file onto the scanner  >>", font(14), GREY, (36, 633))
        self.draw_laptop(s)
        self.draw_scanner(s)
        if self.drag:   # dragged file follows the mouse, drawn on top
            self.draw_file(s, self.drag, self.drag.home.move(
                self.mouse[0] - self.drag.home.centerx - self.drag.offset[0],
                self.mouse[1] - self.drag.home.centery - self.drag.offset[1]), dragging=True)

    def draw_laptop(self, s):
        pygame.draw.rect(s, (232, 233, 237), (350, 632, 540, 16), border_radius=8)
        panel(s, (375, 70, 490, 560), BLUE, alpha=230)
        win = pygame.Rect(390, 85, 460, 530)
        pygame.draw.rect(s, (230, 231, 234), win, border_radius=4)
        pygame.draw.rect(s, (232, 235, 240), (win.x, win.y, win.w, 30), border_top_left_radius=4, border_top_right_radius=4)
        text(s, "File Explorer", font(15, True), WHITE, (win.x + 10, win.y + 7))
        pygame.draw.rect(s, (230, 230, 232), (win.x + 8, win.y + 34, win.w - 16, 26), border_radius=3)
        text(s, "E:\\   USB DRIVE (UNTRUSTED)", font(14), AMBER, (win.x + 16, win.y + 40))
        for f in self.files:
            if f is self.drag:
                pygame.draw.rect(s, (232, 234, 237), f.home, 1, border_radius=6)   # empty slot
            else:
                self.draw_file(s, f, f.home)
        draw_icon(s, "usb", 440, 520, 56)
        text(s, "USB DRIVE (E:) CONNECTED", font(15, True), CYAN, (480, 505))
        text(s, "Source: unknown  |  6 items", font(13), GREY, (480, 528))
        text(s, "Status: NOT YET TRUSTED", font(13), AMBER, (480, 548))

    def draw_file(self, s, f, r, dragging=False):
        hover = r.collidepoint(self.mouse) and not self.drag
        if hover or dragging or f is self.scan_file:
            pulse = 0.5 + 0.5 * math.sin(self.clock_t * 8) if f is self.scan_file else 1
            pygame.draw.rect(s, mix(PANEL, CYAN, 0.12 + 0.18 * pulse), r, border_radius=6)
        if f.scanned:
            col = RED if f.suspicious else GREEN
            pygame.draw.rect(s, col, r, 2, border_radius=6)
            pygame.draw.circle(s, col, (r.right - 14, r.y + 14), 10)
            text(s, "!" if f.suspicious else "OK", font(12 if f.suspicious else 10, True), (0, 0, 0),
                 (r.right - 14, r.y + 14), center=True)
        draw_icon(s, f.kind, r.centerx, r.y + 52, 64)
        y = r.y + 92
        for line in wrap_chars(font(13, True), f.name, r.w - 10)[:2]:
            text(s, line, font(13, True), WHITE, (r.centerx, y), center=True)
            y += 16
        text(s, f.ftype, font(12), GREY, (r.centerx, r.y + 134), center=True)

    def draw_scanner(self, s):
        busy = self.scan_file is not None
        panel(s, (880, 70, 390, 590), CYAN)
        # radar-style scanner icon
        cx, cy = 1075, 138
        pulse = 0.5 + 0.5 * math.sin(self.clock_t * (8 if busy else 2.5))
        for r in (14, 30, 46):
            pygame.draw.circle(s, mix((196, 226, 234), CYAN, pulse), (cx, cy), r, 2)
        ang = self.clock_t * (6 if busy else 1.2)
        pygame.draw.line(s, GREEN, (cx, cy), (cx + 46 * math.cos(ang), cy + 46 * math.sin(ang)), 3)
        text(s, "ANTIVIRUS SCANNER", font(16, True), CYAN, (1075, 196), center=True)
        # drop zone (glows brighter while a file is dragged over it)
        zone = pygame.Rect(910, 215, 330, 120)
        over = self.drag and zone.collidepoint(self.mouse)
        panel(s, zone, GREEN if over else CYAN, alpha=120, glow=0.5 + 0.5 * pulse + (1 if over else 0))
        text(s, "DROP FILE HERE", font(20, True), WHITE, (zone.centerx, zone.centery - 10), center=True)
        text(s, "drag from the USB drive", font(14), GREY, (zone.centerx, zone.centery + 18), center=True)
        # progress bar
        bar = pygame.Rect(910, 350, 330, 22)
        pygame.draw.rect(s, (230, 230, 232), bar, border_radius=5)
        fill = bar.copy()
        fill.w = int(bar.w * self.shown_prog)
        if fill.w > 0:
            pygame.draw.rect(s, CYAN, fill, border_radius=5)
        pygame.draw.rect(s, BLUE, bar, 2, border_radius=5)
        text(s, f"{int(self.shown_prog * 100)}%", font(14, True), WHITE, bar.center, center=True)
        # status message
        if busy:
            p = self.scan_t / SCAN_TIME
            msg = ("Initializing scanner..." if p < .33 else "Analyzing file signatures..." if p < .66
                   else "Checking behaviour patterns...")
            text(s, f"SCANNING: {self.scan_file.name}", font(14), WHITE, (1075, 384), center=True)
            text(s, msg, font(14), CYAN, (1075, 402), center=True)
        else:
            a = int(160 + 95 * pulse)
            text(s, "READY TO SCAN", font(20, True), CYAN, (1075, 392), center=True, alpha=a)
        if self.notice_t > 0:
            text(s, self.notice, font(13), AMBER, (1075, 420), center=True)
        # result card
        card = pygame.Rect(910, 435, 330, 125)
        f = self.result
        col = GREY if f is None else RED if f.suspicious else GREEN
        panel(s, card, col, alpha=150, glow=0.4)
        if f is None:
            paragraph(s, "No file scanned yet. Drag a file into the drop zone.", font(15), GREY, card.x + 12, card.y + 14, 306)
        else:
            text(s, "THREAT DETECTED" if f.suspicious else "NO THREAT DETECTED", font(21, True), col, (card.x + 12, card.y + 10))
            text(s, f.name, font(15, True), WHITE, (card.x + 12, card.y + 38))
            paragraph(s, f.info, font(14), WHITE, card.x + 12, card.y + 62, 306, lh=18)
        text(s, f"Scanned {self.n_scanned}/6   Threats {len(self.threats)}", font(14), GREY, (1075, 580), center=True)
        if self.all_scanned:
            self.btn_continue.draw(s)

    def draw_decision(self, s):
        self.draw_bars(s)
        panel(s, (190, 90, 900, 560), RED, glow=0.4 + 0.3 * math.sin(self.clock_t * 4))
        text(s, "ATHENA SECURITY ALERT", font(36, True), RED, (640, 135), center=True)
        text(s, "Suspicious files have been detected on the USB drive. What should you do next?",
             font(18), WHITE, (640, 195), center=True)
        text(s, "Choose carefully.", font(14), GREY, (640, 225), center=True)
        for b in self.btn_opts:
            b.draw(s)

    def draw_failure(self, s):
        self.draw_bars(s)
        panel(s, (190, 90, 900, 560), RED, glow=0.8)
        text(s, "SECURITY RISK", font(44, True), RED, (640, 140), center=True)
        key = self.fail_choice or "A"
        choice = dict(OPTIONS).get(key, "")
        paragraph(s, f"You chose {key}: {choice}", font(17), GREY, 240, 200, 800)
        paragraph(s, WRONG.get(key, ""), font(24, True), WHITE, 240, 250, 800, lh=32)
        text(s, "ATHENA:", font(18, True), CYAN, (240, 345))
        paragraph(s, self.ath_text, font(20), WHITE, 240, 378, 800, int(self.ath_t * 55), 28)
        self.btn_retry.draw(s)

    def draw_success(self, s):
        self.draw_bars(s)
        panel(s, (190, 90, 900, 560), GREEN, glow=0.5 + 0.4 * ease(self.t))
        text(s, "THREAT SUCCESSFULLY QUARANTINED", font(32, True), GREEN, (640, 135), center=True)
        vault = pygame.Rect(790, 190, 220, 170)
        panel(s, vault, GREEN, alpha=120, glow=1.0)
        draw_icon(s, "lock", vault.centerx, vault.centery - 12, 72)
        text(s, "QUARANTINE", font(16, True), GREEN, (vault.centerx, vault.bottom - 18), center=True)
        sus = [f for f in self.files if f.suspicious]
        for i, f in enumerate(sus):      # files slide into the vault one after another
            e = ease((self.t - 0.6 - i * 0.5) / 1.2)
            x = lerp(300 + i * 140, vault.centerx, e)
            y = lerp(265, vault.centery - 12, e)
            draw_icon(s, "exe", x, y, lerp(64, 22, e), 255 * (1 - 0.8 * e))
            if e < 0.2:
                text(s, f.name, font(11), RED, (x, y + 45), center=True)
        text(s, "ATHENA:", font(18, True), CYAN, (240, 385))
        paragraph(s, self.ath_text, font(20), WHITE, 240, 415, 800, int(self.ath_t * 55), 28)
        if self.t > 3.4:
            self.btn_complete.draw(s)

    def draw_complete(self, s):
        self.draw_bars(s)
        text(s, "MISSION 01 COMPLETED", font(42, True), GREEN, (640, 100), center=True)
        text(s, "INFECTED PENDRIVE \u2014 THREAT CONTAINED", font(22, True), CYAN, (640, 145), center=True)
        panel(s, (60, 180, 540, 430), GREEN)
        text(s, "MISSION REPORT", font(20, True), CYAN, (82, 198))
        rows = [("Files scanned", f"{self.n_scanned} / 6", WHITE),
                ("Suspicious files detected", f"{len(self.threats)} / 3", RED),
                ("Correct files identified", "YES" if self.correct_id else "NO", GREEN),
                ("Correct security action", "QUARANTINE", GREEN)]
        for i, (k, v, c) in enumerate(rows):
            text(s, k + ":", font(17), GREY, (82, 240 + i * 34))
            text(s, v, font(17, True), c, (420, 240 + i * 34))
        paragraph(s, "Summary: An untrusted USB drive was connected to Raj's laptop. You scanned every file, "
                  "separated the suspicious executables from the normal files, and quarantined the threat "
                  "instead of opening, copying or ignoring it.", font(16), WHITE, 82, 400, 496, lh=22)
        panel(s, (630, 180, 590, 430), CYAN)
        text(s, "WHAT YOU LEARNED", font(20, True), CYAN, (652, 198))
        y = 240
        for i, p in enumerate(LEARNING_POINTS, 1):
            y = paragraph(s, f"{i}. {p}", font(17), WHITE, 652, y, 545, lh=23) + 18
        self.btn_return.draw(s)

    def draw_menu(self, s):
        self.draw_bars(s)
        self.avatar(s, 640, 190, 44)
        text(s, "MISSION 01 COMPLETE", font(38, True), GREEN, (640, 290), center=True)
        text(s, "Athena is standing by for the next mission briefing...", font(18), GREY, (640, 340), center=True)
        text(s, "(Integration point: load Mission 02 here)", font(14), (130, 140, 165), (640, 365), center=True)
        self.btn_replay.draw(s)
        self.btn_quit.draw(s)

    # ----- main loop --------------------------------------------------------------------------
    def run(self):
        clock = pygame.time.Clock()
        while True:
            dt = min(clock.tick(FPS) / 1000, 0.05)
            self.mouse = self.to_canvas(pygame.mouse.get_pos())
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    raise BackToHub()
                elif e.type == pygame.KEYDOWN and e.key == pygame.K_m:
                    self.toggle_sound()
                elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1 and self.next is None:
                    self.on_down(self.to_canvas(e.pos))
                elif e.type == pygame.MOUSEBUTTONUP and e.button == 1:
                    self.on_up(self.to_canvas(e.pos))
            self.update(dt)
            self.draw()
            self.present()

if __name__ == "__main__":
    try:
        Game().run()
    except BackToHub:            # ESC / EXIT MISSION when this file is run on its own
        pygame.quit()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)
