"""
PROJECT ATHENA - Mission 03: TROJAN HORSE - THE HIDDEN THREAT      (mission03.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python mission03.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
"""
from athena_theme import *

# ================================================================ SETTINGS / TEXT
# One entry per process. cpu = (min, max) %, mem = (min, max) MB. Exactly one should be suspicious.
PROCESS_DEFS = [
    dict(name="Paisa Hiest Gift", publisher="Unknown", kind="gift", suspicious=True, cpu=(19, 25), mem=(410, 520)),
    dict(name="Photo Viewer", publisher="Verified Application", kind="photo", suspicious=False, cpu=(3, 8), mem=(120, 210)),
    dict(name="Music Player", publisher="Verified Application", kind="music", suspicious=False, cpu=(4, 9), mem=(140, 260)),
    dict(name="System Update", publisher="Verified Application", kind="gear", suspicious=False, cpu=(6, 13), mem=(90, 180)),
]
SHUFFLE_CARDS = True            # random card order each round so position gives no clue
SYSTEM_MEM_MB, TOTAL_MEM_MB = 3400, 8192
TROJAN_EXTRA_CPU = 22           # extra "slowness" caused by the running Trojan

INTRO_PARAS = [
    ("PROJECT ATHENA \u2014 SECURITY ALERT", RED, 22, True),
    ("Simran: I downloaded a Paisa Hiest gift from a website, but something strange is happening to my laptop.", WHITE, 17, False),
    ("My laptop has become unusually slow, and some of my files seem to have disappeared.", WHITE, 17, False),
    ("Athena: Simran, the gift you downloaded may have contained a Trojan Horse disguised as a legitimate application.", CYAN, 17, False),
    ("Athena: Let's investigate the running processes on your laptop and identify the suspicious activity.", CYAN, 17, False),
]
INTRO_CHARS = sum(len(p[0]) for p in INTRO_PARAS)
SAY = dict(
    start="Simran, your laptop is behaving unusually. Let's investigate the active applications. Simran, one of "
          "these processes is pretending to be a harmless application. Select the suspicious process to stop it.",
    normal="This process is not the suspicious one in this scenario. Keep investigating the other running applications.",
    threat="Excellent observation, Simran! This application has an unknown publisher and is behaving suspiciously. "
           "We should stop the process without opening it again.",
    stopped="The suspicious activity has stopped. However, stopping the process alone does not guarantee that the "
            "Trojan has been completely removed.",
    decision="Now that the suspicious process has stopped, let's take the appropriate steps to secure your laptop.",
    correct="Well done, Simran! Disconnecting from the network can help limit further communication from a suspected "
            "threat. Running a trusted security scan can help identify and remove malicious software. If the problem "
            "continues, seek help from a trusted technician.",
)
OPTIONS = [
    ("A", "Open the gift again to see if it works."),
    ("B", "Disconnect the laptop from Wi-Fi and run a trusted security scan."),
    ("C", "Ignore the issue because the process has stopped."),
    ("D", "Download another copy of the gift from a different website."),
]
WRONG = {
    "A": "Opening the suspicious gift again may execute the Trojan or trigger further malicious activity. "
         "Do not reopen suspicious downloads.",
    "C": "Stopping a suspicious process does not guarantee that the Trojan has been removed. Further security "
         "checks are still important.",
    "D": "Downloading another copy from an unknown website may expose the laptop to another suspicious application.",
}
CHECKLIST = ["Suspicious process stopped.", "Network disconnected in the simulation.",
             "Trusted security scan recommended.", "Further technical help recommended if needed."]
LEARNING = [
    "A Trojan Horse disguises itself as legitimate or useful software.",
    "Unknown downloads can contain malicious programs.",
    "Suspicious processes should not be opened or executed.",
    "Stopping a process does not necessarily remove the malware.",
    "Use trusted security tools and seek technical help when necessary.",
]


# ================================================================ simulation (no drawing here)
class Process:
    """One fictional process with simulated CPU / memory values."""

    def __init__(self, d):
        self.name, self.publisher, self.kind, self.suspicious = d["name"], d["publisher"], d["kind"], d["suspicious"]
        self.base_cpu, self.base_mem = random.uniform(*d["cpu"]), random.uniform(*d["mem"])
        self.phase = random.uniform(0, 6)
        self.running = True
        self.cpu, self.mem = self.base_cpu, self.base_mem
        self.h = 0.0                        # hover animation 0..1 (used by the UI)

    def update(self, t):
        if self.running:                    # gentle wobble so numbers feel alive
            self.cpu = max(0.5, self.base_cpu + 2 * math.sin(t * 1.7 + self.phase))
            self.mem = self.base_mem + 6 * math.sin(t * 0.9 + self.phase)
        else:
            self.cpu = self.mem = 0.0


