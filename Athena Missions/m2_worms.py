"""
PROJECT ATHENA - Mission 02: STOP THE SPREAD (contain the worm)      (mission02.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python mission02.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
"""
from athena_theme import *

# =============================================================== SETTINGS
DIFFICULTY = "EASY"                 # "EASY", "NORMAL" or "HARD"
DIFFICULTIES = {
    # spread  = seconds between worm spread attempts
    # travel  = seconds a network packet takes to reach the next PC
    # escalate= seconds of player inactivity before the worm may spread past its normal limit
    # budget  = infections in a normal mission (1 start + 2 spreads)
    # fail    = total infections that mean "NETWORK COMPROMISED"
    "EASY":   dict(spread=8.0, travel=2.0, escalate=14.0, budget=3, fail=5),
    "NORMAL": dict(spread=6.0, travel=1.6, escalate=10.0, budget=3, fail=5),
    "HARD":   dict(spread=4.0, travel=1.2, escalate=7.0,  budget=3, fail=4),
}
CFG = DIFFICULTIES[DIFFICULTY]
COLS, ROWS = 4, 2                   # lab layout -> 8 computers (use ROWS 1-2 for best fit)
NUM_PCS = COLS * ROWS
REEMERGE_DELAY = 4.0                # if the player isolates the only infected PC early, a dormant copy wakes up
LAB = pygame.Rect(360, 70, 900, 590)

INTRO_PARAS = [
    ("PROJECT ATHENA \u2014 SECURITY ALERT", RED, 24, True),
    ("Athena: Raj, we have an emergency in the college computer lab.", WHITE, 20, False),
    ("A computer worm has infected one of the systems and is attempting to spread across the "
     "connected network.", WHITE, 20, False),
    ("If the infection continues, more computers may become compromised.", WHITE, 20, False),
    ("Your mission is to identify and isolate the infected systems before the worm spreads further.",
     WHITE, 20, False),
]
INTRO_CHARS = sum(len(p[0]) for p in INTRO_PARAS)
OPTIONS = [
    ("A", "Restart the entire lab immediately."),
    ("B", "Disconnect affected computers from the network and inform IT."),
    ("C", "Ignore the infection and continue working."),
    ("D", "Copy files from infected computers to other systems."),
]
WRONG = {
    "A": ("NOT THE RIGHT FIRST RESPONSE",
          "Restarting the entire lab immediately may not stop the worm and could disrupt evidence "
          "collection or leave infected systems untreated. Follow the organization's incident "
          "response procedures and inform IT."),
    "C": ("SECURITY RISK",
          "Ignoring a worm infection can allow it to spread further and affect more systems. "
          "Report the incident and follow the appropriate containment process."),
    "D": ("SECURITY RISK",
          "Copying files from infected computers can potentially spread malicious content to other "
          "systems. Avoid transferring files until the IT team has assessed the situation."),
}
LEARNING = [
    "Computer worms can spread between connected systems.",
    "Infected computers should be isolated to help contain an incident.",
    "Secure systems should continue to be monitored.",
    "Suspected infections should be reported to the IT team.",
    "Incident response should follow established security procedures.",
]


# ============================================================ simulation
class Computer:
    """One fictional PC. state: SECURE, INFECTED or ISOLATED."""

    def __init__(self, idx, cx, cy):
        self.idx, self.name = idx, f"PC-{idx + 1}"
        self.cx, self.cy = cx, cy
        self.click_rect = pygame.Rect(cx - 70, cy - 55, 140, 130)
        self.reset()

    def reset(self):
        self.state, self.anim, self.incoming, self.cut = "SECURE", 9.0, 0, 0.0

    @property
    def pos(self):
        return (self.cx, self.cy - 8)       # centre of the monitor


