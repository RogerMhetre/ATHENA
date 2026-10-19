"""
PROJECT ATHENA - Level 07: SHOULDER SURFING - SPOT THE SHOULDER SURFER      (athena_shoulder_surfing.py)
Everything here is a FICTIONAL simulation.  Bright redesign: cream background, white cards, Poppins font.

Run:   pip install pygame      then      python athena_shoulder_surfing.py
Needs: athena_theme.py in the same folder.   ESC = leave the mission.   M = sound on/off.
"""
from athena_theme import *

# ======================= end of shared helpers =======================


# ============================================================ CONTENT (edit me!)
# NOTE: the original café story scene and its dialogues are written elsewhere and are NOT part of this file.
# The mini-game starts right after them. Only short instructional text and security notifications appear here.
INTRO_TEXT = ("Someone may have observed Simran entering her college portal credentials. Investigate the caf\u00e9, "
              "identify the potential risk, and help secure her account.")
INSTRUCTION = "Click on people or objects to investigate the surroundings and find who may have seen Simran's screen."
NOT_SUSPECT = "Nothing here indicates that this person was observing Simran's screen. Continue investigating."
NOT_RELEVANT = "Nothing here relates to Simran's screen. Continue investigating."

# Every clickable thing in the caf\u00e9. rect = (x, y, w, h) in scene coordinates. 'surfer' marks the right person.
HOTSPOTS = [
    dict(key="surfer", name="STUDENT SEATED BEHIND SIMRAN", rect=(640, 255, 120, 170), kind="person",
         desc="This student is seated behind Simran and repeatedly glances toward her laptop screen.", fb=None),
    dict(key="phones", name="STUDENT WITH HEADPHONES", rect=(95, 425, 110, 120), kind="person",
         desc="This student is wearing headphones and appears focused on their phone.", fb=NOT_SUSPECT),
    dict(key="reader", name="CUSTOMER BY THE WINDOW", rect=(80, 140, 120, 110), kind="person",
         desc="This customer is drinking coffee and reading near the window.", fb=NOT_SUSPECT),
    dict(key="laptop_student", name="STUDENT WITH A LAPTOP", rect=(500, 435, 120, 120), kind="person",
         desc="This student is working on their own laptop.", fb=NOT_SUSPECT),
    dict(key="counter", name="CUSTOMER AT THE COUNTER", rect=(555, 160, 95, 140), kind="person",
         desc="This customer is looking at the caf\u00e9 menu.", fb=NOT_SUSPECT),
    dict(key="chatters", name="TWO CUSTOMERS CHATTING", rect=(60, 295, 160, 110), kind="person",
         desc="Two customers are chatting over coffee at their table.", fb=NOT_SUSPECT),
    dict(key="barista", name="BARISTA", rect=(640, 55, 100, 75), kind="person",
         desc="The barista is working behind the counter.", fb=NOT_SUSPECT),
    dict(key="simran", name="SIMRAN", rect=(455, 235, 105, 160), kind="person",
         desc="Simran is typing on her laptop. She is logged into her college portal in a public caf\u00e9.",
         fb="This is Simran. Look at who else is positioned where they could see her screen."),
    dict(key="laptop", name="SIMRAN'S LAPTOP", rect=(300, 285, 150, 125), kind="object",
         desc="The laptop shows the college portal login screen. Anyone seated nearby may be able to see it.",
         fb="Think about who is seated where they could see this screen."),
    dict(key="menu", name="MENU BOARD", rect=(495, 8, 230, 52), kind="object",
         desc="The menu board lists today's drinks and snacks.", fb=NOT_RELEVANT),
    dict(key="window", name="WINDOW", rect=(25, 10, 200, 120), kind="object",
         desc="The window looks out onto the street at dusk.", fb=NOT_RELEVANT),
]
IDENT_TITLE = "POTENTIAL SHOULDER SURFER IDENTIFIED"
IDENT_TEXT = "Repeatedly looking toward Simran's laptop creates a possible risk that her credentials were observed."
IDENT_EXPLAIN = ("Shoulder surfing is a technique in which someone observes another person's screen or keystrokes to "
                 "obtain private information.")
HINTS_INVEST = [
    "Pay attention to where each person is seated.",
    "Notice whether anyone is positioned to see Simran's screen.",
    "Look for repeated glances toward the laptop.",
    "Someone observing the screen does not automatically prove they stole information.",
]
HINTS_DECIDE = [
    "Think about what to do if a password may have been exposed.",
    "A successful login does not rule out a suspicious login elsewhere.",
    "Focus on protecting the account, not confronting the observer.",
]
ALERT_ROWS = [
    ("Account:", "Simran's College Portal", WHITE),
    ("Login Status:", "Suspicious attempt reported", RED),
    ("Credential Exposure:", "Possible", AMBER),
    ("Account Status:", "Review Recommended", AMBER),
]
QUESTION = ("Simran has received a login-attempt alert after someone may have watched her type her password. "
            "What should she do now?")
OPTIONS = [
    ("A", "Ignore the alert because the login on her laptop was successful.", CYAN),
    ("B", "Change her password using the official college portal, sign out of other sessions if available, and "
          "report the suspicious login.", VIOLET),
    ("C", "Ask the person in the caf\u00e9 to confirm whether they saw her password.", AMBER),
    ("D", "Keep using the same password but hide her screen next time.", SKY),
]
CORRECT = "B"
WRONG = {
    "A": "A successful login on Simran's own laptop does not mean her credentials are safe. The suspicious login "
         "alert should be investigated, and the password may need to be changed.",
    "C": "Confronting the person does not secure Simran's account or verify what happened. Take protective "
         "account-security steps and report the incident through the appropriate channel.",
    "D": "Hiding the screen next time may help prevent future exposure, but it does not protect credentials that may "
         "already have been observed. Simran should act now to secure her account.",
}
OK_TEXT = ("Changing the password through the official college portal helps protect Simran's account if her "
           "credentials were observed. Signing out of other active sessions, if supported, and reporting the "
           "suspicious login are also important steps.")
OK_EXPLAIN = ("Once credentials may have been exposed, act promptly. Use the official portal or verified website to "
              "change the password. Do not use links from suspicious messages, and report unusual login activity "
              "through the college's approved support channel.")