class ProcessSim:
    def __init__(self):
        self.reset()

    def reset(self):
        self.procs = [Process(d) for d in PROCESS_DEFS]
        if SHUFFLE_CARDS:
            random.shuffle(self.procs)
        self.t, self.stopped = 0.0, False
        self.sys_cpu = random.uniform(9, 13)
        self.cpu_shown, self.mem_shown = 22.0, 42.0      # start low, then ramp up -> "laptop is slow"
        self.history, self.sample_t = [22.0] * 80, 0.0

    @property
    def trojan(self):
        return next(p for p in self.procs if p.suspicious)

    def stop_trojan(self):
        self.trojan.running = False
        self.stopped = True

    def update(self, dt):
        self.t += dt
        for p in self.procs:
            p.update(self.t)
        cpu = self.sys_cpu + sum(p.cpu for p in self.procs)
        if self.trojan.running:
            cpu += TROJAN_EXTRA_CPU + 8 * math.sin(self.t * 3)
        mem = 100.0 * (SYSTEM_MEM_MB + sum(p.mem for p in self.procs)) / TOTAL_MEM_MB
        k = min(1.0, dt * 2.0)               # smooth animation toward the target values
        self.cpu_shown += (min(99, cpu) - self.cpu_shown) * k
        self.mem_shown += (mem - self.mem_shown) * k
        self.sample_t += dt
        if self.sample_t >= 0.1:
            self.sample_t = 0.0
            jitter = random.uniform(-4, 4) if self.trojan.running else random.uniform(-1.5, 1.5)
            self.history = self.history[1:] + [max(1, min(99, self.cpu_shown + jitter))]


# ================================================================ UI pieces
class Card(Button):
    """Large answer card with wrapped text."""

    def __init__(self, rect, key, label):
        super().__init__(rect, label)
        self.key = key

    def draw(self, s):
        panel(s, self.rect, CYAN, alpha=235, glow=0.3 + self.h)
        pygame.draw.rect(s, tuple(int(lerp(a, b, self.h * 0.3)) for a, b in zip(PANEL, CYAN)),
                         self.rect.inflate(-6, -6), border_radius=6)
        c = (self.rect.x + 45, self.rect.centery)
        pygame.draw.circle(s, CYAN, c, 24, 2)
        text(s, self.key, font(26, True), CYAN, c, center=True)
        f = font(20, True)
        lines = wrap(f, self.label, self.rect.w - 110)
        y = self.rect.centery - len(lines) * 13
        for ln in lines:
            text(s, ln, f, WHITE, (self.rect.x + 85, y))
            y += 26


def draw_proc_icon(surf, kind, cx, cy, size=64, alpha=255):
    """Process icons built from shapes: gift, photo, music, gear."""
    s = pygame.Surface((64, 64), pygame.SRCALPHA)
    if kind == "gift":
        pygame.draw.rect(s, (200, 50, 90), (10, 28, 44, 28), border_radius=3)
        pygame.draw.rect(s, (235, 75, 115), (8, 21, 48, 10), border_radius=3)
        pygame.draw.rect(s, AMBER, (29, 21, 6, 35))
        pygame.draw.ellipse(s, AMBER, (16, 7, 17, 14), 3)
        pygame.draw.ellipse(s, AMBER, (31, 7, 17, 14), 3)
        pygame.draw.polygon(s, AMBER, [(54, 40), (63, 56), (45, 56)])     # subtle warning badge
        pygame.draw.line(s, (110, 70, 0), (54, 45), (54, 50), 2)
    elif kind == "photo":
        pygame.draw.rect(s, (232, 235, 239), (8, 12, 48, 40), border_radius=3)
        pygame.draw.circle(s, AMBER, (42, 25), 5)
        pygame.draw.polygon(s, (40, 160, 140), [(10, 50), (26, 28), (38, 44), (46, 36), (54, 50)])
        pygame.draw.rect(s, (170, 200, 240), (8, 12, 48, 40), 3, border_radius=3)
    elif kind == "music":
        pygame.draw.circle(s, WHITE, (22, 46), 8)
        pygame.draw.circle(s, WHITE, (44, 40), 8)
        pygame.draw.line(s, WHITE, (29, 46), (29, 16), 4)
        pygame.draw.line(s, WHITE, (51, 40), (51, 12), 4)
        pygame.draw.polygon(s, WHITE, [(29, 16), (51, 12), (51, 21), (29, 25)])
    else:  # gear
        for k in range(8):
            a = k * math.pi / 4
            pygame.draw.line(s, (90, 140, 210), (32 + 14 * math.cos(a), 32 + 14 * math.sin(a)),
                             (32 + 25 * math.cos(a), 32 + 25 * math.sin(a)), 8)
        pygame.draw.circle(s, (184, 201, 228), (32, 32), 19)
        pygame.draw.circle(s, (230, 231, 233), (32, 32), 7)
    if size != 64:
        s = pygame.transform.smoothscale(s, (int(size), int(size)))
    if alpha < 255:
        s.set_alpha(int(alpha))
    surf.blit(s, s.get_rect(center=(cx, cy)))