class LabSim:
    """The worm rules. Contains no drawing or input code, so it is easy to test and reuse.
    update() pushes things that happened into self.events, which the Game reads."""

    def __init__(self):
        self.pcs = []
        for i in range(NUM_PCS):
            c, r = i % COLS, i // COLS
            x = LAB.x + LAB.w * (c + 0.5) / COLS
            y = 190 + (560 - 190) * (r + 0.5) / ROWS
            self.pcs.append(Computer(i, int(x), int(y)))
        self.edges = []                      # network cables between neighbouring PCs
        for i in range(NUM_PCS):
            if i % COLS < COLS - 1:
                self.edges.append((i, i + 1))
            if i // COLS < ROWS - 1:
                self.edges.append((i, i + COLS))
        self.reset()

    def reset(self):
        for pc in self.pcs:
            pc.reset()
        self.signals, self.events, self.over = [], [], None
        self.total = self.isolated = 0
        self.spread_t = self.idle = self.reemerge_t = 0.0
        self.infect(random.choice(self.pcs))     # random start; always solvable (see update)

    # ---- counters
    def active(self):
        return [p for p in self.pcs if p.state == "INFECTED"]

    def secure_count(self):
        return sum(p.state == "SECURE" for p in self.pcs)

    @property
    def target(self):
        return max(CFG["budget"], self.total)

    def status(self, pc):
        if pc.state == "SECURE" and pc.incoming > 0:
            return "WARNING"             # suspicious traffic heading for this PC
        return pc.state

    # ---- actions
    def infect(self, pc):
        if pc.state != "SECURE":         # prevents duplicate infection events
            return False
        pc.state, pc.anim = "INFECTED", 0.0
        self.total += 1
        self.idle = self.spread_t = 0.0
        self.events.append(("infected", pc))
        return True

    def isolate(self, pc):
        if pc.state != "INFECTED" or self.over:
            return False
        pc.state, pc.anim = "ISOLATED", 0.0
        self.isolated += 1
        self.idle = 0.0
        for sg in self.signals[:]:       # packets to/from an isolated PC vanish
            if pc in (sg["src"], sg["dst"]):
                self.signals.remove(sg)
                sg["dst"].incoming -= 1
        self.events.append(("isolated", pc))
        self.check_end()
        return True

    def launch(self):
        """Send one packet from an infected PC to a connected secure PC."""
        options = []
        for a, b in self.edges:
            for s, d in ((self.pcs[a], self.pcs[b]), (self.pcs[b], self.pcs[a])):
                if s.state == "INFECTED" and d.state == "SECURE" and d.incoming == 0:
                    options.append((s, d))
        if options:
            s, d = random.choice(options)
            d.incoming += 1
            self.signals.append({"src": s, "dst": d, "t": 0.0})

    def check_end(self):
        if self.over:
            return
        if self.total >= min(CFG["fail"], NUM_PCS):
            self.over = "FAIL"
            self.events.append(("failed", None))
        elif self.total >= CFG["budget"] and not self.active():
            self.over = "WIN"
            self.events.append(("contained", None))

    def update(self, dt):
        if self.over:
            return
        self.idle += dt
        for pc in self.pcs:
            pc.anim += dt
            if pc.state == "ISOLATED":
                pc.cut = min(1.0, pc.cut + dt * 1.5)
        for sg in self.signals[:]:       # move packets; infect on arrival
            sg["t"] += dt
            if sg["t"] >= CFG["travel"]:
                self.signals.remove(sg)
                sg["dst"].incoming -= 1
                if sg["src"].state == "INFECTED":
                    self.infect(sg["dst"])
        if self.active():
            self.reemerge_t = 0.0
            # normal mission: worm stops at 'budget'. If the player stays idle too long it keeps going.
            if self.total < CFG["budget"] or self.idle > CFG["escalate"]:
                self.spread_t += dt
                if self.spread_t >= CFG["spread"]:
                    self.spread_t = 0.0
                    self.launch()
        elif self.total < CFG["budget"]:
            # player isolated everything too early: a dormant copy wakes up so 3 infections always happen
            self.reemerge_t += dt
            if self.reemerge_t >= REEMERGE_DELAY:
                self.reemerge_t = 0.0
                secure = [p for p in self.pcs if p.state == "SECURE"]
                if secure:
                    self.infect(random.choice(secure))
                    self.events.append(("dormant", None))
        self.check_end()


