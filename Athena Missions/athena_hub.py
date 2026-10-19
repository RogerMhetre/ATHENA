"""
PROJECT ATHENA - mission hub (optional launcher)      athena_hub.py
Shows all missions as bright cards.  Keep every file of this folder together, then:   python athena_hub.py
(Every mission can also be started on its own, e.g.  python mission01.py)
"""
from athena_theme import *

import importlib

# =====================================================================================================
#  MISSION HUB  -  the home screen: pick any mission, ESC inside a mission brings you back here
# =====================================================================================================
MISSIONS = [
    # (badge, title, tag, blurb, accent, factory)
    ("01", "Infected Pendrive", "MALWARE  /  USB SAFETY", "Scan an unknown USB drive and quarantine the threat.", CYAN, "mission01"),
    ("02", "Stop the Spread", "WORMS  /  NETWORKS", "Isolate infected computers before the worm reaches the whole lab.", RED, "mission02"),
    ("03", "Trojan Horse", "TROJANS  /  PROCESSES", "Find the hidden process that pretends to be harmless.", AMBER, "mission03"),
    ("05", "Phishing Alert", "SPOT THE FAKE EMAIL", "Inspect a suspicious email and find every warning sign.", BLUE, "mission05"),
    ("06", "Tailgating", "PHYSICAL ACCESS", "Stop an unverified visitor from slipping into the restricted lab.", GREEN, "tailgating_mission"),
    ("07", "Shoulder Surfing", "SCREEN PRIVACY", "Find out who is watching Simran's screen in the cafe.", VIOLET, "athena_shoulder_surfing"),
    ("08", "Pretexting", "SOCIAL ENGINEERING", "A fake IT support call wants an OTP. Spot the red flags.", MAROON, "pretexting_mission"),
    ("BIO", "Biometrics", "FINGERPRINT AUTH", "Test enrolled fingerprints and decide how to lock the phone down.", GREEN, "biometrics_mission"),
]


class Hub:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("PROJECT ATHENA - Cybersecurity Training Missions")
        info = pygame.display.Info()
        k = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * k), int(H * k)), pygame.RESIZABLE)
        self.canvas = pygame.Surface((W, H))
        self.scale, self.off, self.mouse, self.t = 1.0, (0, 0), (0, 0), 0.0
        self.bg = make_bg()
        self.snd = Sound()
        self.cards = []
        for i, m in enumerate(MISSIONS):
            col, row = i % 4, i // 4
            self.cards.append(pygame.Rect(44 + col * 304, 214 + row * 232, 280, 208))
        self.hov = [0.0] * len(MISSIONS)
        self.quit_btn = Button((W - 44 - 150, 70, 150, 44), "QUIT", GREY, 16)
        self.fade = 255.0

    def to_canvas(self, pos):
        return ((pos[0] - self.off[0]) / self.scale, (pos[1] - self.off[1]) / self.scale)

    def present(self):
        ww, wh = self.screen.get_size()
        self.scale = min(ww / W, wh / H)
        size = (int(W * self.scale), int(H * self.scale))
        self.off = ((ww - size[0]) // 2, (wh - size[1]) // 2)
        self.screen.fill(BG)
        self.screen.blit(self.canvas if size == (W, H) else pygame.transform.smoothscale(self.canvas, size), self.off)
        pygame.display.flip()

    def draw_shield(self, s, cx, cy, z, col):
        pts = [(cx, cy - z), (cx + z * .85, cy - z * .55), (cx + z * .75, cy + z * .2), (cx, cy + z), (cx - z * .75, cy + z * .2), (cx - z * .85, cy - z * .55)]
        pygame.draw.polygon(s, mix(PANEL, col, .14), pts)
        pygame.draw.polygon(s, col, pts, 4)
        pygame.draw.lines(s, col, False, [(cx - z * .38, cy), (cx - z * .08, cy + z * .3), (cx + z * .42, cy - z * .28)], 5)

    def draw(self):
        s, t = self.canvas, self.t
        s.blit(self.bg, (0, 0))
        # header
        self.draw_shield(s, 118, 108, 46 + 2 * math.sin(t * 2.5), CYAN)
        text(s, "PROJECT ATHENA", font(54, True), INK, (190, 62))
        text(s, "Cybersecurity training missions", font(22), GREY, (194, 130))
        pygame.draw.rect(s, CYAN, (194, 164, 74, 4), border_radius=2)
        pygame.draw.rect(s, AMBER, (274, 164, 34, 4), border_radius=2)
        text(s, "Choose a mission to begin.  Press ESC inside any mission to come back here.", font(17), GREY, (194, 178))
        for i, (badge, title, tag, blurb, col, _) in enumerate(MISSIONS):
            r, h = self.cards[i], self.hov[i]
            r = r.move(0, -int(6 * h))
            panel(s, r, col, alpha=255, glow=0.3 + 1.2 * h)
            c = (r.x + 50, r.y + 58)
            pygame.draw.circle(s, mix(PANEL, col, .16), c, 30)
            pygame.draw.circle(s, col, c, 30, 3)
            text(s, badge, font(21 if len(badge) < 3 else 16, True), col, c, center=True)
            text(s, title, font(21, True), INK, (r.x + 94, r.y + 36))
            text(s, tag, font(12, True), col, (r.x + 94, r.y + 66))
            paragraph(s, blurb, font(15), GREY, r.x + 22, r.y + 106, r.w - 44, lh=20)
            text(s, "START  >", font(15, True), col, (r.x + 22, r.bottom - 34))
        self.quit_btn.rect.topleft = (W - 44 - 150, 70)
        self.quit_btn.draw(s)
        text(s, "TIP: never share an OTP with anyone who calls you - real organisations will never ask for it.", font(13), GREY, (W // 2, H - 48), center=True)
        text(s, "A  T  H  E  N  A     /     S T A Y   A W A R E .   S T A Y   S A F E .", font(13, True), (176, 166, 150), (W // 2, H - 22), center=True)
        if self.fade > 0:
            s.blit(fade_surface(self.fade), (0, 0))

    def run(self):
        """Returns the factory name of the mission to launch (or exits the program)."""
        clock = pygame.time.Clock()
        pygame.display.set_caption("PROJECT ATHENA - Cybersecurity Training Missions")
        while True:
            dt = min(clock.tick(FPS) / 1000, 0.05)
            self.t += dt
            self.fade = max(0, self.fade - dt * 600)
            self.mouse = self.to_canvas(pygame.mouse.get_pos())
            for i, r in enumerate(self.cards[:len(MISSIONS)]):
                self.hov[i] += ((1.0 if r.collidepoint(self.mouse) else 0.0) - self.hov[i]) * min(1, dt * 12)
            self.quit_btn.update(self.mouse, dt)
            for e in pygame.event.get():
                if e.type == pygame.QUIT or (e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE):
                    pygame.quit()
                    sys.exit()
                elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                    pos = self.to_canvas(e.pos)
                    if self.quit_btn.hit(pos):
                        pygame.quit()
                        sys.exit()
                    for i, r in enumerate(self.cards[:len(MISSIONS)]):
                        if r.collidepoint(pos):
                            self.snd.play("click")
                            return MISSIONS[i][5]
            self.draw()
            self.present()


def main():
    while True:
        hub = Hub()
        name = hub.run()
        try:
            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
        except Exception:
            pass
        try:
            importlib.import_module(name).Game().run()
        except BackToHub:
            pass


if __name__ == "__main__":
    try:
        main()
    except pygame.error as exc:
        print("Pygame error:", exc)
        sys.exit(1)
