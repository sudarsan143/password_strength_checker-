
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Password Strength Lab — Ultra (Styled + BG) — FIXED
Fixes:
- Properly lower the background canvas behind widgets.
- Correct PIL image usage for Noise background (ImageTk.PhotoImage).
- NeonButton gradient respects theme (copy-safe LIGHT/DARK/NEON detection).
"""
import io
import math
import random
import re
import secrets
import string
import tkinter as tk
from tkinter import ttk, messagebox, filedialog

# Optional PNG export support & noise background
try:
    from PIL import Image, ImageDraw, ImageFont, ImageTk
    PIL_AVAILABLE = True
except Exception:
    PIL_AVAILABLE = False

APP_TITLE = "🛡️ Password Strength Lab — Ultra (Styled + BG)"
APP_WIDTH = 1000
APP_HEIGHT = 740

LIGHT = {
    "bg": "#f6f8fb",
    "panel": "#ffffff",
    "text": "#0f172a",
    "muted": "#475569",
    "accent": "#2563eb",
    "good": "#16a34a",
    "warn": "#f59e0b",
    "bad": "#ef4444",
    "border": "#e5e7eb",
    "chip_bg": "#eef2ff",
    "chip_fg": "#312e81",
    "glow1": "#93c5fd",
    "glow2": "#60a5fa"
}
DARK = {
    "bg": "#0b1220",
    "panel": "#111827",
    "text": "#e5e7eb",
    "muted": "#94a3b8",
    "accent": "#60a5fa",
    "good": "#22c55e",
    "warn": "#fbbf24",
    "bad": "#f87171",
    "border": "#1f2937",
    "chip_bg": "#1f2937",
    "chip_fg": "#e5e7eb",
    "glow1": "#1f6feb",
    "glow2": "#58a6ff"
}
NEON = {
    "bg": "#05060b",
    "panel": "#0b0f1a",
    "text": "#e6f6ff",
    "muted": "#83e6ff",
    "accent": "#00e5ff",
    "good": "#39ff14",
    "warn": "#ff9f1a",
    "bad": "#ff2d55",
    "border": "#17223a",
    "chip_bg": "#0b1220",
    "chip_fg": "#b9f2ff",
    "glow1": "#00e5ff",
    "glow2": "#39ff14"
}

COMMON_PATTERNS = [
    "password","letmein","welcome","admin","qwerty","iloveyou","abc123",
    "passw0rd","dragon","monkey","football","shadow","master","hello",
    "freedom","whatever","qazwsx","secret","111111","1234","12345",
    "123456","1234567","12345678","123456789"
]
COMMON_WORDS = {
    "summer","winter","autumn","spring","love","money","family","home",
    "cookie","chocolate","coffee","tiger","lion","purple","orange",
    "flower","computer","keyboard","music","guitar","mobile","cricket"
}
KEYBOARD_SEQS = ["qwerty","asdfgh","zxcvbn","1qaz","2wsx","3edc","qwe","asd","zxc"]

EASY_WORDS = [
    "able","ace","air","alpha","apple","arch","area","arrow","atom","audio","aunt","auto","baby","back","bake",
    "ball","band","bank","base","beam","bear","bee","bell","belt","best","bike","bird","blue","boat","body","bold",
    "book","boot","born","boss","bowl","box","boy","brave","brick","bright","brush","buck","buddy","bug","build",
    "bus","cabin","cable","cafe","cake","calm","camp","candy","car","card","care","carry","case","cash","castle",
    "cat","cell","chat","check","chess","chip","city","clean","clock","cloud","club","coach","coat","code","coin",
    "cold","cool","cook","copy","core","corn","cosmic","couch","crisp","cube","cup","cute","dad","daily","daisy",
    "dance","dash","data","dawn","day","deal","dear","deep","desk","dial","digi","dime","dirt","dock","dog","doll",
    "door","down","draft","dragon","draw","dream","dress","drift","drum","duck","eagle","early","earth","east","easy",
    "echo","edge","edit","egg","eight","elf","elm","end","enter","equal","ever","fair","fall","farm","fast","father",
    "fear","feed","field","film","final","find","fire","fish","five","flag","flame","flash","flat","fleet","flick",
    "flip","float","flower","fly","foam","focus","fog","food","foot","force","forest","form","fort","frame","fresh",
    "frog","front","frost","fruit","fuel","game","gate","gear","gem","giant","gift","girl","glass","glow","goal","gold",
    "golf","good","grain","grand","grape","graph","grass","green","grid","grill","grip","group","guard","guest","guide",
    "guitar","hair","hand","happy","harbor","hard","hat","hawk","head","heart","heat","heavy","hill","hip","honey","hope",
    "horse","hotel","house","ice","icon","idea","index","ink","iron","island","jack","jade","jazz","jeans","jet","job",
    "joy","juice","jump","jungle","junior","kayak","keen","keep","key","kid","king","kiss","kite","knee","knife","knock",
    "lab","lace","lake","lamp","laser","leaf","left","lemon","level","lid","light","lion","list","load","loft","logic",
    "long","look","loop","lotus","loud","lucky","lunch","magic","main","map","mask","match","meadow","meat","media",
    "melon","metal","meter","mild","milk","mint","minute","mist","mix","model","moon","moss","mouse","movie","music",
    "nail","name","navy","near","neon","nest","net","new","night","noble","north","note","nurse","oak","ocean","offer",
    "olive","omega","onion","open","opera","orange","orbit","order","owl","owner","pack","page","paint","pair","palm",
    "panda","paper","park","party","patch","pearl","pepper","pet","phone","photo","piano","pick","pink","pixel","plain",
    "plane","plant","plate","play","plot","plug","plus","poetry","point","polar","pool","pop","potato","power","press",
    "pretty","print","prize","proud","pump","pupil","puzzle","queen","quick","quiet","radio","rain","ranch","rapid","razor",
    "ready","red","relax","rice","river","road","robot","rock","rocket","room","rose","round","royal","rug","rule","run",
    "sad","safe","sail","salt","sand","scale","scan","scene","school","scout","screen","sea","seat","seed","seven","shade",
    "shadow","shape","share","sharp","sheep","shine","ship","shirt","shoe","shop","short","show","side","silver","simply",
    "six","skill","skin","sky","sleep","slide","slow","small","smart","smile","smoke","snake","snow","soap","soft","solar",
    "solid","sound","south","space","spice","spider","spike","spin","spoon","sport","square","stack","stage","stair","star",
    "start","steel","stick","stone","storm","story","stove","street","strong","studio","style","sugar","sun","sunny","super",
    "sweet","swift","table","taco","tiger","tile","time","tiny","tired","toast","today","together","token","tool","top",
    "torch","tower","track","train","tree","trend","trip","truck","true","trust","tube","tune","twin","unit","urban","user",
    "valley","value","vapor","velvet","venus","video","violet","voice","volt","vortex","wagon","walk","wall","water","wave",
    "wealth","wheat","wheel","white","wild","wind","window","winter","wire","wise","wolf","wood","world","yard","yellow",
    "yoga","young","zebra","zero","zone"
]

def interpolate_color(c1, c2, t):
    def hex_to_rgb(h): return (int(h[1:3],16), int(h[3:5],16), int(h[5:7],16))
    def rgb_to_hex(rgb): return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
    r1,g1,b1 = hex_to_rgb(c1); r2,g2,b2 = hex_to_rgb(c2)
    r = int(r1 + (r2 - r1) * t); g = int(g1 + (g2 - g1) * t); b = int(b1 + (b2 - b1) * t)
    return rgb_to_hex((r,g,b))

def gradient_color(score, pal):
    if score <= 33:
        t = score / 33.0; return interpolate_color(pal["bad"], pal["warn"], t)
    elif score <= 66:
        t = (score - 33) / 33.0; return interpolate_color(pal["warn"], "#eab308", t)
    else:
        t = (score - 66) / 34.0; return interpolate_color("#eab308", pal["good"], t)

def estimate_entropy_bits(pwd: str) -> float:
    if not pwd: return 0.0
    length = len(pwd)
    has_lower = any(c.islower() for c in pwd)
    has_upper = any(c.isupper() for c in pwd)
    has_digit = any(c.isdigit() for c in pwd)
    has_symbol = any(not c.isalnum() for c in pwd)
    charset = (26 if has_lower else 0) + (26 if has_upper else 0) + (10 if has_digit else 0) + (33 if has_symbol else 0)
    if charset == 0: return 0.0
    entropy = length * math.log2(charset)
    if re.search(r"(.)\1{2,}", pwd): entropy *= 0.88
    if re.search(r"(?i)abc|bcd|cde|def|ghi|jkl|mno|pqr|stu|vwx|xyz", pwd): entropy *= 0.90
    if re.search(r"012|123|234|345|456|567|678|789|890", pwd): entropy *= 0.88
    lower = pwd.lower()
    if any(p in lower for p in COMMON_PATTERNS): entropy *= 0.75
    if any(w in lower for w in COMMON_WORDS): entropy *= 0.90
    if any(k in lower for k in KEYBOARD_SEQS): entropy *= 0.85
    return max(0.0, entropy)

def crack_times(entropy_bits: float):
    if entropy_bits <= 0:
        return {"Online (10/s)":"—","Offline (1e9/s)":"—","GPU (1e12/s)":"—"}
    guesses = 2 ** entropy_bits
    def fmt(seconds):
        if seconds < 1: return f"{seconds*1000:.0f} ms"
        if seconds < 60: return f"{seconds:.1f} s"
        if seconds < 3600: return f"{seconds/60:.1f} min"
        if seconds < 86400: return f"{seconds/3600:.1f} h"
        if seconds < 31_557_600: return f"{seconds/86400:.1f} d"
        years = seconds / 31_557_600
        return f"{years:.1f} y" if years < 10_000 else "10k+ years"
    return {"Online (10/s)": fmt(guesses/10), "Offline (1e9/s)": fmt(guesses/1e9), "GPU (1e12/s)": fmt(guesses/1e12)}

def analyze_password(password: str):
    suggestions = {"Length": [], "Variety": [], "Patterns": [], "Hygiene": []}
    flags = []
    length = len(password)
    lower = password.lower()
    has_lower = any(c.islower() for c in password)
    has_upper = any(c.isupper() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_symbol = any(not c.isalnum() for c in password)

    if length < 8:
        suggestions["Length"].append(("High", "Use at least 8 characters.")); flags.append("Too short (<8)")
    elif length < 12:
        suggestions["Length"].append(("Medium", "Aim for 12+ characters."))

    if not has_lower: suggestions["Variety"].append(("Low","Add lowercase letters (a–z)."))
    if not has_upper: suggestions["Variety"].append(("Low","Add uppercase letters (A–Z)."))
    if not has_digit: suggestions["Variety"].append(("Low","Add digits (0–9)."))
    if not has_symbol: suggestions["Variety"].append(("Low","Add symbols (!@#$, etc.)."))

    if re.search(r"(.)\1{2,}", password): suggestions["Patterns"].append(("High","Avoid repeating the same character 3+ times.")); flags.append("Repeated chars")
    if any(seq in lower for seq in KEYBOARD_SEQS): suggestions["Patterns"].append(("High","Avoid keyboard sequences like 'qwerty'.")); flags.append("Keyboard sequence")
    if re.search(r"(?i)abc|bcd|cde|def|ghi|jkl|mno|pqr|stu|vwx|xyz", lower): suggestions["Patterns"].append(("Medium","Avoid alphabetical sequences like 'abc'."))
    if re.search(r"012|123|234|345|456|567|678|789|890", lower): suggestions["Patterns"].append(("Medium","Avoid numeric sequences like '123'."))
    if any(w in lower for w in COMMON_WORDS): suggestions["Patterns"].append(("Medium","Avoid dictionary words or add randomness."))
    if any(p in lower for p in COMMON_PATTERNS): suggestions["Patterns"].append(("High","Never use common passwords (e.g., 'password', '123456').")); flags.append("Common password")

    suggestions["Hygiene"].append(("Tip","Use a password manager & enable MFA."))

    entropy = estimate_entropy_bits(password)
    times = crack_times(entropy)

    score = 0
    if length >= 16: score += 40
    elif length >= 12: score += 30
    elif length >= 10: score += 20
    elif length >= 8: score += 10
    score += (5 if has_lower else 0) + (5 if has_upper else 0) + (5 if has_digit else 0) + (5 if has_symbol else 0)
    score += min(30, int(entropy / 3.5))
    if any(p in lower for p in COMMON_PATTERNS): score -= 15
    if any(w in lower for w in COMMON_WORDS): score -= 8
    if re.search(r"(.)\1{2,}", password): score -= 7
    score = max(0, min(100, score))

    if score < 25: rating = "Very Weak"
    elif score < 50: rating = "Weak"
    elif score < 70: rating = "Fair"
    elif score < 85: rating = "Good"
    else: rating = "Excellent"

    all_sug = []
    for cat, items in suggestions.items():
        for sev, text in items:
            all_sug.append((cat, sev, text))

    details = [
        f"Length: {length}",
        f"Lowercase: {'✓' if has_lower else '✗'} | Uppercase: {'✓' if has_upper else '✗'} | Digits: {'✓' if has_digit else '✗'} | Symbols: {'✓' if has_symbol else '✗'}",
        f"Estimated entropy: {entropy:.1f} bits",
        "Crack-time → " + " | ".join(f"{k}: {v}" for k, v in times.items()),
    ]

    return {
        "score": score, "rating": rating, "entropy": entropy, "times": times, "length": length,
        "details": details, "flags": flags, "suggestions": suggestions, "all_suggestions": all_sug,
        "classes": {"lower": has_lower, "upper": has_upper, "digit": has_digit, "symbol": has_symbol}
    }

# ---------- Background Layer ----------
class BackgroundCanvas(tk.Canvas):
    """Full-window background with selectable design. Uses pure Tkinter; Noise uses PIL if available."""
    def __init__(self, master, palette, style_name="Neon Grid"):
        super().__init__(master, highlightthickness=0, bd=0, bg=palette["bg"])
        self.pal = palette
        self.style_name = style_name
        self._img = None  # keep reference for PIL ImageTk
        self._pending = None
        self.bind("<Configure>", self._throttled_redraw)

    def set_style(self, name):
        self.style_name = name
        self._throttled_redraw()

    def update_palette(self, pal):
        self.pal = pal
        self.configure(bg=self.pal["bg"])
        self._throttled_redraw()

    def _throttled_redraw(self, *_):
        if self._pending is not None:
            self.after_cancel(self._pending)
        self._pending = self.after(60, self.redraw)

    def redraw(self):
        self._pending = None
        w = max(2, self.winfo_width())
        h = max(2, self.winfo_height())
        self.delete("all")
        name = (self.style_name or "Neon Grid").lower()
        try:
            if "mesh" in name:
                self._draw_mesh(w, h)
            elif "noise" in name:
                self._draw_noise(w, h)
            else:
                self._draw_neon_grid(w, h)
        except Exception:
            self._draw_neon_grid(w, h)

    def _draw_neon_grid(self, w, h):
        spacing = 36
        grid_color = "#132136" if (self.pal["bg"] == NEON["bg"]) else "#cfd7e7"
        # Vignette stripes
        for i in range(8):
            t = i / 7.0
            color = self._mix(self.pal["bg"], self.pal["glow1"], t*0.10 if self._is_dark() else t*0.05)
            self.create_rectangle(0, int(h*(i/8)), w, int(h*((i+1)/8)), fill=color, outline="")
        for x in range(0, w, spacing):
            self.create_line(x, 0, x, h, fill=grid_color)
        for y in range(0, h, spacing):
            self.create_line(0, y, w, y, fill=grid_color)
        rnd = random.Random(42 + w*7 + h*13)
        for gx in range(spacing*2, w-spacing*2, spacing*3):
            for gy in range(spacing*2, h-spacing*2, spacing*3):
                if rnd.random() < 0.25:
                    r = rnd.randint(3, 8)
                    c = self.pal["glow1"] if rnd.random() < 0.5 else self.pal["glow2"]
                    self.create_oval(gx-r, gy-r, gx+r, gy+r, fill=c, outline="", stipple="gray25")

    def _draw_mesh(self, w, h):
        rnd = random.Random(99)
        blobs = []
        for _ in range(5):
            cx = rnd.randint(int(w*0.1), int(w*0.9))
            cy = rnd.randint(int(h*0.1), int(h*0.9))
            radius = rnd.randint(int(min(w,h)*0.18), int(min(w,h)*0.32))
            color = rnd.choice([self.pal["glow1"], self.pal["glow2"], self.pal["accent"], self.pal["good"]])
            blobs.append((cx, cy, radius, color))
        for (cx, cy, R, col) in blobs:
            for i, stip in enumerate(["gray12","gray25","gray50","gray75"]):
                r = int(R * (1 - i*0.22))
                if r <= 0: continue
                self.create_oval(cx-r, cy-r, cx+r, cy+r, fill=col, outline="", stipple=stip)

    def _draw_noise(self, w, h):
        if PIL_AVAILABLE:
            nw, nh = max(64, w//8), max(64, h//8)
            img = Image.new("RGB", (nw, nh), self.pal["bg"])
            draw = ImageDraw.Draw(img)
            rnd = random.Random(7)
            for _ in range(nw*nh//3):
                x = rnd.randrange(nw); y = rnd.randrange(nh)
                col = rnd.choice([self.pal["glow1"], self.pal["glow2"], self.pal["accent"], self.pal["bg"]])
                draw.point((x, y), fill=col)
            img = img.resize((w, h), resample=Image.BILINEAR)
            self._img = ImageTk.PhotoImage(img)
            self.create_image(0, 0, anchor="nw", image=self._img)
            for i in range(6):
                t = i / 5.0
                color = self._mix(self.pal["bg"], "#000000", t*0.12 if self._is_dark() else t*0.06)
                self.create_rectangle(0, int(h*(i/6)), w, int(h*((i+1)/6)), fill=color, outline="")
        else:
            self._draw_neon_grid(w, h)
            rnd = random.Random(123)
            for _ in range((w*h)//2000):
                x = rnd.randrange(w); y = rnd.randrange(h)
                self.create_rectangle(x, y, x+1, y+1, outline="", fill=self.pal["glow2"])

    def _is_dark(self):
        bg = self.pal["bg"].lstrip("#")
        r,g,b = int(bg[0:2],16), int(bg[2:4],16), int(bg[4:6],16)
        lum = 0.2126*r + 0.7152*g + 0.0722*b
        return lum < 128

    def _mix(self, c1, c2, t):
        def h2r(h): return (int(h[1:3],16), int(h[3:5],16), int(h[5:7],16))
        def r2h(rgb): return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
        a=h2r(c1); b=h2r(c2)
        m=(int(a[0]+(b[0]-a[0])*t), int(a[1]+(b[1]-a[1])*t), int(a[2]+(b[2]-a[2])*t))
        return r2h(m)

# --------- Fancy Widgets ---------
class NeonButton(tk.Canvas):
    """Stylish neon/glass button with gradient, sheen and press state."""
    def __init__(self, master, text, command, palette, icon=None, width=150, height=44):
        super().__init__(master, width=width, height=height, highlightthickness=0, bd=0, bg=palette["bg"], cursor="hand2")
        self.text=text; self.icon=icon or ""; self.cmd=command; self.pal=palette
        self.w=width; self.h=height; self.hover=False; self.pressed=False
        self._sheen_x=-80; self._sheen_running=False
        self._draw()
        self.bind("<Enter>", self._on_enter); self.bind("<Leave>", self._on_leave)
        self.bind("<ButtonPress-1>", self._on_press); self.bind("<ButtonRelease-1>", self._on_release)

    def update_palette(self, palette):
        self.pal = palette
        self.configure(bg=self.pal["bg"])
        self._draw()

    def _on_enter(self, _): self.hover=True; self._start_sheen(); self._draw()
    def _on_leave(self, _): self.hover=False; self._stop_sheen(); self._draw()
    def _on_press(self, _): self.pressed=True; self._draw()
    def _on_release(self, _):
        was_pressed=self.pressed; self.pressed=False; self._draw()
        if was_pressed: self.after(10, self.cmd)

    def _start_sheen(self):
        if self._sheen_running: return
        self._sheen_running=True
        def animate():
            if not self._sheen_running: return
            self._sheen_x += 8
            if self._sheen_x > self.w+80: self._sheen_x=-120
            self._draw()
            self.after(25, animate)
        animate()

    def _stop_sheen(self):
        self._sheen_running=False
        self._sheen_x=-80

    def _draw(self):
        self.delete("all")
        r = self.h//2
        accent=self.pal["accent"]
        # outer ring
        self._round_rect(2,2,self.w-2,self.h-2,r-2, outline=accent, width=2)
        # gradient bands
        is_light = (self.pal["bg"] == LIGHT["bg"])
        top = "#ffffff" if is_light else "#101521"
        mid = self.pal["panel"]
        for i in range(8):
            t=i/7.0
            color=self._mix(top, mid, t)
            y1=3+i*(self.h-6)/8; y2=3+(i+1)*(self.h-6)/8
            self._round_rect(3,y1,self.w-3,y2,r-3, fill=color, outline="")
        # inner border
        self._round_rect(5,5,self.w-5,self.h-5,r-5, outline=self.pal["border"], width=1)
        # sheen
        if self.hover:
            x=self._sheen_x
            self.create_polygon(x-40,3, x,3, x+40,self.h-3, x-40,self.h-3, fill="#ffffff", outline="", stipple="gray25")
        dy=1 if self.pressed else 0
        label = (self.icon + "  " if self.icon else "") + self.text
        self.create_text(self.w//2, self.h//2+dy, text=label, fill=accent, font=("Segoe UI", 11, "bold"))

    def _round_rect(self,x1,y1,x2,y2,r, **kwargs):
        pts=[x1+r,y1, x2-r,y1, x2,y1, x2,y1+r, x2,y2-r, x2,y2, x2-r,y2, x1+r,y2, x1,y2, x1,y2-r, x1,y1+r, x1,y1]
        return self.create_polygon(pts, smooth=True, **kwargs)

    def _mix(self,c1,c2,t):
        def h2r(h): return (int(h[1:3],16),int(h[3:5],16),int(h[5:7],16))
        def r2h(rgb): return f"#{rgb[0]:02x}{rgb[1]:02x}{rgb[2]:02x}"
        a=h2r(c1); b=h2r(c2)
        m=(int(a[0]+(b[0]-a[0])*t), int(a[1]+(b[1]-a[1])*t), int(a[2]+(b[2]-a[2])*t))
        return r2h(m)

class StatChip(tk.Label):
    def __init__(self, master, text, palette):
        super().__init__(master, text=text, padx=10, pady=4, font=("Segoe UI", 10, "bold"))
        self.pal=palette; self.configure(bg=self.pal["chip_bg"], fg=self.pal["chip_fg"], borderwidth=0)

class Tag(tk.Label):
    def __init__(self, master, text, palette, level="bad"):
        super().__init__(master, text="⚠ " + text, padx=8, pady=3, font=("Segoe UI", 9, "bold"))
        color = palette["bad"] if level=="bad" else palette["warn"]
        self.configure(bg=color, fg="#0a0b0f")

class GradientMeter(ttk.Frame):
    def __init__(self, master, palette, width=640, height=26):
        super().__init__(master)
        self.palette = palette; self.width=width; self.height=height
        self.canvas = tk.Canvas(self, width=width, height=height, highlightthickness=0, bg=palette["panel"])
        self.canvas.pack(fill="x", expand=True)
        self._current = 0; self._target = 0; self.label="Very Weak"
        self._draw_base(); self.set_value(0, "Very Weak", animate=False)

    def _draw_base(self):
        self.canvas.delete("all")
        r = self.height//2
        self._rounded(1,1,self.width-1,self.height-1,r, fill=self.palette["border"])

    def _rounded(self,x1,y1,x2,y2,r,**kwargs):
        pts=[x1+r,y1,x2-r,y1,x2,y1,x2,y1+r,x2,y2-r,x2,y2,x2-r,y2,x1+r,y2,x1,y2,x1,y2-r,x1,y1+r,x1,y1]
        return self.canvas.create_polygon(pts, smooth=True, **kwargs)

    def set_value(self, score, label, animate=True):
        score=max(0,min(100,int(score))); self._target=score; self.label=label
        if not animate: self._current=score; self._render()
        else: self._tick()

    def _tick(self):
        if self._current==self._target: return
        step=2 if abs(self._target-self._current)>10 else 1
        self._current += step if self._current<self._target else -step
        self._render(); self.after(10, self._tick)

    def _render(self):
        self.canvas.delete("meter"); self.canvas.delete("label")
        r=self.height//2; fill_w=int((self.width-2)*(self._current/100.0))
        color=gradient_color(self._current, self.palette)
        if fill_w>0:
            self.canvas.create_polygon(
                [1+r,1, 1+fill_w,1, 1+fill_w,self.height-1, 1+r,self.height-1, 1,self.height-1, 1,1+r, 1,1],
                smooth=True, fill=color, width=0, tags="meter"
            )
        self.canvas.create_text(self.width//2, self.height//2, text=f"{self.label} • {self._current}%", fill=self.palette["panel"], font=("Segoe UI", 10, "bold"), tags="label")

# --------- Generator Dialog ---------
class GeneratorDialog(tk.Toplevel):
    def __init__(self, master, palette, callback_on_ok):
        super().__init__(master)
        self.title("Generate Password / Passphrase")
        self.resizable(False, False); self.callback=callback_on_ok; self.pal=palette
        self.configure(bg=palette["panel"]); self.grab_set()
        nb=ttk.Notebook(self); nb.pack(fill="both", expand=True, padx=8, pady=8)

        frm_char=ttk.Frame(nb, padding=12); nb.add(frm_char, text="Characters")
        self.length=tk.IntVar(value=16); self.use_lower=tk.BooleanVar(value=True)
        self.use_upper=tk.BooleanVar(value=True); self.use_digits=tk.BooleanVar(value=True); self.use_symbols=tk.BooleanVar(value=True)
        ttk.Label(frm_char, text="Length").grid(row=0, column=0, sticky="w")
        s=ttk.Scale(frm_char, from_=8, to=64, orient="horizontal", variable=self.length)
        s.grid(row=0, column=1, sticky="ew", padx=8); frm_char.columnconfigure(1, weight=1)
        self.len_lbl=ttk.Label(frm_char, text="16"); self.len_lbl.grid(row=0, column=2, sticky="e")
        self.length.trace_add("write", lambda *_: self.len_lbl.config(text=str(int(self.length.get()))))
        opts=ttk.Frame(frm_char); opts.grid(row=1, column=0, columnspan=3, sticky="ew", pady=(8,0))
        for i,(txt,var) in enumerate([("Lowercase (a–z)",self.use_lower),("Uppercase (A–Z)",self.use_upper),("Digits (0–9)",self.use_digits),("Symbols (!@#$…)",self.use_symbols)]):
            ttk.Checkbutton(opts, text=txt, variable=var).grid(row=0, column=i, padx=6, sticky="w")

        frm_words=ttk.Frame(nb, padding=12); nb.add(frm_words, text="Passphrase")
        self.pp_count=tk.IntVar(value=5); self.pp_sep=tk.StringVar(value="-")
        self.pp_cap=tk.BooleanVar(value=False); self.pp_number=tk.BooleanVar(value=True); self.pp_symbol=tk.BooleanVar(value=False)
        ttk.Label(frm_words, text="Words").grid(row=0, column=0, sticky="w")
        sw=ttk.Scale(frm_words, from_=3, to=10, orient="horizontal", variable=self.pp_count)
        sw.grid(row=0, column=1, sticky="ew", padx=8); frm_words.columnconfigure(1, weight=1)
        self.pp_count_lbl=ttk.Label(frm_words, text="5"); self.pp_count_lbl.grid(row=0, column=2, sticky="e")
        self.pp_count.trace_add("write", lambda *_: self.pp_count_lbl.config(text=str(int(self.pp_count.get()))))
        ttk.Label(frm_words, text="Separator").grid(row=1, column=0, sticky="w")
        ttk.Combobox(frm_words, textvariable=self.pp_sep, values=["-"," ",".","_"], width=6, state="readonly").grid(row=1, column=1, sticky="w", padx=8)
        ttk.Checkbutton(frm_words, text="Capitalize Each Word", variable=self.pp_cap).grid(row=2, column=0, sticky="w", pady=6)
        ttk.Checkbutton(frm_words, text="Append Random Number", variable=self.pp_number).grid(row=2, column=1, sticky="w", pady=6)
        ttk.Checkbutton(frm_words, text="Append Random Symbol", variable=self.pp_symbol).grid(row=2, column=2, sticky="w", pady=6)

        btns=ttk.Frame(self); btns.pack(fill="x", padx=8, pady=(0,8))
        ttk.Button(btns, text="Cancel", command=self.destroy).pack(side="right", padx=6)
        ttk.Button(btns, text="Generate", command=lambda: self._ok(nb.index(nb.select()))).pack(side="right")

    def _ok(self, idx):
        if idx==0: self._ok_chars()
        else: self._ok_passphrase()

    def _ok_chars(self):
        pools=[]; picks=[]
        length=int(self.length.get())
        import string as S
        if self.use_lower.get(): pools.append(S.ascii_lowercase)
        if self.use_upper.get(): pools.append(S.ascii_uppercase)
        if self.use_digits.get(): pools.append(S.digits)
        if self.use_symbols.get(): pools.append("!@#$%^&*()-_=+[]{}|;:,.<>?/\\")
        if not pools:
            messagebox.showwarning("Select at least one set","Please select at least one character set."); return
        if length < len(pools):
            messagebox.showwarning("Length too short", f"Length must be at least {len(pools)}."); return
        for pool in pools: picks.append(secrets.choice(pool))
        allchars="".join(pools)
        while len(picks)<length: picks.append(secrets.choice(allchars))
        secrets.SystemRandom().shuffle(picks)
        self.callback("".join(picks)); self.destroy()

    def _ok_passphrase(self):
        count=int(self.pp_count.get()); sep=self.pp_sep.get()
        words=[secrets.choice(EASY_WORDS) for _ in range(count)]
        if self.pp_cap.get(): words=[w.capitalize() for w in words]
        phrase=sep.join(words)
        if self.pp_number.get(): phrase+=str(secrets.randbelow(100))
        if self.pp_symbol.get(): phrase+=secrets.choice("!@#$%^&*")
        self.callback(phrase); self.destroy()

# --------- Main App ---------
class App(ttk.Frame):
    def __init__(self, root):
        super().__init__(root)
        self.root=root
        self.theme=tk.StringVar(value="Neon")
        self.pal=NEON.copy()
        self.compact=tk.BooleanVar(value=False)
        self.password=tk.StringVar(value="")
        self.autocheck=tk.BooleanVar(value=True)
        self.bg_style=tk.StringVar(value="Neon Grid")
        self.last={}

        self._apply_style()
        self._build_ui()
        self._bind_events()

    def _apply_style(self):
        self.root.title(APP_TITLE)
        self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
        self.root.minsize(820, 640)
        style=ttk.Style(self.root); style.theme_use("clam")

    def _apply_palette(self):
        self.bg.update_palette(self.pal)
        self.header.configure(bg=self.pal["bg"]); self.subheader.configure(bg=self.pal["bg"], fg=self.pal["muted"])
        for panel in (self.left_card, self.right_card):
            panel.configure(bg=self.pal["panel"], highlightbackground=self.pal["border"])
        self.meter.canvas.configure(bg=self.pal["panel"])
        self.btn_pdf.update_palette(self.pal); self.btn_png.update_palette(self.pal)
        self._refresh_text_colors()
        self._update_after_analysis()

    def _set_theme(self, name):
        self.theme.set(name)
        self.pal = {"Light":LIGHT,"Dark":DARK,"Neon":NEON}.get(name, NEON).copy()
        self._apply_palette()

    def _set_bg_style(self, *_):
        self.bg.set_style(self.bg_style.get())

    def _build_ui(self):
        # Background layer
        self.bg = BackgroundCanvas(self.root, self.pal, style_name=self.bg_style.get())
        self.bg.place(x=0, y=0, relwidth=1, relheight=1)
        # Lower the widget itself (Canvas overrides .lower for items, so use tk.call)
        try:
            self.bg.tk.call('lower', self.bg._w)
        except Exception:
            pass

        # Header
        self.header = tk.Label(self.root, text=APP_TITLE, font=("Segoe UI", 20, "bold"), fg=self.pal["text"], bg=self.pal["bg"])
        self.header.pack(pady=(10,0))
        self.subheader = tk.Label(self.root, text="Analyze passwords with entropy, crack-time and smart guidance.", font=("Segoe UI", 10), fg=self.pal["muted"], bg=self.pal["bg"])
        self.subheader.pack(pady=(2,10))

        # Controls
        controls = ttk.Frame(self.root, padding=(12, 6, 12, 4)); controls.pack(fill="x")
        ttk.Label(controls, text="Password").pack(side="left")
        self.entry = ttk.Entry(controls, textvariable=self.password, width=36, show="•", font=("Consolas", 12))
        self.entry.pack(side="left", padx=(8,6))
        ttk.Button(controls, text="Show", command=self._toggle_show).pack(side="left", padx=(0,8))
        ttk.Button(controls, text="Generate…", command=self._open_generator).pack(side="left")

        ttk.Separator(controls, orient="vertical").pack(side="left", fill="y", padx=12)
        ttk.Checkbutton(controls, text="Auto-check", variable=self.autocheck).pack(side="left")

        ttk.Separator(controls, orient="vertical").pack(side="left", fill="y", padx=12)
        ttk.Label(controls, text="Theme:").pack(side="left")
        self.theme_combo = ttk.Combobox(controls, values=["Light","Dark","Neon"], textvariable=self.theme, width=8, state="readonly")
        self.theme_combo.bind("<<ComboboxSelected>>", lambda e: self._set_theme(self.theme.get()))
        self.theme_combo.pack(side="left")

        ttk.Separator(controls, orient="vertical").pack(side="left", fill="y", padx=12)
        ttk.Label(controls, text="Background:").pack(side="left")
        self.bg_combo = ttk.Combobox(controls, values=["Neon Grid","Mesh Gradient","Noise"], textvariable=self.bg_style, width=12, state="readonly")
        self.bg_combo.bind("<<ComboboxSelected>>", self._set_bg_style)
        self.bg_combo.pack(side="left")

        ttk.Separator(controls, orient="vertical").pack(side="left", fill="y", padx=12)
        ttk.Checkbutton(controls, text="Compact layout", variable=self.compact, command=self._toggle_compact).pack(side="left")

        # Meter & buttons
        meter_wrap = ttk.Frame(self.root, padding=(12,6,12,6)); meter_wrap.pack(fill="x")
        self.meter = GradientMeter(meter_wrap, self.pal, width=720, height=28); self.meter.pack(side="left", padx=(0,12))
        btn_wrap = ttk.Frame(meter_wrap); btn_wrap.pack(side="left")
        self.btn_pdf = NeonButton(btn_wrap, "Export PDF", self._export_pdf, self.pal, icon="📄", width=140, height=42); self.btn_pdf.pack(side="left", padx=6)
        self.btn_png = NeonButton(btn_wrap, "Export PNG", self._export_png, self.pal, icon="🖼️", width=140, height=42); self.btn_png.pack(side="left", padx=6)

        # Body cards
        body=ttk.Frame(self.root, padding=12); body.pack(fill="both", expand=True)
        self.left_card = tk.Frame(body, bg=self.pal["panel"], highlightthickness=1, highlightbackground=self.pal["border"])
        self.right_card = tk.Frame(body, bg=self.pal["panel"], highlightthickness=1, highlightbackground=self.pal["border"])
        self.left_card.pack(side="left", fill="both", expand=True, padx=(0,6))
        self.right_card.pack(side="left", fill="both", expand=True, padx=(6,0))

        # Left dashboard
        dash = ttk.Frame(self.left_card, padding=12); dash.pack(fill="both", expand=True)
        self.rank_lbl = tk.Label(dash, text="Strength: —", font=("Segoe UI", 16, "bold"), fg=self.pal["accent"], bg=self.pal["panel"])
        self.rank_lbl.pack(anchor="w", pady=(0,8))
        stat_row = ttk.Frame(dash); stat_row.pack(fill="x", pady=(0,8))
        self.chip_len = StatChip(stat_row, "Len: —", self.pal); self.chip_len.pack(side="left", padx=4)
        self.chip_entropy = StatChip(stat_row, "Entropy: —", self.pal); self.chip_entropy.pack(side="left", padx=4)
        self.chip_classes = StatChip(stat_row, "aA0! —", self.pal); self.chip_classes.pack(side="left", padx=4)

        ttk.Label(dash, text="Details", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(6,2))
        self.details_txt = tk.Text(dash, height=10, wrap="word", relief="flat", borderwidth=0)
        self.details_txt.pack(fill="both", expand=True); self.details_txt.configure(state="disabled")

        ttk.Label(dash, text="Risk flags", font=("Segoe UI", 10, "bold")).pack(anchor="w", pady=(8,2))
        self.flags_wrap = ttk.Frame(dash); self.flags_wrap.pack(fill="x")

        # Right recommendations with tabs
        rec = ttk.Frame(self.right_card, padding=12); rec.pack(fill="both", expand=True)
        self.nb = ttk.Notebook(rec); self.nb.pack(fill="both", expand=True)
        self.tab_all = self._make_tab(self.nb, "All")
        self.tab_len = self._make_tab(self.nb, "Length")
        self.tab_var = self._make_tab(self.nb, "Variety")
        self.tab_pat = self._make_tab(self.nb, "Patterns")
        self.tab_hyg = self._make_tab(self.nb, "Hygiene")

        # Footer hint
        foot = ttk.Frame(self.root, padding=(12,0,12,12)); foot.pack(fill="x")
        self.hint = tk.Label(foot, text="Hint: long + random beats clever. Use passphrases for usability.", fg=self.pal["muted"], bg=self.pal["bg"])
        self.hint.pack(anchor="w")

        self._apply_palette()
        self._refresh_text_colors()
        self._bind_events()
        self._analyze_now()

    def _make_tab(self, nb, name):
        frame = ttk.Frame(nb, padding=6); nb.add(frame, text=name)
        tv = tk.Text(frame, height=18, wrap="word", relief="flat", borderwidth=0)
        tv.pack(fill="both", expand=True); tv.configure(state="disabled")
        setattr(self, f"tv_{name.lower()}", tv); return frame

    def _bind_events(self):
        self.entry.bind("<KeyRelease>", self._maybe_auto)
        self.entry.bind("<Return>", self._analyze_now)
        self.root.bind("<Configure>", lambda e: self.bg._throttled_redraw())

    def _toggle_show(self):
        showing = self.entry.cget("show") == ""
        self.entry.configure(show="•" if showing else "")
        for child in self.entry.master.winfo_children():
            if isinstance(child, ttk.Button) and child.cget("text") in ("Show","Hide"):
                child.configure(text="Hide" if not showing else "Show")

    def _open_generator(self):
        GeneratorDialog(self.root, self.pal, self._set_generated)

    def _set_generated(self, pwd):
        self.password.set(pwd); self._analyze_now()

    def _maybe_auto(self, *_):
        if self.autocheck.get(): self._analyze_now()

    def _toggle_compact(self):
        self.left_card.pack_forget(); self.right_card.pack_forget()
        if self.compact.get():
            self.root.geometry("480x860")
            self.left_card.pack(side="top", fill="both", expand=True, padx=0, pady=(0,6))
            self.right_card.pack(side="top", fill="both", expand=True, padx=0)
        else:
            self.root.geometry(f"{APP_WIDTH}x{APP_HEIGHT}")
            self.left_card.pack(side="left", fill="both", expand=True, padx=(0,6))
            self.right_card.pack(side="left", fill="both", expand=True, padx=(6,0))

    def _refresh_text_colors(self):
        self.details_txt.configure(bg=self.pal["panel"], fg=self.pal["text"], insertbackground=self.pal["text"])
        for name in ["all","length","variety","patterns","hygiene"]:
            tv = getattr(self, f"tv_{name}")
            tv.configure(bg=self.pal["panel"], fg=self.pal["text"], insertbackground=self.pal["text"])

    def _update_after_analysis(self):
        if not hasattr(self, "meter") or not hasattr(self, "rank_lbl"): return
        if not getattr(self, "last", None): return
        self.meter.palette = self.pal; self.meter.set_value(self.last["score"], self.last["rating"], animate=False)
        score = self.last["score"]
        fg = self.pal["good"] if score>=85 else (self.pal["accent"] if score>=70 else ("#eab308" if score>=50 else self.pal["warn"] if score>=25 else self.pal["bad"]))
        self.rank_lbl.configure(fg=fg, bg=self.pal["panel"])
        self._update_chips(self.last)
        for w in self.flags_wrap.winfo_children(): w.destroy()
        for f in self.last["flags"][:6]: Tag(self.flags_wrap, f, self.pal, level="bad").pack(side="left", padx=3, pady=3)
        self._fill_tabs(self.last)
        self._refresh_text_colors()

    def _update_chips(self, res):
        self.chip_len.configure(text=f"Len: {res['length']}", bg=self.pal["chip_bg"], fg=self.pal["chip_fg"])
        self.chip_entropy.configure(text=f"Entropy: {res['entropy']:.1f} bits", bg=self.pal["chip_bg"], fg=self.pal["chip_fg"])
        c = res["classes"]; classes_txt = f"a:{'✓' if c['lower'] else '✗'} A:{'✓' if c['upper'] else '✗'} 0:{'✓' if c['digit'] else '✗'} !:{'✓' if c['symbol'] else '✗'}"
        self.chip_classes.configure(text=classes_txt, bg=self.pal["chip_bg"], fg=self.pal["chip_fg"])

    def _analyze_now(self, *_):
        pwd = self.password.get()
        res = analyze_password(pwd); self.last = res
        self.meter.palette = self.pal; self.meter.set_value(res["score"], res["rating"], animate=True)
        score = res["score"]
        fg = self.pal["good"] if score>=85 else (self.pal["accent"] if score>=70 else ("#eab308" if score>=50 else self.pal["warn"] if score>=25 else self.pal["bad"]))
        self.rank_lbl.configure(text=f"Strength: {res['rating']} ({score}%)", fg=fg, bg=self.pal["panel"])
        self._update_chips(res)
        self._set_text(self.details_txt, ["• "+d for d in res["details"]])
        for w in self.flags_wrap.winfo_children(): w.destroy()
        for f in res["flags"][:6]: Tag(self.flags_wrap, f, self.pal, level="bad").pack(side="left", padx=3, pady=3)
        self._fill_tabs(res)

    def _fill_tabs(self, res):
        lines = [self._fmt(cat, sev, text) for cat,sev,text in res["all_suggestions"]] or ["Looks strong. Store it in a password manager."]
        self._set_text(self.tv_all, lines)
        for cat, tv in [("Length", self.tv_length), ("Variety", self.tv_variety), ("Patterns", self.tv_patterns), ("Hygiene", self.tv_hygiene)]:
            items = res["suggestions"][cat]
            lines = [self._fmt(cat, sev, text) for sev,text in items] or ["No issues found in this category."]
            self._set_text(tv, lines)

    def _fmt(self, cat, sev, text):
        icon = {"Length":"📏", "Variety":"🎛️", "Patterns":"🧩", "Hygiene":"🧼"}.get(cat, "💡")
        sev_tag = {"High":"🔴 High", "Medium":"🟠 Medium", "Low":"🟡 Low", "Tip":"🟢 Tip"}.get(sev, "💡")
        return f"{icon}  {text}   [{sev_tag} • {cat}]"

    def _set_text(self, widget, lines):
        widget.configure(state="normal"); widget.delete("1.0","end"); widget.insert("end","\n\n".join(lines)); widget.configure(state="disabled")
        self._refresh_text_colors()

    # -------- Export --------
    def _export_pdf(self):
        if not self.last:
            messagebox.showinfo("Nothing to export","Analyze a password first."); return
        path = filedialog.asksaveasfilename(defaultextension=".pdf", filetypes=[("PDF","*.pdf")], title="Save PDF summary")
        if not path: return
        try:
            pdf = self._build_pdf(self.last); open(path,"wb").write(pdf)
            messagebox.showinfo("Saved", f"PDF saved:\n{path}")
        except Exception as e:
            messagebox.showerror("Export failed", f"{e}")

    def _export_png(self):
        if not self.last:
            messagebox.showinfo("Nothing to export","Analyze a password first."); return
        if not PIL_AVAILABLE:
            messagebox.showwarning("PNG export unavailable", "Install Pillow to export PNG, or use PDF export."); return
        path = filedialog.asksaveasfilename(defaultextension=".png", filetypes=[("PNG","*.png")], title="Save PNG summary")
        if not path: return
        try:
            img = self._build_png(self.last, width=1000, height=560); img.save(path,"PNG")
            messagebox.showinfo("Saved", f"PNG saved:\n{path}")
        except Exception as e:
            messagebox.showerror("Export failed", f"{e}")

    def _escape_pdf(self, s):
        return s.replace("\\","\\\\").replace("(","\\(").replace(")","\\)")

    def _build_pdf(self, res):
        W,H=612,792; margin=48; y=H-margin
        def T(x,y,txt,size=12): return f"BT /F1 {size} Tf {x} {y} Td ({self._escape_pdf(txt)}) Tj ET\n"
        lines=[]; lines.append("q\n")
        lines.append(T(margin, y-36, "Password Analysis Summary", 20))
        lines.append(T(margin, y-60, f"Strength: {res['rating']} ({res['score']}%)", 14))
        bar_w=420; bar_h=14; bar_x=margin; bar_y=y-84
        color = gradient_color(res["score"], self.pal)
        def rgb(h): return int(h[1:3],16)/255.0, int(h[3:5],16)/255.0, int(h[5:7],16)/255.0
        r,g,b = rgb(color)
        lines.append(f"{0.85} {0.85} {0.85} rg {bar_x} {bar_y} {bar_w} {bar_h} re f\n")
        fill_w=int(bar_w*(res["score"]/100.0))
        lines.append(f"{r:.3f} {g:.3f} {b:.3f} rg {bar_x} {bar_y} {fill_w} {bar_h} re f\n")
        y_stats=bar_y-18
        lines.append(T(margin, y_stats, f"Length: {res['length']}"))
        lines.append(T(margin, y_stats-16, f"Entropy: {res['entropy']:.1f} bits"))
        times=res["times"]
        lines.append(T(margin, y_stats-32, f"Crack → Online {times['Online (10/s)']}, Offline {times['Offline (1e9/s)']}, GPU {times['GPU (1e12/s)']}"))
        y_detail=y_stats-60; lines.append(T(margin, y_detail, "Analysis:", 14)); y_detail-=18
        for d in res["details"][:8]: lines.append(T(margin+12, y_detail, "• "+d)); y_detail-=14
        y_flag=y_detail-12; lines.append(T(margin, y_flag, "Flags:", 14)); y_flag-=18
        if res["flags"]:
            for f in res["flags"][:6]: lines.append(T(margin+12, y_flag, "⚠ "+f)); y_flag-=14
        else:
            lines.append(T(margin+12, y_flag, "None")); y_flag-=14
        y_rec=y_flag-12; lines.append(T(margin, y_rec, "Recommendations:", 14)); y_rec-=18
        for (cat,sev,text) in res["all_suggestions"][:10]:
            lines.append(T(margin+12, y_rec, f"• {text} [{sev} • {cat}]")); y_rec-=14
        lines.append("Q\n")
        content="".join(lines).encode("latin-1","ignore")
        xref=[]; objs=[]
        def add_obj(b):
            pos=sum(len(o) for o in objs)+len(b"%PDF-1.4\n"); xref.append(pos); objs.append(b)
        add_obj(b"1 0 obj\n<< /Type /Font /Subtype /Type1 /Name /F1 /BaseFont /Helvetica >>\nendobj\n")
        add_obj(b"2 0 obj\n<< /Length "+str(len(content)).encode()+b" >>\nstream\n"+content+b"\nendstream\nendobj\n")
        add_obj(b"3 0 obj\n<< /Type /Page /Parent 4 0 R /MediaBox [0 0 612 792] /Resources << /Font << /F1 1 0 R >> >> /Contents 2 0 R >>\nendobj\n")
        add_obj(b"4 0 obj\n<< /Type /Pages /Kids [3 0 R] /Count 1 >>\nendobj\n")
        add_obj(b"5 0 obj\n<< /Type /Catalog /Pages 4 0 R >>\nendobj\n")
        out=io.BytesIO(); out.write(b"%PDF-1.4\n"); [out.write(o) for o in objs]
        xref_start=out.tell(); out.write(b"xref\n0 "+str(len(xref)+1).encode()+b"\n")
        out.write(b"0000000000 65535 f \n")
        for pos in xref: out.write(f"{pos:010d} 00000 n \n".encode())
        out.write(b"trailer\n<< /Size "+str(len(xref)+1).encode()+b" /Root 5 0 R >>\nstartxref\n")
        out.write(str(xref_start).encode()+b"\n%%EOF")
        return out.getvalue()

    def _build_png(self, res, width=1000, height=560):
        img = Image.new("RGB", (width, height), self.pal["bg"])
        d = ImageDraw.Draw(img)
        def F(sz):
            try: return ImageFont.truetype("arial.ttf", sz)
            except: return ImageFont.load_default()
        title=F(28); h2=F(18); body=F(14)
        pad=18; panel=[pad,pad,width-pad,height-pad]
        d.rounded_rectangle(panel, radius=18, fill=self.pal["panel"])
        y=pad+14
        d.text((pad+18,y), "Password Analysis Summary", font=title, fill=self.pal["text"]); y+=42
        bar_x=pad+18; bar_w=width-(pad*2+36); bar_h=18; bar_y=y+10
        d.rounded_rectangle([bar_x,bar_y,bar_x+bar_w,bar_y+bar_h], radius=9, fill=self.pal["border"])
        fill_w=int(bar_w*(res["score"]/100.0)); color=gradient_color(res["score"], self.pal)
        d.rounded_rectangle([bar_x,bar_y,bar_x+fill_w,bar_y+bar_h], radius=9, fill=color)
        d.text((bar_x,y), f"Strength: {res['rating']} ({res['score']}%)", font=h2, fill=self.pal["accent"]); y=bar_y+bar_h+24
        d.text((bar_x,y), f"Length: {res['length']}", font=body, fill=self.pal["text"]); y+=20
        d.text((bar_x,y), f"Entropy: {res['entropy']:.1f} bits", font=body, fill=self.pal["text"]); y+=20
        t=res["times"]; d.text((bar_x,y), f"Crack → Online {t['Online (10/s)']}, Offline {t['Offline (1e9/s)']}, GPU {t['GPU (1e12/s)']}", font=body, fill=self.pal["text"]); y+=28
        col_w=(bar_w-16)//2; left=bar_x; right=bar_x+col_w+16
        d.text((left,y), "Analysis", font=h2, fill=self.pal["text"]); d.text((right,y), "Recommendations", font=h2, fill=self.pal["text"]); y+=24
        yy=y
        for line in res["details"][:10]: d.text((left,yy), "• "+line, font=body, fill=self.pal["text"]); yy+=20
        yy2=y
        for (cat,sev,txt) in res["all_suggestions"][:10]:
            d.text((right,yy2), f"• {txt} [{sev} • {cat}]", font=body, fill=self.pal["text"]); yy2+=20
        return img

def main():
    root=tk.Tk()
    app=App(root)
    app.pack(fill="both", expand=True)
    root.mainloop()

if __name__ == "__main__":
    main()