# =================================================================== UI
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
        f = font(21, True)
        lines = wrap(f, self.label, self.rect.w - 110)
        y = self.rect.centery - len(lines) * 14
        for ln in lines:
            text(s, ln, f, WHITE, (self.rect.x + 85, y))
            y += 28


def mmss(t):
    return f"{int(t) // 60:02d}:{int(t) % 60:02d}"


class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Mission 02: Stop the Spread")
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
        self.rain = [[x, random.uniform(-400, 0), random.uniform(60, 160)] for x in range(10, W, 32)]

        self.btn_sound = Button((1120, 9, 140, 34), "SOUND: ON", GREY, 15)
        self.btn_start = Button((490, 600, 300, 52), "START MISSION")
        self.btn_continue = Button((540, 440, 300, 50), "CONTINUE", GREEN)
        self.btn_retry = Button((490, 540, 300, 50), "TRY AGAIN", RED)
        self.btn_retry2 = Button((490, 540, 300, 50), "TRY AGAIN", RED)    # decision feedback
        self.btn_complete = Button((490, 540, 300, 50), "COMPLETE MISSION", GREEN)
        self.btn_return = Button((490, 628, 300, 44), "RETURN TO ATHENA")
        self.btn_replay = Button((490, 400, 300, 50), "REPLAY MISSION 02")
        self.btn_quit = Button((490, 470, 300, 50), "EXIT MISSION", GREY)
        self.cards = [Card((200 + (i % 2) * 450, 250 + (i // 2) * 170, 430, 150), k, t)
                      for i, (k, t) in enumerate(OPTIONS)]

        self.sim = LabSim()
        self.state, self.t = "INTRO", 0.0
        self.fade, self.next = 255.0, None
        self.new_round()
        self.ath_text, self.ath_t = "", 0.0

    # ---- round / dialogue
    def new_round(self):
        self.sim.reset()
        self.sim.events.clear()
        self.time = 0.0
        self.shown_iso = 0.0
        self.flash = 0.0
        self.toast, self.toast_t, self.toast_col = "", 0.0, WHITE
        self.choice = None
        self.say("Raj, monitor the connected computers carefully. Look for the infection indicators.")

    def say(self, msg):
        self.ath_text, self.ath_t = msg, 0.0

    def show_toast(self, msg, col=WHITE):
        self.toast, self.toast_col, self.toast_t = msg, col, 2.5

    # ---- state machine
    def go(self, state):
        if self.next is None:
            self.next = state

    def enter(self, state):
        self.state, self.t = state, 0.0
        if state == "CONTAINED":
            self.snd.play("win")
            self.say("Excellent! The simulated worm is contained. Let's decide on the appropriate incident response.")
        elif state == "FAILURE":
            self.snd.play("alert")
            self.say("The worm spread before we could contain it. Let's review the infection and try again.")
        elif state == "DECISION":
            self.choice = None
        elif state == "FEEDBACK":
            if self.choice == "B":
                self.snd.play("win")
                self.say("Well done, Raj! Isolating affected computers and informing the IT team can help prevent "
                         "further spread. The IT team can now investigate the incident, clean affected systems, "
                         "and restore them safely.")
            else:
                self.snd.play("alert")

    # ---- coordinates / window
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

    # ---- input
    def intro_done(self):
        return (self.t - 3.0) * 45 >= INTRO_CHARS

    def on_down(self, pos):
        if self.btn_sound.hit(pos):
            return self.toggle_sound()
        st = self.state
        if st == "INTRO":
            if self.intro_done() and self.btn_start.hit(pos):
                self.snd.play("click")
                self.new_round()
                self.go("MINI_GAME")
            else:
                self.t = max(self.t, 3.0 + INTRO_CHARS / 45 + 0.1)     # click = skip typing
        elif st == "MINI_GAME":
            for pc in self.sim.pcs:
                if pc.click_rect.collidepoint(pos):
                    self.click_pc(pc)
                    break
        elif st == "CONTAINED" and self.btn_continue.hit(pos):
            self.snd.play("click")
            self.go("DECISION")
        elif st == "FAILURE" and self.btn_retry.hit(pos):
            self.snd.play("click")
            self.new_round()
            self.go("MINI_GAME")
        elif st == "DECISION":
            for c in self.cards:
                if c.hit(pos):
                    self.choice = c.key
                    self.go("FEEDBACK")
        elif st == "FEEDBACK":
            if self.choice == "B" and self.btn_complete.hit(pos):
                self.snd.play("click")
                self.go("COMPLETE")
            elif self.choice != "B" and self.btn_retry2.hit(pos):
                self.snd.play("click")
                self.go("DECISION")             # keeps isolation progress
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

    def click_pc(self, pc):
        if self.sim.over:
            return
        if pc.state == "INFECTED":
            self.sim.isolate(pc)               # events (messages/sounds) handled in handle_events
        elif pc.state == "ISOLATED":
            self.snd.play("click")
            self.show_toast("This computer has already been isolated.", GREEN)
        else:                                  # secure (or only a warning) -> never isolated by mistake
            self.snd.play("click")
            self.show_toast("This system appears secure. Continue monitoring the network.", CYAN)
            self.say("This system is currently marked secure. Focus on systems showing infection warnings.")

    def handle_events(self):
        for kind, pc in self.sim.events:
            if kind == "infected":
                if self.sim.total > 1:
                    self.flash = 1.0
                    self.snd.play("alert")
                    self.show_toast(f"{pc.name} INFECTED!", RED)
                    self.say("Alert! Another computer has become infected. Isolate it before the worm spreads further.")
            elif kind == "dormant":
                self.show_toast("A dormant worm copy has activated!", AMBER)
            elif kind == "isolated":
                self.snd.play("ok")
                self.show_toast(f"{pc.name} DISCONNECTED FROM NETWORK", GREEN)
                if self.sim.isolated == 1:
                    self.say("Good work! One infected system has been disconnected. Keep monitoring the remaining computers.")
                else:
                    self.say("Good job, Raj! This infected computer has been isolated from the network.")
            elif kind == "contained":
                self.go("CONTAINED")
            elif kind == "failed":
                self.go("FAILURE")
        self.sim.events.clear()

    # ---- update
    def update(self, dt):
        self.t += dt
        self.clock_t += dt
        self.ath_t += dt
        self.toast_t = max(0, self.toast_t - dt)
        self.flash = max(0, self.flash - dt * 1.5)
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
        if self.state == "MINI_GAME" and not self.sim.over:
            self.time += dt                    # timer stops when the round ends
            self.sim.update(dt)
        self.handle_events()
        self.shown_iso += (self.sim.isolated - self.shown_iso) * min(1, dt * 6)
        groups = {"INTRO": [self.btn_start], "CONTAINED": [self.btn_continue], "FAILURE": [self.btn_retry],
                  "DECISION": self.cards, "FEEDBACK": [self.btn_complete, self.btn_retry2],
                  "COMPLETE": [self.btn_return], "MENU": [self.btn_replay, self.btn_quit]}
        for b in groups.get(self.state, []) + [self.btn_sound]:
            b.update(self.mouse, dt)

    # ---- drawing helpers
    def net_status(self):
        st = self.state
        if st in ("CONTAINED", "DECISION", "FEEDBACK"):
            return "WORM CONTAINED", GREEN
        if st in ("COMPLETE", "MENU"):
            return "SECURE", GREEN
        if st == "FAILURE":
            return "COMPROMISED", RED
        return ("WORM ACTIVE", RED) if self.sim.active() else ("MONITORING", AMBER)

    def draw_bars(self, s):
        net, col = self.net_status()
        pygame.draw.rect(s, (255, 255, 255), (0, 0, W, 52))
        pygame.draw.line(s, CYAN, (0, 52), (W, 52), 2)
        text(s, "PROJECT ATHENA", font(22, True), CYAN, (20, 13))
        text(s, "|  MISSION 02  |  STOP THE SPREAD", font(22, True), WHITE, (230, 13))
        text(s, "TIME " + mmss(self.time), font(22, True), WHITE, (700, 13))
        pygame.draw.circle(s, col, (880, 26), 6 + int(1.5 * math.sin(self.clock_t * 5)))
        text(s, net, font(16, True), col, (896, 17))
        self.btn_sound.draw(s)
        pygame.draw.rect(s, (255, 255, 255), (0, 680, W, 40))
        pygame.draw.line(s, BLUE, (0, 680), (W, 680), 2)
        sim = self.sim
        mission = ("MISSION: COMPLETE" if self.state in ("COMPLETE", "MENU")
                   else f"MISSION: ISOLATE {sim.isolated}/{sim.target}")
        tip = {"MINI_GAME": "Click RED infected computers to isolate them",
               "CONTAINED": "Click CONTINUE", "DECISION": "Choose the best incident response",
               "FEEDBACK": "Read Athena's feedback", "FAILURE": "Press TRY AGAIN"}.get(self.state, "")
        text(s, "NETWORK: " + net, font(15, True), col, (20, 691))
        text(s, mission, font(15, True), WHITE, (400, 691))
        text(s, "TIP: " + tip if tip else "", font(15), GREY, (700, 691))

    def avatar(self, s, cx, cy, r=28):
        pulse = 3 * math.sin(self.clock_t * 3)
        pygame.draw.circle(s, (229, 235, 238), (cx, cy), int(r + 6 + pulse), 2)
        pygame.draw.circle(s, (230, 233, 236), (cx, cy), r)
        pygame.draw.circle(s, CYAN, (cx, cy), r, 2)
        for dx in (-9, 9):
            pygame.draw.circle(s, CYAN, (cx + dx, cy - 4), 4)
        pygame.draw.arc(s, CYAN, (cx - 12, cy - 2, 24, 16), math.pi * 1.15, math.pi * 1.85, 2)

    def draw(self):
        s = self.canvas
        s.blit(self.bg, (0, 0))
        for x, y, _ in self.particles:
            pygame.draw.rect(s, (158, 192, 207), (x, y, 2, 2))
        s.blit(self.scanline, (0, (self.clock_t * 90) % H))
        getattr(self, "draw_" + self.state.lower())(s)
        if self.flash > 0:                     # subtle red alert flash
            f = pygame.Surface((W, H), pygame.SRCALPHA)
            f.fill((255, 0, 30, int(55 * self.flash)))
            s.blit(f, (0, 0))
        if self.fade > 0:
            f = fade_surface(self.fade)
            s.blit(f, (0, 0))

    # ---- screens
    def draw_intro(self, s):
        t = self.t
        for col in self.rain:
            col[1] += col[2] * 0.016
            if col[1] > H + 200:
                col[1] = random.uniform(-300, 0)
            for i in range(8):
                text(s, random.choice("0123456789ABCDEF") if i == 0 else "01"[(i + int(col[1])) % 2],
                     font(14), CYAN, (col[0], col[1] - i * 16), alpha=max(0, 90 - i * 12))
        la = int(255 * ease((t - 1.0) / 1.5))
        text(s, "PROJECT ATHENA", font(60, True), (158, 199, 215), (643, 112), center=True, alpha=la)
        text(s, "PROJECT ATHENA", font(60, True), WHITE, (640, 110), center=True, alpha=la)
        text(s, "MISSION 02  \u2022  STOP THE SPREAD", font(18), CYAN, (640, 160), center=True, alpha=la)
        if t > 2.8:
            panel(s, (170, 200, 940, 380), RED, glow=0.4)
            n, y = int((t - 3.0) * 45), 222
            for txt, col, size, bold in INTRO_PARAS:
                if n <= 0:
                    break
                y = paragraph(s, txt, font(size, bold), col, 195, y, 890, n) + 14
                n -= len(txt)
        if self.intro_done():
            self.btn_start.draw(s)

    def draw_side(self, s):
        sim = self.sim
        panel(s, (20, 70, 340, 280), CYAN)
        self.avatar(s, 70, 125)
        text(s, "ATHENA", font(24, True), CYAN, (115, 102))
        text(s, "Virtual Security Assistant", font(14), GREY, (115, 132))
        pygame.draw.line(s, (158, 192, 207), (34, 172), (346, 172))
        paragraph(s, self.ath_text, font(17), WHITE, 36, 184, 308, int(self.ath_t * 55), 22)
        panel(s, (20, 365, 340, 295), BLUE)
        text(s, "MISSION OBJECTIVE", font(17, True), CYAN, (36, 377))
        paragraph(s, "OBJECTIVE: Identify and isolate all infected computers before the worm spreads "
                  "across the lab.", font(15), WHITE, 36, 402, 308, lh=19)
        pygame.draw.line(s, (158, 192, 207), (34, 490), (346, 490))
        text(s, "INFECTION STATUS", font(17, True), CYAN, (36, 500))
        rows = [("Infected (active)", len(sim.active()), RED), ("Isolated", sim.isolated, GREEN),
                ("Secure", sim.secure_count(), CYAN), ("Total infections", sim.total, AMBER)]
        for i, (k, v, c) in enumerate(rows):
            text(s, k, font(16), GREY, (36, 526 + i * 24))
            text(s, str(v), font(16, True), c, (300, 526 + i * 24))
        done = sim.over == "WIN"
        text(s, "WORM: CONTAINED" if done else "WORM: ACTIVE" if sim.active() else "WORM: HIDDEN",
             font(15, True), GREEN if done else RED if sim.active() else AMBER, (36, 630))

    def draw_mini_game(self, s):
        self.draw_bars(s)
        self.draw_side(s)
        sim = self.sim
        panel(s, LAB, BLUE)
        text(s, "COLLEGE COMPUTER LAB  -  LAN-01", font(14), GREY, (380, 82))
        # progress counter + smooth bar
        text(s, f"INFECTED SYSTEMS ISOLATED: {sim.isolated}/{sim.target}", font(22, True), WHITE, (810, 112), center=True)
        bar = pygame.Rect(510, 130, 600, 14)
        pygame.draw.rect(s, (230, 230, 232), bar, border_radius=5)
        fw = int(bar.w * min(1, self.shown_iso / sim.target))
        if fw > 0:
            pygame.draw.rect(s, GREEN, (bar.x, bar.y, fw, bar.h), border_radius=5)
        pygame.draw.rect(s, BLUE, bar, 2, border_radius=5)
        # network cables (fade out when a PC is isolated)
        for a, b in sim.edges:
            pa, pb = sim.pcs[a], sim.pcs[b]
            k = max(pa.cut, pb.cut)
            col = mix((70, 160, 184), (222, 226, 232), k)
            pygame.draw.line(s, col, pa.pos, pb.pos, 3)
        for sg in sim.signals:                 # animated packets
            k = sg["t"] / CFG["travel"]
            for j in range(4):
                kk = max(0, k - j * 0.04)
                x = lerp(sg["src"].pos[0], sg["dst"].pos[0], kk)
                y = lerp(sg["src"].pos[1], sg["dst"].pos[1], kk)
                pygame.draw.circle(s, (255, int(150 - 30 * j), 40), (int(x), int(y)), 7 - j * 1.5)
        for pc in sim.pcs:
            self.draw_pc(s, pc)
        # counters
        for i, (k, v, c) in enumerate((("INFECTED", len(sim.active()), RED), ("ISOLATED", sim.isolated, GREEN),
                                       ("SECURE", sim.secure_count(), CYAN))):
            r = pygame.Rect(410 + i * 280, 598, 250, 44)
            panel(s, r, c, alpha=150, glow=0.3)
            text(s, f"{k}:  {v}", font(20, True), c, r.center, center=True)
        if self.toast_t > 0:
            text(s, self.toast, font(17, True), self.toast_col, (810, 570), center=True,
                 alpha=min(255, int(self.toast_t * 400)))

    def draw_pc(self, s, pc):
        sim = self.sim
        st = sim.status(pc)
        hover = (self.state == "MINI_GAME" and pc.click_rect.collidepoint(self.mouse))
        mon = pygame.Rect(0, 0, 120, 84)
        mon.center = pc.pos
        pulse = 0.5 + 0.5 * math.sin(self.clock_t * (8 if st == "INFECTED" else 3))
        col, fill = {"SECURE": (CYAN, (230, 232, 236)), "WARNING": (AMBER, (255, 238, 205)),
                     "ISOLATED": (GREEN, (212, 242, 226)),
                     "INFECTED": (RED, mix((255, 234, 237), (255, 198, 206), pulse))}[st]
        for i, a in ((12, 22), (7, 40), (3, 70)):          # monitor glow
            g = pygame.Surface((mon.w + 2 * i, mon.h + 2 * i), pygame.SRCALPHA)
            k = (0.5 + pulse) if st == "INFECTED" else (1.6 if hover else 0.8)
            pygame.draw.rect(g, (*col, min(255, int(a * k))), g.get_rect(), 3, border_radius=8 + i)
            s.blit(g, (mon.x - i, mon.y - i))
        pygame.draw.rect(s, (180, 186, 199), (pc.cx - 8, mon.bottom, 16, 8))
        pygame.draw.rect(s, (180, 186, 199), (pc.cx - 26, mon.bottom + 8, 52, 5), border_radius=2)
        pygame.draw.rect(s, fill, mon, border_radius=6)
        pygame.draw.rect(s, col, mon, 3, border_radius=6)
        if st == "SECURE":
            for j in range(3):
                pygame.draw.line(s, (173, 199, 222), (mon.x + 16, mon.y + 22 + j * 14), (mon.right - 16 - j * 14, mon.y + 22 + j * 14), 3)
        elif st == "WARNING":
            text(s, "!", font(44, True), AMBER, mon.center, center=True, alpha=int(150 + 105 * pulse))
        elif st == "INFECTED":                              # animated worm icon
            for j in range(6):
                x = mon.centerx - 30 + j * 12
                y = mon.centery + 3 + 9 * math.sin(self.clock_t * 7 + j * 0.9)
                pygame.draw.circle(s, (255, 90, 60) if j else (255, 220, 80), (int(x), int(y)), 7 if j else 8)
            text(s, "!", font(20, True), WHITE, (mon.x + 14, mon.y + 14), center=True)
        else:
            text(s, "OFFLINE", font(18, True), GREEN, mon.center, center=True)
        text(s, pc.name, font(17, True), WHITE, (pc.cx, pc.cy + 50), center=True)
        text(s, "INFECTED" if st == "INFECTED" else st, font(14, True), col, (pc.cx, pc.cy + 70), center=True)
        if pc.anim < 0.9 and pc.state != "SECURE":          # infection / disconnect animation
            k = pc.anim / 0.9
            ring = RED if pc.state == "INFECTED" else GREEN
            g = pygame.Surface((260, 260), pygame.SRCALPHA)
            pygame.draw.circle(g, (*ring, int(200 * (1 - k))), (130, 130), int(lerp(30, 120, k)), 4)
            s.blit(g, (pc.cx - 130, pc.cy - 138))
            if pc.state == "ISOLATED":
                text(s, "DISCONNECTED", font(14, True), GREEN, (pc.cx, pc.cy - 62 - 18 * k), center=True,
                     alpha=int(255 * (1 - k)))

    def overlay_panel(self, s, color, title, message, btn):
        v = pygame.Surface((W, H), pygame.SRCALPHA)
        v.fill((*color, int(30 + 20 * math.sin(self.clock_t * 4))))
        s.blit(v, (0, 0))
        r = pygame.Rect(300, 230, 680, 290)
        panel(s, r, color, alpha=240, glow=1.0)
        text(s, title, font(30, True), color, (r.centerx, r.y + 40), center=True)
        paragraph(s, message, font(19), WHITE, r.x + 30, r.y + 85, r.w - 60, int(self.t * 60), 27)
        btn.rect.center = (r.centerx, r.bottom - 45)
        btn.draw(s)

    def draw_contained(self, s):
        self.draw_mini_game(s)
        for k in range(3):                     # green success pulse
            rad = (self.t * 350 + k * 200) % 700
            g = pygame.Surface((W, H), pygame.SRCALPHA)
            pygame.draw.circle(g, (*GREEN, int(90 * (1 - rad / 700))), (810, 360), int(rad), 4)
            s.blit(g, (0, 0))
        self.overlay_panel(s, GREEN, "ALL INFECTED COMPUTERS ISOLATED!",
                           "Athena: Excellent work, Raj! The infected systems have been isolated, and the "
                           "simulated worm can no longer spread.", self.btn_continue)

    def draw_failure(self, s):
        self.draw_mini_game(s)
        self.overlay_panel(s, RED, "NETWORK COMPROMISED",
                           "Athena: The worm spread before we could contain it. Let's review the infection "
                           "and try again.", self.btn_retry)

    def draw_decision(self, s):
        self.draw_bars(s)
        panel(s, (160, 90, 960, 560), CYAN, glow=0.4 + 0.2 * math.sin(self.clock_t * 3))
        text(s, "ATHENA SECURITY ALERT", font(36, True), RED, (640, 135), center=True)
        text(s, "The worm has been contained in the college lab. What should you do next?",
             font(19), WHITE, (640, 195), center=True)
        text(s, "Choose carefully.", font(14), GREY, (640, 225), center=True)
        for c in self.cards:
            c.draw(s)

    def draw_feedback(self, s):
        self.draw_bars(s)
        ok = self.choice == "B"
        col = GREEN if ok else RED
        panel(s, (190, 90, 900, 560), col, glow=0.6 + 0.4 * math.sin(self.clock_t * 3))
        if ok:
            text(s, "CORRECT ACTION!", font(42, True), GREEN, (640, 145), center=True)
            text(s, "WORM CONTAINED", font(24, True), CYAN, (640, 200), center=True)
            text(s, "ATHENA:", font(18, True), CYAN, (240, 270))
            paragraph(s, self.ath_text, font(21), WHITE, 240, 305, 800, int(self.ath_t * 55), 30)
            self.btn_complete.draw(s)
        else:
            title, msg = WRONG.get(self.choice, WRONG["C"])
            text(s, title, font(38, True), RED, (640, 150), center=True)
            paragraph(s, msg, font(22), WHITE, 240, 240, 800, lh=32)
            text(s, "Your isolation progress is kept - reconsider the question.", font(16), GREY, (640, 480), center=True)
            self.btn_retry2.draw(s)

    def draw_complete(self, s):
        self.draw_bars(s)
        text(s, "MISSION 02 COMPLETED", font(42, True), GREEN, (640, 100), center=True)
        text(s, "STOP THE SPREAD \u2014 WORM CONTAINED", font(22, True), CYAN, (640, 145), center=True)
        panel(s, (60, 180, 540, 430), GREEN)
        text(s, "MISSION REPORT", font(20, True), CYAN, (82, 198))
        rows = [("Computers in lab", str(NUM_PCS), WHITE), ("Infected isolated", str(self.sim.isolated), GREEN),
                ("Time taken", mmss(self.time), WHITE), ("Final network status", "SECURE", GREEN),
                ("Final action", "IT TEAM NOTIFIED", GREEN)]
        for i, (k, v, c) in enumerate(rows):
            text(s, k + ":", font(17), GREY, (82, 240 + i * 32))
            text(s, v, font(17, True), c, (320, 240 + i * 32))
        paragraph(s, "Raj successfully identified and isolated the infected computers, preventing the simulated "
                  "worm from spreading further through the college lab.", font(16), WHITE, 82, 420, 496, lh=22)
        panel(s, (630, 180, 590, 430), CYAN)
        text(s, "WHAT YOU LEARNED", font(20, True), CYAN, (652, 198))
        y = 240
        for i, p in enumerate(LEARNING, 1):
            y = paragraph(s, f"{i}. {p}", font(17), WHITE, 652, y, 545, lh=23) + 18
        self.btn_return.draw(s)

    def draw_menu(self, s):
        self.draw_bars(s)
        self.avatar(s, 640, 190, 44)
        text(s, "MISSION 02 COMPLETE", font(38, True), GREEN, (640, 290), center=True)
        text(s, "Athena is standing by for the next mission briefing...", font(18), GREY, (640, 340), center=True)
        text(s, "(Integration point: load Mission 03 here)", font(14), (130, 140, 165), (640, 365), center=True)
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