LEARNING = [
    "Shoulder surfing involves observing someone's screen or keystrokes to obtain private information.",
    "Be aware of people positioned behind or beside you when entering sensitive information.",
    "Use a privacy screen or shield the keyboard and screen when entering credentials in public.",
    "Avoid entering sensitive information where others can easily observe it.",
    "If credentials may have been exposed, change the password through the official portal and report suspicious "
    "login activity.",
    "Sign out of other active sessions when the service provides that option.",
]
XP_REWARD = 250   # display only


# ============================================================ drawing helpers
def draw_check(s, cx, cy, r=11, col=GREEN):
    pygame.draw.circle(s, (212, 242, 226), (cx, cy), r)
    pygame.draw.circle(s, col, (cx, cy), r, 2)
    pygame.draw.lines(s, col, False, [(cx - r * .45, cy), (cx - r * .1, cy + r * .4), (cx + r * .5, cy - r * .4)], 3)


def draw_shield(s, cx, cy, z, col=GREEN, check=True):
    pts = [(cx - .8 * z, cy - .6 * z), (cx, cy - z), (cx + .8 * z, cy - .6 * z), (cx + .75 * z, cy + .2 * z),
           (cx, cy + z), (cx - .75 * z, cy + .2 * z)]
    pygame.draw.polygon(s, (212, 242, 226), pts)
    pygame.draw.polygon(s, col, pts, max(3, int(z / 12)))
    if check:
        pygame.draw.lines(s, col, False, [(cx - .35 * z, cy), (cx - .08 * z, cy + .3 * z), (cx + .4 * z, cy - .3 * z)],
                          max(4, int(z / 9)))


def draw_warning(s, cx, cy, size, col=AMBER, pulse=0.0):
    z = size * (1 + 0.1 * pulse)
    pygame.draw.polygon(s, col, [(cx, cy - z), (cx + z * 1.1, cy + z * 0.8), (cx - z * 1.1, cy + z * 0.8)])
    pygame.draw.line(s, NAVY, (cx, cy - z * 0.3), (cx, cy + z * 0.25), max(2, int(size / 6)))
    pygame.draw.circle(s, NAVY, (cx, int(cy + z * 0.5)), max(2, int(size / 9)))


def draw_trophy(s, cx, cy, z, col=AMBER):
    pygame.draw.polygon(s, col, [(cx - z * .6, cy - z * .8), (cx + z * .6, cy - z * .8), (cx + z * .4, cy), (cx - z * .4, cy)])
    pygame.draw.arc(s, col, (cx - z * 1.0, cy - z * .75, z * .7, z * .8), math.pi / 2, math.pi * 1.5, 4)
    pygame.draw.arc(s, col, (cx + z * .3, cy - z * .75, z * .7, z * .8), -math.pi / 2, math.pi / 2, 4)
    pygame.draw.rect(s, col, (cx - z * .1, cy, z * .2, z * .5))
    pygame.draw.rect(s, col, (cx - z * .45, cy + z * .5, z * .9, z * .2), border_radius=3)


def draw_eye(s, cx, cy, z, col=CYAN, look=0.0):
    """Eye icon used on the title screen."""
    pygame.draw.ellipse(s, col, (cx - z, cy - z * .5, z * 2, z), 3)
    pygame.draw.circle(s, col, (int(cx + look * z * .3), cy), int(z * .28))
    pygame.draw.circle(s, NAVY, (int(cx + look * z * .3) + 2, cy - 2), max(2, int(z * .08)))


class Option(Button):
    """Wide answer row with its own accent colour."""

    def __init__(self, rect, key, label, accent):
        super().__init__(rect, label, accent)
        self.key = key

    def draw(self, s):
        panel(s, self.rect, self.color, alpha=235, glow=0.3 + self.h)
        pygame.draw.rect(s, tuple(int(lerp(a, b, self.h * 0.3)) for a, b in zip(PANEL, self.color)),
                         self.rect.inflate(-6, -6), border_radius=6)
        c = (self.rect.x + 44, self.rect.centery)
        pygame.draw.circle(s, self.color, c, 24, 3)
        text(s, self.key, font(26, True), self.color, c, center=True)
        f = font(18, True)
        lines = wrap(f, self.label, self.rect.w - 120)
        y = self.rect.centery - len(lines) * 12
        for ln in lines:
            text(s, ln, f, WHITE, (self.rect.x + 88, y))
            y += 24


# ============================================================ the cafe: static background
# ============================================================ people (drawn with simple shapes each frame)
def head(s, x, y, facing, skin, hair, look=(0.0, 0.0), blink=False, extra=None, ponytail=False):
    """x,y = head centre. facing = 'front', 'left' or 'right'. look = pupil direction (-1..1, -1..1)."""
    d = -1 if facing == "left" else 1
    if facing == "front":
        pygame.draw.circle(s, hair, (x, y - 3), 18)
        pygame.draw.circle(s, skin, (x, y + 2), 15)
        eyes = [(x - 6, y + 1), (x + 6, y + 1)]
        pygame.draw.line(s, (120, 70, 60), (x - 4, y + 10), (x + 4, y + 10), 2)
    else:
        if ponytail:
            pygame.draw.ellipse(s, hair, (x - d * 30 - 9, y - 4, 18, 40))
        pygame.draw.circle(s, hair, (x - d * 4, y - 2), 18)
        pygame.draw.circle(s, skin, (x + d * 2, y + 1), 15)
        pygame.draw.polygon(s, skin, [(x + d * 15, y), (x + d * 21, y + 6), (x + d * 15, y + 8)])
        eyes = [(x + d * 8, y)]
        pygame.draw.line(s, (120, 70, 60), (x + d * 7, y + 10), (x + d * 12, y + 10), 2)
    for ex, ey in eyes:
        if blink:
            pygame.draw.line(s, (40, 30, 30), (ex - 3, ey), (ex + 3, ey), 2)
        else:
            pygame.draw.circle(s, (250, 250, 250), (ex, ey), 4)
            pygame.draw.circle(s, (232, 232, 233), (ex + int(round(look[0] * 2)), ey + int(round(look[1] * 2))), 2)
    if extra == "headphones":
        pygame.draw.arc(s, (30, 30, 36), (x - 20, y - 24, 40, 36), 0, math.pi, 5)
        for dx in (-20, 20):
            pygame.draw.rect(s, (30, 30, 36), (x + dx - 5, y - 6, 10, 16), border_radius=4)
    elif extra == "glasses":
        for ex, ey in eyes:
            pygame.draw.circle(s, (233, 233, 234), (ex, ey), 6, 1)
    elif extra == "cap":
        pygame.draw.rect(s, (90, 40, 40), (x - 18, y - 22, 36, 12), border_radius=5)