# ================================================================ the game
def mmss(t):
    return f"{int(t) // 60:02d}:{int(t) % 60:02d}"


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Mission 03: Trojan Horse")
        info = pygame.display.Info()
        k = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * k), int(H * k)), pygame.RESIZABLE)
        self.canvas = pygame.Surface((W, H))
        self.scale, self.off, self.mouse = 1.0, (0, 0), (0, 0)
        self.snd = Sound()
        self.clock_t = 0.0

        self.bg = make_bg()
        self.scanline = pygame.Surface((W, 3), pygame.SRCALPHA)
        self.scanline.fill((*CYAN, 34))
        self.particles = [[random.uniform(0, W), random.uniform(0, H), random.uniform(8, 30)] for _ in range(60)]
        self.room = build_room_bright()
        self.stars = [(random.randint(120, 400), random.randint(65, 200), random.uniform(0, 6)) for _ in range(25)]
        self.cone = pygame.Surface((W, H), pygame.SRCALPHA)       # warm lamp light
        pygame.draw.polygon(self.cone, (255, 220, 140, 26), [(1000, 244), (1052, 236), (1130, 335), (800, 335)])
        for rad, a in ((150, 10), (100, 14), (60, 20), (30, 30)):
            pygame.draw.circle(self.cone, (255, 214, 130, a // 2), (1030, 232), rad)

        self.btn_sound = Button((1120, 9, 140, 34), "SOUND: ON", GREY, 15)
        self.btn_invest = Button((490, 650, 300, 52), "INVESTIGATE")
        self.btn_stop = Button((0, 0, 300, 50), "STOP PROCESS", RED)
        self.btn_cont_inv = Button((0, 0, 400, 50), "CONTINUE INVESTIGATION", AMBER, 20)
        self.btn_continue = Button((0, 0, 300, 50), "CONTINUE", GREEN)
        self.btn_complete = Button((490, 580, 300, 50), "COMPLETE MISSION", GREEN)
        self.btn_retry = Button((490, 540, 300, 50), "TRY AGAIN", RED)
        self.btn_return = Button((490, 628, 300, 44), "RETURN TO ATHENA")
        self.btn_replay = Button((490, 400, 300, 50), "REPLAY MISSION 03")
        self.btn_quit = Button((490, 470, 300, 50), "EXIT MISSION", GREY)
        self.cards = [Card((200 + (i % 2) * 450, 235 + (i // 2) * 150, 430, 130), k, t)
                      for i, (k, t) in enumerate(OPTIONS)]

        self.sim = ProcessSim()
        self.state, self.t = "INTRO", 0.0
        self.fade, self.next = 255.0, None        # starts black and fades in (cinematic opening)
        self.ath_text, self.ath_t = "", 0.0
        self.new_round()

    # ---- round / dialogue
    def new_round(self):
        self.sim.reset()
        self.sel = None                # currently selected Process
        self.mt = 0.0                  # timer for popup typewriter
        self.flash, self.stab_t = 0.0, 0.0
        self.choice = None
        self.say(SAY["start"])

    def say(self, msg):
        self.ath_text, self.ath_t = msg, 0.0

    # ---- state machine
    def go(self, state, fade=True):
        """Fade to a new state (big scene changes) or switch instantly (small in-game steps)."""
        if self.next is not None:
            return
        if fade:
            self.next = state
        else:
            self.enter(state)

    def enter(self, state):
        self.state, self.t, self.mt = state, 0.0, 0.0
        if state == "PROCESS_IDENTIFIED":
            self.flash = 1.0
            self.snd.play("alert")
            self.say(SAY["threat"])
        elif state == "PROCESS_STOPPED":
            self.sim.stop_trojan()
            self.stab_t = 0.0
            self.snd.play("scan")
            self.say(SAY["stopped"])
        elif state == "DECISION":
            self.choice = None
            self.say(SAY["decision"])
        elif state == "FEEDBACK":
            if self.choice == "B":
                self.snd.play("win")
                self.say(SAY["correct"])
            else:
                self.snd.play("alert")

    # ---- window helpers
    def to_canvas(self, pos):
        return ((pos[0] - self.off[0]) / self.scale, (pos[1] - self.off[1]) / self.scale)

    def present(self):
        ww, wh = self.screen.get_size()
        self.scale = min(ww / W, wh / H)
        size = (int(W * self.scale), int(H * self.scale))
        self.off = ((ww - size[0]) // 2, (wh - size[1]) // 2)
        self.screen.fill((0, 0, 0))
        self.screen.blit(self.canvas if size == (W, H) else pygame.transform.smoothscale(self.canvas, size), self.off)
        pygame.display.flip()

    def toggle_sound(self):
        self.snd.enabled = not self.snd.enabled
        self.btn_sound.label = "SOUND: ON" if self.snd.enabled else "SOUND: OFF"
        self.snd.play("click")

    @staticmethod
    def slot(i):
        return pygame.Rect(410 + i * 202, 218, 192, 178)       # process card position

    @staticmethod
    def row(i):
        return pygame.Rect(410, 432 + i * 25, 800, 24)         # process table row

    def popup_open(self):
        return (self.state == "PROCESS_IDENTIFIED" or (self.state == "INVESTIGATION" and self.sel is not None)
                or (self.state == "PROCESS_STOPPED" and self.t > 1.5))

    # ---- input
    def intro_done(self):
        return (self.t - 2.0) * 45 >= INTRO_CHARS

    def on_down(self, pos):
        if self.btn_sound.hit(pos):
            return self.toggle_sound()
        st = self.state
        if st == "INTRO":
            if self.intro_done() and self.btn_invest.hit(pos):
                self.snd.play("click")
                self.new_round()
                self.go("INVESTIGATION")
            else:
                self.t = max(self.t, 2.0 + INTRO_CHARS / 45 + 0.1)      # click = skip typing
        elif st == "INVESTIGATION":
            if self.sel is not None:                                    # 'looks normal' popup is open
                if self.btn_cont_inv.hit(pos):
                    self.snd.play("click")
                    self.sel = None
                return
            for i, p in enumerate(self.sim.procs):
                if self.slot(i).collidepoint(pos) or self.row(i).collidepoint(pos):
                    self.pick(p)
                    break
        elif st == "PROCESS_IDENTIFIED" and self.btn_stop.hit(pos):
            self.snd.play("click")
            self.go("PROCESS_STOPPED", fade=False)
        elif st == "PROCESS_STOPPED" and self.t > 1.5 and self.btn_continue.hit(pos):
            self.snd.play("click")
            self.go("DECISION")
        elif st == "DECISION":
            for c in self.cards:
                if c.hit(pos):
                    self.choice = c.key
                    self.go("FEEDBACK", fade=False)
                    break
        elif st == "FEEDBACK":
            if self.choice == "B" and self.btn_complete.hit(pos):
                self.snd.play("click")
                self.go("COMPLETE")
            elif self.choice != "B" and self.btn_retry.hit(pos):
                self.snd.play("click")
                self.go("DECISION", fade=False)                         # keeps mini-game progress
        elif st == "COMPLETE" and self.btn_return.hit(pos):
            self.snd.play("click")
            self.go("MENU")
        elif st == "MENU":
            if self.btn_replay.hit(pos):
                self.snd.play("click")
                self.new_round()
                self.go("INTRO")
            elif self.btn_quit.hit(pos):
                raise BackToHub()

    def pick(self, p):
        if not p.running:
            return
        self.sel, self.mt = p, 0.0
        if p.suspicious:
            self.go("PROCESS_IDENTIFIED", fade=False)
        else:
            self.snd.play("click")
            self.say(SAY["normal"])

    # ---- update
    def update(self, dt):
        self.t += dt
        self.mt += dt
        self.clock_t += dt
        self.ath_t += dt
        self.flash = max(0, self.flash - dt * 1.5)
        if self.sim.stopped:
            self.stab_t += dt
        for p in self.particles:
            p[1] -= p[2] * dt
            if p[1] < 0:
                p[0], p[1] = random.uniform(0, W), H
        if self.next:
            self.fade = min(255, self.fade + dt * 700)
            if self.fade >= 255:
                self.enter(self.next)
                self.next = None
        else:
            self.fade = max(0, self.fade - dt * 500)
        self.sim.update(dt)
        free = not self.popup_open() and self.state == "INVESTIGATION"
        for i, p in enumerate(self.sim.procs):
            hover = free and p.running and (self.slot(i).collidepoint(self.mouse) or self.row(i).collidepoint(self.mouse))
            p.h += ((1.0 if hover else 0.0) - p.h) * min(1, dt * 12)
        groups = {"INTRO": [self.btn_invest], "PROCESS_IDENTIFIED": [self.btn_stop],
                  "INVESTIGATION": [self.btn_cont_inv], "PROCESS_STOPPED": [self.btn_continue],
                  "DECISION": self.cards, "FEEDBACK": [self.btn_complete, self.btn_retry],
                  "COMPLETE": [self.btn_return], "MENU": [self.btn_replay, self.btn_quit]}
        for b in groups.get(self.state, []) + [self.btn_sound]:
            b.update(self.mouse, dt)

    # ---- shared drawing
    def progress(self):
        return {"INVESTIGATION": (0, "IDENTIFY THE TROJAN"), "PROCESS_IDENTIFIED": (1, "STOP THE PROCESS"),
                "PROCESS_STOPPED": (2, "SECURE THE LAPTOP"), "DECISION": (2, "CHOOSE AN ACTION"),
                "FEEDBACK": (2, "CHOOSE AN ACTION")}.get(self.state, (3, "MISSION COMPLETE"))

    def draw_bars(self, s):
        stable = self.sim.stopped
        pygame.draw.rect(s, (255, 255, 255), (0, 0, W, 52))
        pygame.draw.line(s, CYAN, (0, 52), (W, 52), 2)
        text(s, "PROJECT ATHENA", font(22, True), CYAN, (20, 13))
        text(s, "|  MISSION 03  |  TROJAN HORSE \u2014 THE HIDDEN THREAT", font(19, True), WHITE, (230, 15))
        col = GREEN if stable else RED
        pygame.draw.circle(s, col, (925, 26), 6 + int(1.5 * math.sin(self.clock_t * 5)))
        text(s, "STABLE" if stable else "UNSTABLE", font(16, True), col, (941, 17))
        self.btn_sound.draw(s)
        pygame.draw.rect(s, (255, 255, 255), (0, 680, W, 40))
        pygame.draw.line(s, BLUE, (0, 680), (W, 680), 2)
        n, label = self.progress()
        lap = ("LAPTOP: STABLE", GREEN) if stable else ("LAPTOP: SLOW", AMBER)
        if stable:
            thr = ("THREAT: PROCESS STOPPED", GREEN)
        elif self.state == "PROCESS_IDENTIFIED":
            thr = ("THREAT: IDENTIFIED", RED)
        else:
            thr = ("THREAT: UNKNOWN", AMBER)
        text(s, lap[0], font(15, True), lap[1], (20, 691))
        text(s, thr[0], font(15, True), thr[1], (280, 691))
        text(s, f"PROGRESS {n}/3: {label}", font(15, True), WHITE, (640, 691))

    def avatar(self, s, cx, cy, r=28):
        pulse = 3 * math.sin(self.clock_t * 3)
        pygame.draw.circle(s, (229, 235, 238), (cx, cy), int(r + 6 + pulse), 2)
        pygame.draw.circle(s, (230, 233, 236), (cx, cy), r)
        pygame.draw.circle(s, CYAN, (cx, cy), r, 2)
        for dx in (-9, 9):
            pygame.draw.circle(s, CYAN, (cx + dx, cy - 4), 4)
        pygame.draw.arc(s, CYAN, (cx - 12, cy - 2, 24, 16), math.pi * 1.15, math.pi * 1.85, 2)

    def draw_side(self, s):
        panel(s, (20, 70, 340, 310), CYAN)
        self.avatar(s, 70, 125)
        text(s, "ATHENA", font(24, True), CYAN, (115, 102))
        text(s, "Virtual Security Assistant", font(14), GREY, (115, 132))
        pygame.draw.line(s, (158, 192, 207), (34, 172), (346, 172))
        paragraph(s, self.ath_text, font(17), WHITE, 36, 182, 308, int(self.ath_t * 55), 22)
        panel(s, (20, 392, 340, 268), BLUE)
        text(s, "MISSION OBJECTIVE", font(17, True), CYAN, (36, 404))
        paragraph(s, "OBJECTIVE: Identify the suspicious process running on Simran's laptop and stop the "
                  "Trojan Horse before it causes further damage.", font(15), WHITE, 36, 430, 308, lh=19)
        pygame.draw.line(s, (158, 192, 207), (34, 538), (346, 538))
        text(s, "HOW TO PLAY", font(16, True), CYAN, (36, 546))
        for i, tip in enumerate(["Compare the running processes", "Check publisher and usage",
                                 "Click a process to inspect it", "Stop the suspicious one"]):
            text(s, f"{i + 1}. {tip}", font(14), GREY, (36, 570 + i * 21))

    def draw(self):
        s = self.canvas
        s.blit(self.bg, (0, 0))
        for x, y, _ in self.particles:
            pygame.draw.rect(s, (158, 192, 207), (x, y, 2, 2))
        s.blit(self.scanline, (0, (self.clock_t * 90) % H))
        getattr(self, "draw_" + self.state.lower())(s)
        if self.flash > 0:
            f = pygame.Surface((W, H), pygame.SRCALPHA)
            f.fill((255, 0, 30, int(60 * self.flash)))
            s.blit(f, (0, 0))
        if self.fade > 0:
            f = fade_surface(self.fade)
            s.blit(f, (0, 0))

    # ---- intro: Simran's bedroom
    def draw_intro(self, s):
        t = self.clock_t
        s.blit(self.room, (0, 0))
        for x, y, ph in self.stars:                               # twinkling stars
            pygame.draw.circle(s, (230, 235, 255), (x, y), 1 + int(0.5 + 0.5 * math.sin(t * 2 + ph)))
        s.blit(self.cone, (0, 0))
        scr = pygame.Rect(725, 185, 230, 132)                     # laptop screen: slow, loading
        glow = pygame.Surface((scr.w + 80, scr.h + 80), pygame.SRCALPHA)
        for i, a in ((40, 12), (25, 18), (12, 26)):
            pygame.draw.rect(glow, (60, 140, 255, int(a * (0.8 + 0.2 * math.sin(t * 2)))),
                             pygame.Rect(40 - i, 40 - i, scr.w + 2 * i, scr.h + 2 * i), border_radius=12)
        s.blit(glow, (scr.x - 40, scr.y - 40))
        pygame.draw.rect(s, (230, 233, 237), scr)
        a0 = t * 4
        pygame.draw.arc(s, CYAN, (scr.centerx - 22, scr.centery - 32, 44, 44), a0, a0 + 4, 4)
        text(s, "Not responding...", font(13), AMBER, (scr.centerx, scr.bottom - 24), center=True)
        warm = pygame.Surface((W, H), pygame.SRCALPHA)            # soft ambient light
        warm.fill((255, 200, 120, 10))
        s.blit(warm, (0, 0))
        n = int((self.t - 2.0) * 45)
        if self.t > 1.5:
            panel(s, (50, 428, 1180, 205), CYAN, alpha=215)
            y = 442
            for txt, col, size, bold in INTRO_PARAS:
                if n <= 0:
                    break
                y = paragraph(s, txt, font(size, bold), col, 76, y, 1130, n) + 8
                n -= len(txt)
        if self.intro_done():
            self.btn_invest.draw(s)

    # ---- the simulated Task Manager
    def draw_investigation(self, s):
        self.draw_bars(s)
        self.draw_side(s)
        self.draw_taskmgr(s)
        if self.sel is not None and self.state == "INVESTIGATION":
            r = self.popup(s, AMBER)
            text(s, "PROCESS APPEARS NORMAL", font(32, True), AMBER, (r.centerx, r.y + 55), center=True)
            text(s, f"Selected: {self.sel.name}", font(18, True), WHITE, (r.centerx, r.y + 105), center=True)
            paragraph(s, "This process is marked as a verified application in our simulation.", font(18), WHITE,
                      r.x + 40, r.y + 140, r.w - 80, int(self.mt * 60), 25)
            self.btn_cont_inv.rect.center = (r.centerx, r.bottom - 50)
            self.btn_cont_inv.draw(s)

    def draw_process_identified(self, s):
        self.draw_bars(s)
        self.draw_side(s)
        self.draw_taskmgr(s)
        r = self.popup(s, RED)
        k = 1 + 0.15 * math.sin(self.clock_t * 8)               # pulsing warning triangle
        cx, cy, z = r.x + 105, r.y + 50, 24 * k
        pygame.draw.polygon(s, RED, [(cx, cy - z), (cx + z, cy + z * 0.8), (cx - z, cy + z * 0.8)])
        text(s, "!", font(26, True), WHITE, (cx, cy + 4), center=True)
        text(s, "THREAT DETECTED", font(34, True), RED, (r.centerx + 30, r.y + 50), center=True)
        text(s, "Suspicious process identified: Paisa Hiest Gift", font(20, True), WHITE, (r.centerx, r.y + 100), center=True)
        text(s, "Publisher: Unknown", font(18), AMBER, (r.centerx, r.y + 130), center=True)
        paragraph(s, "This simulated application is disguised as a legitimate gift download but is behaving "
                  "suspiciously.", font(18), WHITE, r.x + 40, r.y + 165, r.w - 80, int(self.mt * 60), 25)
        self.btn_stop.rect.center = (r.centerx, r.bottom - 45)
        self.btn_stop.draw(s)

    def draw_process_stopped(self, s):
        self.draw_bars(s)
        self.draw_side(s)
        self.draw_taskmgr(s)
        if self.t > 1.5:
            r = self.popup(s, GREEN)
            text(s, "SUSPICIOUS PROCESS STOPPED!", font(30, True), GREEN, (r.centerx, r.y + 50), center=True)
            n = int((self.t - 1.5) * 60)
            y = paragraph(s, "Athena: Good work, Simran! The suspicious process has been stopped. Now let's decide "
                          "how to protect your laptop.", font(19), WHITE, r.x + 40, r.y + 100, r.w - 80, n, 26)
            paragraph(s, "Remember: stopping a process alone does not guarantee that the Trojan is removed.",
                      font(16), AMBER, r.x + 40, y + 12, r.w - 80, max(0, n - 110), 22)
            self.btn_continue.rect.center = (r.centerx, r.bottom - 45)
            self.btn_continue.draw(s)

    def popup(self, s, color):
        """Dim the screen and draw an animated popup frame; returns its rect."""
        v = pygame.Surface((W, H), pygame.SRCALPHA)
        v.fill((60, 44, 70, 90))
        s.blit(v, (0, 0))
        r = pygame.Rect(450, 235, 720, 300)
        panel(s, r, color, alpha=245, glow=0.7 + 0.5 * math.sin(self.clock_t * 5))
        return r

    def draw_taskmgr(self, s):
        sim = self.sim
        frame_col = GREEN if sim.stopped else BLUE
        pygame.draw.rect(s, (232, 233, 237), (350, 642, 920, 14), border_radius=7)
        panel(s, (375, 70, 870, 570), frame_col, alpha=235, glow=0.6 + (0.6 * math.sin(self.clock_t * 3) if sim.stopped else 0))
        win = pygame.Rect(395, 88, 830, 535)
        pygame.draw.rect(s, (230, 231, 233), win, border_radius=6)
        pygame.draw.rect(s, (232, 235, 240), (win.x, win.y, win.w, 30), border_top_left_radius=6, border_top_right_radius=6)
        text(s, "ATHENA TASK MANAGER  (fictional simulation)", font(15, True), WHITE, (win.x + 12, win.y + 7))
        # CPU graph
        box = pygame.Rect(410, 128, 400, 78)
        pygame.draw.rect(s, (230, 230, 232), box, border_radius=4)
        pygame.draw.rect(s, (232, 235, 239), box, 1, border_radius=4)
        cpu = sim.cpu_shown
        ccol = GREEN if cpu < 45 else AMBER if cpu < 70 else RED
        text(s, "CPU USAGE", font(13), GREY, (422, 136))
        text(s, f"{int(cpu)}%", font(30, True), ccol, (422, 158))
        gx, gy, gw, gh = 530, 136, 270, 62
        pts = [(gx + gw * i / (len(sim.history) - 1), gy + gh - gh * v / 100) for i, v in enumerate(sim.history)]
        area = pygame.Surface((W, H), pygame.SRCALPHA)
        pygame.draw.polygon(area, (*ccol, 45), pts + [(gx + gw, gy + gh), (gx, gy + gh)])
        s.blit(area, (0, 0))
        pygame.draw.lines(s, ccol, False, pts, 2)
        # memory bar
        box = pygame.Rect(822, 128, 388, 78)
        pygame.draw.rect(s, (230, 230, 232), box, border_radius=4)
        pygame.draw.rect(s, (232, 235, 239), box, 1, border_radius=4)
        used = sim.mem_shown / 100 * TOTAL_MEM_MB / 1024
        mcol = GREEN if sim.mem_shown < 50 else AMBER if sim.mem_shown < 70 else RED
        text(s, "MEMORY", font(13), GREY, (836, 136))
        text(s, f"{used:.1f} / {TOTAL_MEM_MB / 1024:.1f} GB", font(22, True), mcol, (836, 154))
        bar = pygame.Rect(836, 186, 360, 12)
        pygame.draw.rect(s, (231, 232, 235), bar, border_radius=4)
        pygame.draw.rect(s, mcol, (bar.x, bar.y, int(bar.w * sim.mem_shown / 100), bar.h), border_radius=4)
        # process cards
        for i, p in enumerate(sim.procs):
            self.draw_card(s, p, i)
        # table
        pygame.draw.rect(s, (231, 233, 237), (410, 408, 800, 22))
        for x, h in ((420, "APPLICATION"), (640, "PUBLISHER"), (860, "STATUS"), (990, "CPU"), (1080, "MEMORY")):
            text(s, h, font(13, True), CYAN, (x, 412))
        for i, p in enumerate(sim.procs):
            r = self.row(i)
            if p is self.sel:
                pygame.draw.rect(s, (255, 222, 226) if p.suspicious else (255, 232, 170), r)
            elif p.h > 0.05:
                pygame.draw.rect(s, (231, 233, 237), r)
            running = p.running
            text(s, p.name, font(14, True), WHITE if running else GREY, (420, r.y + 4))
            text(s, p.publisher, font(14), WHITE if running else GREY, (640, r.y + 4))
            text(s, "RUNNING" if running else "STOPPED", font(14, True), CYAN if running else GREEN, (860, r.y + 4))
            text(s, f"{int(p.cpu)}%" if running else "-", font(14), WHITE, (990, r.y + 4))
            text(s, f"{int(p.mem)} MB" if running else "-", font(14), WHITE, (1080, r.y + 4))
        # security status strip
        box = pygame.Rect(410, 542, 800, 70)
        panel(s, box, GREEN if sim.stopped else AMBER, alpha=150, glow=0.3)
        text(s, "SECURITY STATUS", font(13), GREY, (424, 550))
        if sim.stopped:
            msg, col = "SUSPICIOUS PROCESS STOPPED", GREEN
        elif self.sel is not None and not self.sel.suspicious:
            msg, col = "NO THREAT CONFIRMED - KEEP INVESTIGATING", AMBER
        elif self.sel is not None:
            msg, col = "THREAT DETECTED", RED
        else:
            msg, col = "UNUSUAL ACTIVITY DETECTED - INVESTIGATE", AMBER
        text(s, msg, font(20, True), col, (424, 574))
        text(s, "LAPTOP: " + ("STABLE" if sim.stopped else "SLOW"), font(16, True),
             GREEN if sim.stopped else AMBER, (1000, 574))
        if sim.stopped and self.stab_t < 2.5:                  # green stabilisation ring
            k = self.stab_t / 2.5
            g = pygame.Surface((W, H), pygame.SRCALPHA)
            pygame.draw.circle(g, (*GREEN, int(110 * (1 - k))), win.center, int(lerp(40, 520, k)), 5)
            s.blit(g, (0, 0))

    def draw_card(self, s, p, i):
        r = self.slot(i)
        lift = int(4 * p.h)
        t = self.t if (self.state == "PROCESS_STOPPED" and p.suspicious) else 99
        if t < 1.2:
            r = r.move(int(4 * math.sin(t * 60) * (1 - t / 1.2)), 0)    # shake while stopping
        r = r.move(0, -lift)
        pulse = 0.5 + 0.5 * math.sin(self.clock_t * 8)
        if not p.running:
            col, glow = GREEN, 0.4
        elif p is self.sel:
            col, glow = (RED if p.suspicious else AMBER), 0.6 + pulse
        else:
            col, glow = CYAN, 0.3 + p.h
        panel(s, r, col, alpha=235, glow=glow)
        if p is self.sel and p.suspicious and p.running:
            pygame.draw.rect(s, mix((255, 236, 238), (255, 206, 212), pulse), r.inflate(-6, -6), border_radius=6)
        elif not p.running:
            pygame.draw.rect(s, (220, 244, 232), r.inflate(-6, -6), border_radius=6)
        draw_proc_icon(s, p.kind, r.centerx, r.y + 52, 64, 255 if p.running else 90)
        text(s, p.name, font(17, True), WHITE if p.running else GREY, (r.centerx, r.y + 100), center=True)
        text(s, p.publisher, font(13), GREEN if p.publisher.startswith("Verified") else GREY,
             (r.centerx, r.y + 122), center=True)
        dot = CYAN if p.running else GREEN
        pygame.draw.circle(s, dot, (r.x + 52, r.y + 146), 5)
        text(s, "RUNNING" if p.running else "STOPPED", font(14, True), dot, (r.x + 64, r.y + 138))
        text(s, f"CPU {int(p.cpu)}%   MEM {int(p.mem)}MB" if p.running else "CPU 0%   MEM 0MB",
             font(12), GREY, (r.centerx, r.y + 164), center=True)
        if t < 1.2:                                                    # "terminating" progress bar
            bar = pygame.Rect(r.x + 12, r.y + 80, r.w - 24, 12)
            pygame.draw.rect(s, (230, 230, 232), bar, border_radius=4)
            pygame.draw.rect(s, RED, (bar.x, bar.y, int(bar.w * t / 1.2), bar.h), border_radius=4)
            text(s, "TERMINATING...", font(12, True), WHITE, (r.centerx, r.y + 66), center=True)

    # ---- decision + feedback
    def draw_decision(self, s):
        self.draw_bars(s)
        panel(s, (160, 75, 960, 590), CYAN, glow=0.4 + 0.2 * math.sin(self.clock_t * 3))
        text(s, "ATHENA SECURITY ALERT", font(36, True), RED, (640, 118), center=True)
        text(s, "The suspicious process has been stopped. What should Simran do next to protect her laptop?",
             font(18), WHITE, (640, 170), center=True)
        text(s, "Choose carefully.", font(14), GREY, (640, 198), center=True)
        for c in self.cards:
            c.draw(s)
        self.avatar(s, 215, 590, 24)
        paragraph(s, "Athena: " + self.ath_text, font(17), WHITE, 265, 568, 810, int(self.ath_t * 55), 24)

    def draw_feedback(self, s):
        self.draw_bars(s)
        ok = self.choice == "B"
        col = GREEN if ok else RED
        panel(s, (190, 75, 900, 590), col, glow=0.6 + 0.4 * math.sin(self.clock_t * 3))
        if ok:
            text(s, "CORRECT ACTION!", font(42, True), GREEN, (640, 125), center=True)
            text(s, "LAPTOP PROTECTION INITIATED", font(24, True), CYAN, (640, 175), center=True)
            paragraph(s, "Athena: " + self.ath_text, font(18), WHITE, 235, 215, 810, int(self.ath_t * 55), 26)
            text(s, "SECURITY CHECKLIST", font(18, True), CYAN, (235, 380))
            for i, item in enumerate(CHECKLIST):
                y = 415 + i * 30
                k = ease((self.t - 1.5 - i * 0.4) / 0.4)          # ticks appear one by one
                pygame.draw.circle(s, GREEN, (252, y + 10), 10, 2)
                if k > 0:
                    pygame.draw.lines(s, GREEN, False, [(246, y + 10), (251, y + 15), (259, y + 5)], 3)
                text(s, item, font(17), WHITE, (275, y), alpha=int(80 + 175 * k))
            self.btn_complete.draw(s)
        else:
            text(s, "SECURITY RISK", font(40, True), RED, (640, 135), center=True)
            paragraph(s, WRONG.get(self.choice, ""), font(22), WHITE, 240, 220, 800, lh=32)
            text(s, "Your mini-game progress is kept - reconsider the question.", font(16), GREY, (640, 470), center=True)
            self.btn_retry.draw(s)

    def draw_complete(self, s):
        self.draw_bars(s)
        text(s, "MISSION 03 COMPLETED", font(42, True), GREEN, (640, 95), center=True)
        text(s, "TROJAN HORSE \u2014 THE HIDDEN THREAT", font(22, True), CYAN, (640, 136), center=True)
        text(s, "SIMRAN'S LAPTOP PROTECTED", font(20, True), WHITE, (640, 166), center=True)
        panel(s, (60, 195, 540, 415), GREEN)
        text(s, "MISSION REPORT", font(20, True), CYAN, (82, 212))
        rows = [("Process identified", "Paisa Hiest Gift", WHITE), ("Process stopped", "YES", GREEN),
                ("Final action", "Wi-Fi off + scan", GREEN), ("Laptop status", "STABLE", GREEN),
                ("Mission result", "SUCCESS", GREEN)]
        for i, (k, v, c) in enumerate(rows):
            text(s, k + ":", font(17), GREY, (82, 252 + i * 30))
            text(s, v, font(17, True), c, (320, 252 + i * 30))
        paragraph(s, "Simran successfully identified and stopped the suspicious Paisa Hiest Gift process. She then "
                  "took appropriate steps to help protect her laptop from further potential harm.",
                  font(16), WHITE, 82, 430, 496, lh=22)
        panel(s, (630, 195, 590, 415), CYAN)
        text(s, "WHAT YOU LEARNED", font(20, True), CYAN, (652, 212))
        y = 255
        for i, p in enumerate(LEARNING, 1):
            y = paragraph(s, f"{i}. {p}", font(17), WHITE, 652, y, 545, lh=23) + 16
        self.btn_return.draw(s)

    def draw_menu(self, s):
        self.draw_bars(s)
        self.avatar(s, 640, 190, 44)
        text(s, "MISSION 03 COMPLETE", font(38, True), GREEN, (640, 290), center=True)
        text(s, "Athena is standing by for the next mission briefing...", font(18), GREY, (640, 340), center=True)
        text(s, "(Integration point: load Mission 04 here)", font(14), (130, 140, 165), (640, 365), center=True)
        self.btn_replay.draw(s)
        self.btn_quit.draw(s)

    # ---- main loop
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