def torso(s, x, y, color, w=52, h=56, skin=(224, 172, 140)):
    pygame.draw.rect(s, skin, (x - 5, y - 8, 10, 12))
    pygame.draw.rect(s, color, (x - w // 2, y, w, h), border_radius=14)


def arm(s, a, b, color, skin=(224, 172, 140)):
    pygame.draw.line(s, color, a, b, 12)
    pygame.draw.circle(s, skin, (int(b[0]), int(b[1])), 6)


def cup(s, x, y, steam_t=None):
    pygame.draw.rect(s, (240, 240, 244), (x - 8, y - 12, 16, 14), border_radius=3)
    pygame.draw.arc(s, (240, 240, 244), (x + 4, y - 10, 10, 9), -math.pi / 2, math.pi / 2, 2)
    if steam_t is not None:
        for k in range(2):
            sx = x - 3 + k * 6
            pts = [(sx + 2 * math.sin(steam_t * 3 + k + j * 0.9), y - 16 - j * 5) for j in range(4)]
            pygame.draw.lines(s, (210, 200, 200), False, pts, 1)


# ============================================================ the game
class Game:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Level 7: Shoulder Surfing - Spot the Shoulder Surfer")
        info = pygame.display.Info()
        k = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * k), int(H * k)), pygame.RESIZABLE)
        self.canvas = pygame.Surface((W, H))
        self.scale, self.off, self.mouse = 1.0, (0, 0), (0, 0)
        self.snd = Sound()
        self.clock_t = 0.0
        self.cursor_hand = False

        self.bg = make_bg()
        self.scanline = pygame.Surface((W, 3), pygame.SRCALPHA)
        self.scanline.fill((*CYAN, 34))
        self.particles = [[random.uniform(0, W), random.uniform(0, H), random.uniform(8, 30)] for _ in range(60)]
        self.cafe = build_cafe_bright()

        self.btn_sound = Button((1120, 9, 140, 34), "SOUND: ON", GREY, 15)
        self.btn_start = Button((470, 600, 340, 54), "START INVESTIGATION")
        self.btn_hint = Button((895, 618, 370, 42), "ATHENA HINT", AMBER, 18)
        self.btn_secure = Button((915, 590, 330, 54), "SECURE ACCOUNT", GREEN, 20)
        self.btn_alert_continue = Button((490, 585, 300, 52), "CONTINUE", CYAN)
        self.btn_hint2 = Button((1020, 606, 120, 48), "HINT", AMBER, 18)
        self.btn_complete = Button((490, 598, 300, 50), "COMPLETE MISSION", GREEN)
        self.btn_retry = Button((490, 540, 300, 50), "TRY AGAIN", RED)
        self.btn_back = Button((490, 636, 300, 40), "BACK TO ATHENA", CYAN, 20)
        self.btn_replay = Button((490, 400, 300, 50), "REPLAY LEVEL 7")
        self.btn_quit = Button((490, 470, 300, 50), "EXIT MISSION", GREY)
        self.options = [Option((140, 232 + i * 90, 1000, 80), k, t, c) for i, (k, t, c) in enumerate(OPTIONS)]

        self.state, self.t = "INTRO", 0.0
        self.fade, self.next = 255.0, None
        self.new_game()

    # ---- data
    def new_game(self):
        self.inspected = set()          # keys of everything the player has clicked (kept for the whole mission)
        self.sel = None                 # currently selected hotspot dict
        self.identified = False
        self.hint_text, self.hint_t, self.hint_i, self.hint_j = "", 0.0, 0, 0
        self.choice = None
        self.flash = 0.0
        self.hover = None
        self.hint_text = "Athena hints appear here. Press ATHENA HINT if you'd like a nudge."

    def spot(self, key):
        return next(h for h in HOTSPOTS if h["key"] == key)

    def hint(self, bank, attr):
        i = getattr(self, attr)
        self.hint_text, self.hint_t = bank[i % len(bank)], 0.0
        setattr(self, attr, i + 1)
        self.snd.play("click")

    # ---- state machine
    def go(self, state, fade=True):
        if self.next is not None:
            return
        if fade:
            self.next = state
        else:
            self.enter(state)

    def enter(self, state):
        self.state, self.t = state, 0.0
        if state == "IDENTIFICATION":
            self.identified = True
            self.snd.play("ok")
        elif state == "ALERT":
            self.snd.play("alert")
            self.flash = 0.7
        elif state == "DECISION":
            self.choice = None
            self.hint_text, self.hint_t = "Athena hints appear here. Press HINT if you'd like a nudge.", 0.0
        elif state == "FEEDBACK":
            if self.choice == CORRECT:
                self.snd.play("win")
            else:
                self.snd.play("alert")
                self.flash = 0.6
        elif state == "COMPLETE":
            self.snd.play("win")
        elif state == "INVESTIGATION" and not self.inspected:
            self.hint_text = "Athena hints appear here. Press ATHENA HINT if you'd like a nudge."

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

    # ---- input
    SX, SY = 20, 70                      # where the caf\u00e9 scene sits on screen

    def hotspot_at(self, pos):
        """Which caf\u00e9 person/object is under the mouse? People are checked before objects."""
        lx, ly = pos[0] - self.SX, pos[1] - self.SY
        for kind in ("person", "object"):
            for h in HOTSPOTS:
                if h["kind"] == kind and pygame.Rect(h["rect"]).collidepoint(lx, ly):
                    return h
        return None

    def intro_done(self):
        return (self.t - 1.6) * 45 >= len(INTRO_TEXT) + 2

    def on_down(self, pos):
        if self.btn_sound.hit(pos):
            return self.toggle_sound()
        st = self.state
        if st == "INTRO":
            if self.intro_done() and self.btn_start.hit(pos):
                self.snd.play("click")
                self.new_game()
                self.go("INVESTIGATION")
            else:
                self.t = max(self.t, 1.6 + (len(INTRO_TEXT) + 2) / 45 + 0.1)        # click = skip typing
        elif st == "INVESTIGATION":
            if self.btn_hint.hit(pos):
                return self.hint(HINTS_INVEST, "hint_i")
            h = self.hotspot_at(pos)
            if h:
                self.sel = h
                self.inspected.add(h["key"])
                if h["key"] == "surfer":
                    self.go("IDENTIFICATION", fade=False)
                else:
                    self.snd.play("click")
        elif st == "IDENTIFICATION" and self.btn_secure.hit(pos):
            self.snd.play("click")
            self.go("ALERT")
        elif st == "ALERT" and self.t > 0.8 and self.btn_alert_continue.hit(pos):
            self.snd.play("click")
            self.go("DECISION")
        elif st == "DECISION":
            if self.btn_hint2.hit(pos):
                return self.hint(HINTS_DECIDE, "hint_j")
            for o in self.options:
                if o.hit(pos):
                    self.choice = o.key
                    self.go("FEEDBACK", fade=False)
                    break
        elif st == "FEEDBACK":
            if self.choice == CORRECT and self.btn_complete.hit(pos):
                self.snd.play("click")
                self.go("COMPLETE")
            elif self.choice != CORRECT and self.btn_retry.hit(pos):
                self.snd.play("click")
                self.go("DECISION", fade=False)           # investigation + identification are preserved
        elif st == "COMPLETE" and self.btn_back.hit(pos):
            self.snd.play("click")
            self.go("MENU")
        elif st == "MENU":
            if self.btn_replay.hit(pos):
                self.snd.play("click")
                self.new_game()
                self.go("INTRO")
            elif self.btn_quit.hit(pos):
                raise BackToHub()

    # ---- update
    def update(self, dt):
        self.t += dt
        self.clock_t += dt
        self.hint_t += dt
        self.flash = max(0, self.flash - dt * 1.6)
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
            self.fade = max(0, self.fade - dt * (220 if self.state == "INTRO" else 500))
        self.hover = self.hotspot_at(self.mouse) if self.state == "INVESTIGATION" and self.next is None else None
        want_hand = self.hover is not None
        if want_hand != self.cursor_hand:                      # hand cursor over clickable things
            self.cursor_hand = want_hand
            try:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND if want_hand else pygame.SYSTEM_CURSOR_ARROW)
            except Exception:
                pass
        active = {"INTRO": [self.btn_start], "INVESTIGATION": [self.btn_hint], "IDENTIFICATION": [self.btn_secure],
                  "ALERT": [self.btn_alert_continue], "DECISION": self.options + [self.btn_hint2],
                  "FEEDBACK": [self.btn_complete, self.btn_retry], "COMPLETE": [self.btn_back],
                  "MENU": [self.btn_replay, self.btn_quit]}
        for b in active.get(self.state, []) + [self.btn_sound]:
            b.update(self.mouse, dt)

    # ---- shared drawing
    def avatar(self, s, cx, cy, r=28):
        pulse = 3 * math.sin(self.clock_t * 3) * r / 28
        pygame.draw.circle(s, (229, 235, 238), (cx, cy), int(r + 6 + pulse), 2)
        pygame.draw.circle(s, (230, 233, 236), (cx, cy), r)
        pygame.draw.circle(s, CYAN, (cx, cy), r, 2)
        for dx in (-r // 3, r // 3):
            pygame.draw.circle(s, CYAN, (cx + dx, cy - r // 7), max(2, r // 7))
        pygame.draw.arc(s, CYAN, (cx - r // 2, cy - 2, r, int(r * .55)), math.pi * 1.15, math.pi * 1.85, 2)

    def draw_bars(self, s):
        pygame.draw.rect(s, (255, 255, 255), (0, 0, W, 52))
        pygame.draw.line(s, CYAN, (0, 52), (W, 52), 2)
        text(s, "PROJECT ATHENA", font(22, True), CYAN, (20, 13))
        text(s, "|  LEVEL 7  |  SHOULDER SURFING: SPOT THE SHOULDER SURFER", font(19, True), WHITE, (230, 14))
        self.btn_sound.draw(s)
        pygame.draw.rect(s, (255, 255, 255), (0, 680, W, 40))
        pygame.draw.line(s, BLUE, (0, 680), (W, 680), 2)
        done = self.state in ("COMPLETE", "MENU") or (self.state == "FEEDBACK" and self.choice == CORRECT)
        if done:
            status, col = "ACCOUNT STATUS: SECURITY ACTION TAKEN", GREEN
        elif self.state in ("ALERT", "DECISION", "FEEDBACK"):
            status, col = "ACCOUNT STATUS: REVIEW RECOMMENDED", AMBER
        elif self.identified:
            status, col = "POSSIBLE EXPOSURE IDENTIFIED", AMBER
        else:
            status, col = "INVESTIGATION IN PROGRESS", CYAN
        stage = {"INVESTIGATION": "INVESTIGATE THE CAF\u00c9", "IDENTIFICATION": "IDENTIFIED", "ALERT": "SECURITY ALERT",
                 "DECISION": "FINAL DECISION", "FEEDBACK": "FEEDBACK"}.get(self.state, "MISSION COMPLETE")
        text(s, "LOCATION: CROWDED CAF\u00c9", font(15, True), WHITE, (20, 691))
        text(s, f"INSPECTED: {len(self.inspected)}/{len(HOTSPOTS)}", font(15, True), GREEN if self.inspected else GREY, (330, 691))
        text(s, "STAGE: " + stage, font(15, True), WHITE, (520, 691))
        text(s, status, font(15, True), col, (880, 691))

    def draw(self):
        s = self.canvas
        s.blit(self.bg, (0, 0))
        for x, y, _ in self.particles:
            pygame.draw.rect(s, (158, 192, 207), (x, y, 2, 2))
        s.blit(self.scanline, (0, (self.clock_t * 90) % H))
        getattr(self, "draw_" + self.state.lower())(s)
        if self.flash > 0:
            f = pygame.Surface((W, H), pygame.SRCALPHA)
            f.fill((255, 0, 30, int(55 * self.flash)))
            s.blit(f, (0, 0))
        if self.fade > 0:
            f = fade_surface(self.fade)
            s.blit(f, (0, 0))

    # ---- title / mission transition screen
    def draw_intro(self, s):
        t = self.clock_t
        panel(s, (200, 70, 880, 500), CYAN, glow=0.5 + 0.3 * math.sin(t * 3))
        draw_eye(s, 640, 135, 46, CYAN, math.sin(t * 1.5))
        text(s, "PROJECT ATHENA", font(48, True), (158, 199, 215), (643, 218), center=True)
        text(s, "PROJECT ATHENA", font(48, True), WHITE, (640, 216), center=True)
        text(s, "LEVEL 7: SHOULDER SURFING", font(30, True), CYAN, (640, 275), center=True)
        text(s, "SPOT THE SHOULDER SURFER", font(22, True), AMBER, (640, 316), center=True)
        pygame.draw.line(s, (158, 192, 207), (260, 346), (1020, 346))
        paragraph(s, "\u201c" + INTRO_TEXT + "\u201d", font(20), WHITE, 260, 372, 760, int((self.t - 1.6) * 45), 30)
        if self.intro_done():
            self.btn_start.draw(s)

    # ---- the caf\u00e9
    def draw_investigation(self, s):
        self.draw_bars(s)
        self.draw_cafe(s)
        self.draw_side(s)

    def draw_identification(self, s):
        self.draw_bars(s)
        self.draw_cafe(s)
        self.draw_ident_panel(s)

    def draw_cafe(self, s):
        t, ox, oy = self.clock_t, self.SX, self.SY
        panel(s, (ox - 3, oy - 3, 866, 596), (255, 170, 80), alpha=0, glow=0.5)        # warm frame vs cool UI
        s.blit(self.cafe, (ox, oy))
        self.draw_people(s, t, ox, oy)
        warm = pygame.Surface((860, 590), pygame.SRCALPHA)                                # warm ambient light
        warm.fill((255, 200, 120, 12))
        s.blit(warm, (ox, oy))
        # hover / selection outlines
        for h in HOTSPOTS:
            r = pygame.Rect(h["rect"]).move(ox, oy)
            if h is self.hover and self.state == "INVESTIGATION":
                pygame.draw.rect(s, WHITE, r, 1, border_radius=8)
            if h is self.sel and self.state == "INVESTIGATION":
                pygame.draw.rect(s, AMBER, r, 2, border_radius=8)
        if self.identified and self.state in ("IDENTIFICATION", "INVESTIGATION"):
            self.draw_surfer_marker(s, t, ox, oy)

    def draw_surfer_marker(self, s, t, ox, oy):
        """Cyan outline + animated dashed line of sight from the student to Simran's laptop."""
        r = pygame.Rect(self.spot("surfer")["rect"]).move(ox, oy)
        pulse = 0.5 + 0.5 * math.sin(t * 5)
        g = pygame.Surface((r.w + 24, r.h + 24), pygame.SRCALPHA)
        pygame.draw.rect(g, (*CYAN, int(60 + 80 * pulse)), g.get_rect(), 5, border_radius=14)
        s.blit(g, (r.x - 12, r.y - 12))
        pygame.draw.rect(s, CYAN, r, 3, border_radius=10)
        x0, y0, x1, y1 = ox + 688, oy + 330, ox + 400, oy + 330
        for i in range(0, 20):
            f = ((i + t * 3) % 20) / 20
            if i % 2 == 0:
                a, b = lerp(x0, x1, f), lerp(x0, x1, min(1, f + 0.025))
                pygame.draw.line(s, AMBER, (a, y0), (b, y1), 3)
        tag = pygame.Rect(r.centerx - 105, r.y - 36, 210, 24)
        pygame.draw.rect(s, (212, 238, 244), tag, border_radius=6)
        pygame.draw.rect(s, CYAN, tag, 2, border_radius=6)
        text(s, "POSSIBLE OBSERVER", font(13, True), CYAN, tag.center, center=True)

    def glance(self, t):
        """Shoulder surfer's repeated glances (period 4.0 s): mostly at his phone, two quick looks at the laptop."""
        p = t % 4.0
        return (1.6 < p < 2.25) or (3.2 < p < 3.7)

    def draw_people(self, s, t, ox, oy):
        P = lambda x, y: (ox + x, oy + y)
        skin1, skin2, skin3, skin4 = (224, 172, 140), (190, 130, 100), (238, 196, 160), (160, 106, 80)
        blink = lambda off, per=3.4: ((t + off) % per) < 0.12
        # --- window reader (front): reading a book, sipping coffee now and then
        x, y = P(130, 176)
        torso(s, x, y + 18, (184, 199, 215), skin=skin3)
        ph = (t + 1.0) % 7
        sip = math.sin(math.pi * ph / 1.4) if ph < 1.4 else 0.0
        head(s, x, y + int(2 * sip), "front", skin3, (120, 80, 50), (0.0, 0.9 - 1.6 * sip), blink(0.5), "glasses")
        pygame.draw.polygon(s, (230, 226, 210), [(ox + 96, oy + 232), (ox + 130, oy + 226), (ox + 130, oy + 242), (ox + 96, oy + 246)])
        pygame.draw.polygon(s, (240, 236, 220), [(ox + 130, oy + 226), (ox + 164, oy + 232), (ox + 164, oy + 246), (ox + 130, oy + 242)])
        cx_, cy_ = lerp(ox + 178, x + 6, sip), lerp(oy + 232, y + 12, sip)
        arm(s, (x - 16, y + 30), (ox + 118, oy + 232), (184, 199, 215), skin3)
        arm(s, (x + 16, y + 30), (cx_, cy_ + 4), (184, 199, 215), skin3)
        cup(s, int(cx_), int(cy_), t if sip < 0.1 else None)
        # --- two chatting customers (side views) with animated speech dots
        for fx, face, col, sk, hr in ((95, "right", (190, 90, 80), skin4, (30, 24, 24)), (185, "left", (90, 140, 90), skin2, (150, 100, 40))):
            hx, hy = P(fx, 332 + int(1.5 * math.sin(t * 2 + fx)))
            torso(s, hx, hy + 20, col, w=40, skin=sk)
            head(s, hx, hy, face, sk, hr, (0.9 if face == "right" else -0.9, 0.0), blink(fx / 50))
            arm(s, (hx, hy + 38), (hx + (22 if face == "right" else -22), oy + 372), col, sk)
            cup(s, hx + (28 if face == "right" else -28), oy + 372)
        speaker = int(t / 2.2) % 2
        bx, by = P(95 if speaker == 0 else 185, 286)
        pygame.draw.ellipse(s, (250, 250, 252), (bx - 22, by - 12, 44, 24))
        for k in range(3):
            pygame.draw.circle(s, (188, 188, 196), (bx - 10 + k * 10, by), 2 + (1 if int(t * 4) % 3 == k else 0))
        # --- headphones student (front) bobbing to music, looking at phone
        bob = int(2 * math.sin(t * 6))
        x, y = P(150, 456 + bob)
        torso(s, x, y + 18, (215, 192, 218), skin=skin2)
        head(s, x, y, "front", skin2, (30, 24, 24), (0.0, 1.0), blink(1.7), "headphones")
        pygame.draw.rect(s, (232, 232, 233), (x - 8, oy + 494, 16, 26), border_radius=3)
        pygame.draw.rect(s, (90, 160, 220), (x - 6, oy + 497, 12, 20), border_radius=2)
        arm(s, (x - 16, y + 36), (x - 8, oy + 512 + int(math.sin(t * 8))), (215, 192, 218), skin2)
        arm(s, (x + 16, y + 36), (x + 8, oy + 514 - int(math.sin(t * 8))), (215, 192, 218), skin2)
        # --- student with own laptop (front): laptop back faces us
        x, y = P(560, 466)
        torso(s, x, y + 18, (60, 150, 140), skin=skin3)
        head(s, x, y, "front", skin3, (60, 40, 30), (0.0, 0.8 + 0.3 * math.sin(t * 0.7)), blink(2.2))
        pygame.draw.rect(s, (192, 194, 200), (ox + 515, oy + 492, 90, 44), border_radius=5)
        pygame.draw.circle(s, (200, 205, 220), (ox + 560, oy + 514), 7, 2)
        for dx, ph_ in ((-34, 0), (34, 1.6)):
            pygame.draw.circle(s, skin3, (ox + 560 + dx, oy + 536 + int(2 * math.sin(t * 14 + ph_))), 6)
        # --- customer at the counter (front): looks up at the menu board, never toward Simran
        x, y = P(600, 218)
        pygame.draw.rect(s, (180, 184, 196), (x - 18, y + 70, 36, 50), border_radius=6)
        torso(s, x, y + 18, (200, 150, 70), skin=skin1)
        head(s, x, y, "front", skin1, (40, 28, 24), (0.4 * math.sin(t * 0.9), -1.0), blink(0.9))
        arm(s, (x - 22, y + 30), (x - 20, y + 74), (200, 150, 70), skin1)
        arm(s, (x + 22, y + 30), (x + 20, y + 74), (200, 150, 70), skin1)
        # --- barista behind the counter wiping down
        x, y = P(690, 88)
        torso(s, x, y + 18, (230, 230, 232), skin=skin4)
        head(s, x, y, "front", skin4, (30, 24, 24), (0.5 * math.sin(t * 0.8), 0.3), blink(1.1), "cap")
        pygame.draw.rect(s, (60, 90, 60), (x - 22, y + 24, 44, 22), border_radius=6)
        arm(s, (x + 22, y + 30), (x + 26 + 14 * math.sin(t * 2), oy + 112), (230, 230, 232), skin4)
        # --- Simran (side view, facing her laptop), typing; name tag makes her easy to spot
        sx, sy = P(520, 302 + int(math.sin(t * 2)))
        torso(s, sx, sy + 20, (176, 62, 142), w=44, skin=skin1)
        head(s, sx, sy, "left", skin1, (28, 20, 30), (-1.0, 0.3), blink(0.3), ponytail=True)
        for k, ph_ in enumerate((0, 2)):
            arm(s, (sx - 6, sy + 42), (ox + 410 + 14 * k + int(3 * math.sin(t * 13 + ph_)), oy + 378), (176, 62, 142), skin1)
        tag = pygame.Rect(sx - 34, sy - 44, 68, 20)
        pygame.draw.rect(s, (212, 238, 244), tag, border_radius=6)
        pygame.draw.rect(s, CYAN, tag, 1, border_radius=6)
        text(s, "SIMRAN", font(12, True), CYAN, tag.center, center=True)
        # --- laptop with the fictional college portal login screen
        self.draw_laptop(s, t, ox, oy)
        # --- the student behind Simran: ordinary look, repeated glances toward her screen
        g = self.glance(t)
        x, y = P(700, 332 - (2 if g else 0))
        torso(s, x, y + 20, (90, 150, 190), w=44, skin=skin3)
        head(s, x - (3 if g else 0), y, "left", skin3, (90, 60, 40), (-1.0, -0.05) if g else (-0.6, 0.9), blink(0.2, 3.9) and not g)
        pygame.draw.rect(s, (232, 232, 233), (ox + 654, oy + 392, 18, 28), border_radius=3)
        pygame.draw.rect(s, (100, 170, 230), (ox + 656, oy + 395, 14, 22), border_radius=2)
        arm(s, (x - 4, y + 44), (ox + 664, oy + 408 + int(math.sin(t * 7))), (90, 150, 190), skin3)

    def draw_laptop(self, s, t, ox, oy):
        pygame.draw.polygon(s, (184, 186, 194), [(ox + 320, oy + 382), (ox + 440, oy + 382), (ox + 456, oy + 400), (ox + 304, oy + 400)])
        scr = pygame.Rect(ox + 336, oy + 292, 100, 88)
        pygame.draw.rect(s, (233, 233, 235), scr.inflate(8, 8), border_radius=5)
        pygame.draw.rect(s, (230, 232, 236), scr)
        pygame.draw.rect(s, (173, 196, 234), (scr.x, scr.y, scr.w, 14))
        text(s, "COLLEGE PORTAL", font(9, True), WHITE, (scr.centerx, scr.y + 7), center=True)
        for k, label in enumerate(("ID", "PW")):
            fy = scr.y + 24 + k * 22
            pygame.draw.rect(s, (230, 236, 248), (scr.x + 12, fy, scr.w - 24, 15), border_radius=3)
            text(s, label, font(8, True), (192, 196, 207), (scr.x + 15, fy + 3))
        dots = 1 + int((t % 6) / 0.7)                                   # fictional typing: masked dots only
        for k in range(min(dots, 9)):
            pygame.draw.circle(s, (232, 233, 236), (scr.x + 34 + k * 7, scr.y + 24 + 22 + 8), 2)
        for k in range(5):
            pygame.draw.circle(s, (232, 233, 236), (scr.x + 34 + k * 7, scr.y + 24 + 8), 2)
        pygame.draw.rect(s, (173, 207, 245), (scr.x + 28, scr.y + 70, scr.w - 56, 12), border_radius=3)
        glow = pygame.Surface((scr.w + 60, scr.h + 60), pygame.SRCALPHA)
        pygame.draw.rect(glow, (60, 140, 255, 22), glow.get_rect(), border_radius=18)
        s.blit(glow, (scr.x - 30, scr.y - 30))

    # ---- right-hand panels
    def draw_athena_box(self, s, r):
        panel(s, r, CYAN, alpha=215, glow=0.25)
        self.avatar(s, r.x + 34, r.y + 40, 20)
        text(s, "ATHENA", font(15, True), CYAN, (r.x + 66, r.y + 10))
        paragraph(s, self.hint_text, font(15), WHITE, r.x + 66, r.y + 34, r.w - 82, int(self.hint_t * 60), 20)

    def draw_side(self, s):
        panel(s, (895, 70, 370, 118), BLUE)
        text(s, "OBJECTIVE", font(15, True), CYAN, (912, 80))
        paragraph(s, INSTRUCTION, font(14), WHITE, 912, 104, 336, lh=19)
        panel(s, (895, 198, 370, 250), CYAN)
        text(s, "INSPECTION", font(15, True), CYAN, (912, 208))
        h = self.sel
        if h is None:
            paragraph(s, "Select a person or object in the caf\u00e9 to inspect it.", font(15), GREY, 912, 244, 336, lh=21)
        else:
            text(s, h["name"], font(16, True), AMBER, (912, 238))
            y = paragraph(s, h["desc"], font(15), WHITE, 912, 268, 336, lh=21)
            if h["fb"]:
                paragraph(s, h["fb"], font(14), AMBER, 912, y + 12, 336, lh=19)
        text(s, f"INSPECTED {len(self.inspected)}/{len(HOTSPOTS)}", font(13, True), GREEN if self.inspected else GREY, (912, 424))
        self.draw_athena_box(s, pygame.Rect(895, 458, 370, 150))
        self.btn_hint.draw(s)

    def draw_ident_panel(self, s):
        panel(s, (895, 70, 370, 590), CYAN, glow=0.6 + 0.4 * math.sin(self.clock_t * 4))
        draw_warning(s, 930, 112, 18, AMBER, math.sin(self.clock_t * 5))
        y = paragraph(s, IDENT_TITLE, font(18, True), CYAN, 960, 92, 290, lh=24)
        pygame.draw.line(s, (158, 192, 207), (912, y + 14), (1248, y + 14))
        k = int(self.t * 70)
        y2 = paragraph(s, "\u201c" + IDENT_TEXT + "\u201d", font(17), WHITE, 912, y + 30, 336, k, 24)
        text(s, "WHAT IS SHOULDER SURFING?", font(14, True), AMBER, (912, y2 + 22))
        paragraph(s, IDENT_EXPLAIN, font(15), (84, 96, 128), 912, y2 + 48, 336, max(0, k - 90), 21)
        self.btn_secure.draw(s)

    # ---- simulated security alert
    def draw_alert(self, s):
        self.draw_bars(s)
        panel(s, (140, 75, 1000, 590), RED, glow=0.6 + 0.3 * math.sin(self.clock_t * 3))
        text(s, "ATHENA SECURITY ALERT", font(34, True), RED, (640, 118), center=True)
        text(s, "POTENTIAL CREDENTIAL EXPOSURE", font(24, True), AMBER, (640, 163), center=True)
        text(s, "Simran's college portal credentials may have been observed in the caf\u00e9.", font(18), WHITE, (640, 205), center=True)
        k = ease(self.t / 0.6)                                          # notification slides in from above
        card = pygame.Rect(260, 240 + int(-60 * (1 - k)), 760, 320)
        panel(s, card, RED, alpha=250, glow=0.9)
        pygame.draw.circle(s, RED, (card.x + 40, card.y + 38), 18)
        text(s, "!", font(26, True), WHITE, (card.x + 40, card.y + 38), center=True)
        text(s, "COLLEGE PORTAL SECURITY", font(13, True), GREY, (card.x + 74, card.y + 14))
        text(s, "UNUSUAL LOGIN ATTEMPT DETECTED", font(24, True), RED, (card.x + 74, card.y + 34))
        tag = pygame.Rect(card.right - 160, card.y + 12, 144, 22)
        pygame.draw.rect(s, (255, 238, 205), tag, border_radius=6)
        pygame.draw.rect(s, AMBER, tag, 1, border_radius=6)
        text(s, "SIMULATED ALERT", font(12, True), AMBER, tag.center, center=True)
        pygame.draw.line(s, (80, 40, 50), (card.x + 20, card.y + 82), (card.right - 20, card.y + 82))
        for i, (a, b, c) in enumerate(ALERT_ROWS):
            y = card.y + 104 + i * 40
            text(s, a, font(18), GREY, (card.x + 40, y))
            text(s, b, font(18, True), c, (card.x + 290, y))
        text(s, "Fictional alert for this educational simulation. No real account or login is involved.",
             font(13), GREY, (card.centerx, card.bottom - 24), center=True)
        if self.t > 0.8:
            self.btn_alert_continue.draw(s)

    # ---- final decision
    def draw_decision(self, s):
        self.draw_bars(s)
        panel(s, (120, 75, 1040, 590), CYAN, glow=0.4 + 0.2 * math.sin(self.clock_t * 3))
        pygame.draw.rect(s, CYAN, (222, 126, 26, 20), border_radius=4)                 # padlock icon
        pygame.draw.arc(s, CYAN, (225, 108, 20, 26), 0, math.pi, 3)
        text(s, "PROTECT SIMRAN'S ACCOUNT", font(32, True), CYAN, (660, 128), center=True)
        paragraph(s, QUESTION, font(17), WHITE, 160, 168, 960, lh=24)
        for o in self.options:
            o.draw(s)
        r = pygame.Rect(140, 600, 860, 52)
        panel(s, r, CYAN, alpha=210, glow=0.25)
        self.avatar(s, r.x + 28, r.centery, 16)
        paragraph(s, self.hint_text, font(14), WHITE, r.x + 56, r.y + 8, r.w - 70, int(self.hint_t * 60), 19)
        self.btn_hint2.draw(s)

    def draw_feedback(self, s):
        self.draw_bars(s)
        ok = self.choice == CORRECT
        col = GREEN if ok else RED
        panel(s, (120, 75, 1040, 590), col, glow=0.6 + 0.4 * math.sin(self.clock_t * 3))
        if ok:
            draw_check(s, 236, 124, 22)
            text(s, "CORRECT! ACCOUNT SECURITY RESTORED", font(30, True), GREEN, (700, 124), center=True)
            paragraph(s, OK_TEXT, font(18), WHITE, 170, 172, 940, int(self.t * 90), 26)
            paragraph(s, OK_EXPLAIN, font(15), (84, 96, 128), 170, 285, 940, max(0, int((self.t - 1.2) * 100)), 22)
            k = ease((self.t - 0.4) / 0.6)
            draw_shield(s, 300, 470, 70 * k + 2, GREEN)
            for i in range(3):                                          # expanding rings = green confirmation pulse
                rad = ((self.t * 60 + i * 40) % 120) + 70
                g = pygame.Surface((300, 300), pygame.SRCALPHA)
                pygame.draw.circle(g, (*GREEN, int(90 * (1 - (rad - 70) / 120))), (150, 150), int(rad), 3)
                s.blit(g, (150, 320))
            pill = pygame.Rect(450, 440, 640, 60)
            panel(s, pill, GREEN, alpha=220, glow=0.6)
            text(s, "ACCOUNT STATUS: SECURITY ACTION TAKEN", font(24, True), GREEN, pill.center, center=True)
            self.btn_complete.draw(s)
        else:
            draw_warning(s, 320, 135, 26, RED, math.sin(self.clock_t * 6))
            text(s, "NOT QUITE!", font(42, True), RED, (660, 135), center=True)
            text(s, f"Your answer: {self.choice}", font(14), GREY, (640, 190), center=True)
            paragraph(s, WRONG.get(self.choice, ""), font(22), WHITE, 190, 240, 900, int(self.t * 90), 32)
            text(s, "Your investigation is kept - reconsider the final action.", font(16), GREY, (640, 480), center=True)
            self.btn_retry.draw(s)

    # ---- completion
    def draw_complete(self, s):
        self.draw_bars(s)
        t = self.clock_t
        draw_trophy(s, 340, 92, 20)
        text(s, "MISSION COMPLETE!", font(38, True), GREEN, (640, 90), center=True)
        text(s, "LEVEL 7: SHOULDER SURFING \u2014 THE WATCHER BEHIND", font(20, True), CYAN, (640, 134), center=True)
        ach = pygame.Rect(210, 160, 440, 58)
        panel(s, ach, AMBER, alpha=210, glow=0.6 + 0.4 * math.sin(t * 3))
        draw_shield(s, ach.x + 34, ach.centery, 18, AMBER, check=False)
        text(s, "Achievement Unlocked:", font(13), WHITE, (ach.x + 66, ach.y + 8))
        text(s, "PRIVACY PROTECTOR", font(22, True), AMBER, (ach.x + 66, ach.y + 27))
        rew = pygame.Rect(670, 160, 400, 58)
        panel(s, rew, GREEN, alpha=210, glow=0.5)
        text(s, "Reward:", font(14), WHITE, (rew.x + 24, rew.y + 20))
        text(s, f"+{XP_REWARD} XP", font(26, True), GREEN, (rew.x + 110, rew.y + 14))
        paragraph(s, "Great work! You identified a possible shoulder-surfing risk and helped Simran take the right steps "
                  "to protect her college portal account.", font(16), WHITE, 150, 238, 980, lh=22)
        panel(s, (50, 290, 860, 332), CYAN)
        text(s, "WHAT YOU LEARNED", font(18, True), CYAN, (74, 304))
        y = 338
        for l in LEARNING:
            draw_check(s, 84, y + 10, 8)
            y = paragraph(s, l, font(15), WHITE, 104, y, 780, lh=20) + 10
        panel(s, (930, 290, 300, 332), GREEN, glow=0.6 + 0.4 * math.sin(t * 3))
        draw_shield(s, 1080, 430, 64 + 4 * math.sin(t * 3), GREEN)
        pygame.draw.rect(s, GREEN, (1068, 424, 24, 18), border_radius=3)               # privacy lock on the shield
        pygame.draw.arc(s, GREEN, (1070, 408, 20, 24), 0, math.pi, 3)
        text(s, "ACCOUNT SECURED", font(17, True), GREEN, (1080, 530), center=True)
        text(s, "PRIVACY PROTECTED", font(13), GREY, (1080, 556), center=True)
        self.btn_back.draw(s)

    def draw_menu(self, s):
        self.draw_bars(s)
        self.avatar(s, 640, 190, 44)
        text(s, "LEVEL 7 COMPLETE", font(38, True), GREEN, (640, 290), center=True)
        text(s, "Athena is standing by for the next mission briefing...", font(18), GREY, (640, 340), center=True)
        text(s, "(Placeholder menu - connect the next level here)", font(14), (130, 140, 165), (640, 365), center=True)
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
                    self.on_down(self.to_canvas(e.pos))      # one click = one action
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
