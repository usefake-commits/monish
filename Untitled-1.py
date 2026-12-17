"""100 WAYS TO SAY SORRY
A rotating apology wheel animation made with Python + Tkinter.
Run in VS Code: python apology_wheel.py
"""

import math
import random
import tkinter as tk
from tkinter import font as tkfont

# -------------------- SETTINGS --------------------
TICK = 16
R0 = 182
RMAX = 302
SERIF = "Georgia"
SANS = "Helvetica"

BG_TOP = (7, 9, 27)
BG_BOT = (43, 19, 48)
BGC = (15, 13, 33)
CREAM = (255, 242, 224)
GOLD = (219, 176, 102)
FLASH = (255, 247, 235)

STOPS = [
    (107, 133, 250),   # indigo
    (173, 122, 245),   # violet
    (245, 117, 173),   # rose
    (255, 158, 115),   # coral
    (255, 209, 117),   # gold
]

PHRASES = [
    "I'm so sorry", "I was wrong", "Please forgive me",
    "I take full responsibility", "That was my mistake",
    "I should have listened", "I owe you an apology",
    "I didn't mean to hurt you", "I'm sorry I let you down",
    "I messed up", "I'm truly sorry", "I regret my words",
    "I was selfish", "I should have been there",
    "I'm sorry for yelling", "I'm sorry I wasn't honest",
    "I was not thinking of you", "I handled it badly",
    "I'm ashamed of how I acted", "You deserved better",
    "I'm sorry I broke my promise", "I'm sorry I forgot",
    "I put my pride first", "I'm sorry I didn't call",
    "I was unfair to you", "I judged too quickly",
    "I'm sorry I dismissed you", "I should have trusted you",
    "I'm sorry I interrupted", "I wasn't fair",
    "I made it about me", "I'm sorry I was distant",
    "I'm sorry I was late again", "I ignored what you needed",
    "I let my temper win", "I said things I didn't mean",
    "I'm sorry I made you worry", "I didn't see your side",
    "I should have asked first", "I'm sorry I stayed silent",
    "I took you for granted", "I'm sorry I was careless",
    "My words were unkind", "I'm sorry for the silence",
    "I was too proud to say it", "I'm sorry I wasn't listening",
    "I hurt someone I love", "I'm sorry I broke your trust",
    "I should have said it sooner", "I'm sorry it took so long",
    "I'm sorry I made excuses", "No excuses, just sorry",
    "I want to make it right", "Let me make it up to you",
    "I'm here to listen now", "I'll do better, I promise",
    "I'll be more patient", "I'm learning from this",
    "Tell me how to fix it", "I miss you, and I'm sorry",
    "You matter more than winning", "I can't lose you over this",
    "I'm sorry for the hurt", "I'm sorry for the tears",
    "I wish I could undo it", "I'd take it back if I could",
    "I'm sorry for my harsh words", "I was scared and lashed out",
    "I let stress speak for me", "I'm sorry I wasn't kind",
    "You didn't deserve that", "It was never your fault",
    "I'm sorry I blamed you", "I'm sorry I compared us",
    "I'm sorry I overreacted", "I misunderstood you",
    "I wasn't there for you", "I should have shown up",
    "I'm sorry I missed it", "I forgot what mattered",
    "I was busy, not present", "I took it out on you",
    "I'm sorry for the bad timing", "I made you feel small",
    "I'm sorry I wasn't gentle", "I'm sorry I held a grudge",
    "I let it go on too long", "I should have spoken first",
    "I'm sorry I lied", "I'm sorry I hid the truth",
    "You can trust me again", "Give me another chance",
    "I'm ready to talk", "I'm sorry, and I mean it",
    "I'm sorry from my heart", "Forgive me when you can",
    "I'm grateful for you", "I love you, and I'm sorry",
    "Can we start over?", "I'm sorry. Always",
]

N = len(PHRASES)
assert N == 100, f"Expected 100 phrases, found {N}"


def clamp(v):
    return max(0.0, min(1.0, v))


def mix(a, b, k):
    return tuple(int(x + (y - x) * k) for x, y in zip(a, b))


def hx(rgb):
    return "#%02x%02x%02x" % tuple(
        int(max(0, min(255, v))) for v in rgb
    )


def palette(k):
    k = clamp(k) * (len(STOPS) - 1)
    i = min(int(k), len(STOPS) - 2)
    return mix(STOPS[i], STOPS[i + 1], k - i)


root = tk.Tk()
root.title("100 Ways to Say Sorry")
root.geometry("760x760")
root.configure(bg=hx(BG_TOP))
root.resizable(False, False)

canvas = tk.Canvas(
    root, width=760, height=760,
    bg=hx(BG_TOP), highlightthickness=0
)
canvas.pack()

# Use a centred coordinate system for the wheel.
CX, CY = 380, 380
rng = random.Random(7)

# Background gradient.
BANDS = 100
for i in range(BANDS):
    y0 = i * 760 / BANDS
    color = mix(BG_TOP, BG_BOT, (i / (BANDS - 1)) ** 2.4)
    canvas.create_rectangle(
        0, y0, 760, y0 + 8,
        fill=hx(color), outline=""
    )

# Stars.
stars = []
for _ in range(110):
    x, y = rng.uniform(0, 760), rng.uniform(0, 760)
    brightness = rng.uniform(0.15, 0.55)
    size = rng.choice((1, 1, 1, 2))
    sid = canvas.create_oval(
        x-size, y-size, x+size, y+size,
        fill=hx(mix(BG_TOP, CREAM, brightness)), outline=""
    )
    stars.append((sid, brightness))

# Subtle rings.
for radius, strength in ((R0 - 14, 0.35), (R0 - 19, 0.12)):
    canvas.create_oval(
        CX-radius, CY-radius, CX+radius, CY+radius,
        outline=hx(mix(BG_TOP, GOLD, strength)), width=1
    )

# Font sizing so the longest phrase fits around the outside.
max_width = RMAX - R0
font_size = 8
while font_size > 5:
    test_font = tkfont.Font(family=SANS, size=font_size)
    if max(test_font.measure(p) for p in PHRASES) <= max_width:
        break
    font_size -= 1

spokes = []
for i, phrase_text in enumerate(PHRASES):
    theta = math.pi / 2 - 2 * math.pi * i / N
    item = canvas.create_text(
        CX, CY, text=phrase_text,
        font=(SANS, font_size),
        fill=hx(BGC), anchor="w"
    )
    spokes.append({
        "id": item,
        "theta": theta,
        "color": palette(i / (N - 1)),
        "born": None,
    })

# Centre typography.
title = canvas.create_text(
    CX, CY-72, text="100 WAYS TO SAY",
    font=(SANS, 9, "bold"), fill=hx(BGC)
)
title2 = canvas.create_text(
    CX, CY-55, text="S O R R Y",
    font=(SANS, 10, "bold"), fill=hx(BGC)
)
phrase = canvas.create_text(
    CX, CY-2, text="", font=(SERIF, 19, "italic"),
    fill=hx(BGC), width=250, justify="center"
)
rule = canvas.create_line(
    CX-26, CY+52, CX+26, CY+52, fill=hx(BGC), width=1
)
counter = canvas.create_text(
    CX, CY+72, text="", font=(SANS, 9, "bold"), fill=hx(BGC)
)
ring = canvas.create_oval(
    CX-RMAX, CY-RMAX, CX+RMAX, CY+RMAX,
    outline=hx(GOLD), width=2
)

tick = 0
rotation = 0.0
shown = 0
current = None
current_time = 0
done_time = None


def show_center(index):
    global current, current_time
    current, current_time = index, tick
    canvas.itemconfig(phrase, text=PHRASES[index])
    canvas.itemconfig(counter, text=f"N° {index + 1:02d} / {N}")


def place(spoke, slide):
    angle = (spoke["theta"] + rotation) % (2 * math.pi)
    radius = R0 + slide
    x = CX + radius * math.cos(angle)
    y = CY - radius * math.sin(angle)

    if math.pi / 2 < angle < 3 * math.pi / 2:
        text_angle, anchor = math.degrees(angle) + 180, "e"
    else:
        text_angle, anchor = math.degrees(angle), "w"

    canvas.coords(spoke["id"], x, y)
    canvas.itemconfig(
        spoke["id"],
        angle=text_angle % 360,
        anchor=anchor
    )


def step():
    global tick, rotation, shown, done_time

    tick += 1
    rotation += 0.0006 + (0.0006 if shown >= N else 0)

    # Reveal one phrase at a time.
    if shown < N and tick % 16 == 0:
        spokes[shown]["born"] = tick
        show_center(shown)
        shown += 1
        if shown == N:
            done_time = tick

    # After the wheel is complete, keep the centre text changing.
    if done_time and (tick - done_time) > 150 and (tick - current_time) > 170:
        choices = [i for i in range(N) if i != current]
        show_center(rng.choice(choices))

    sweep = (tick * 0.22) % N

    for i, spoke in enumerate(spokes):
        if spoke["born"] is None:
            continue

        progress = clamp((tick - spoke["born"]) / 40)
        eased = 1 - (1 - progress) ** 3
        place(spoke, (1 - eased) * 18)

        glow = 0.0
        if done_time:
            distance = abs(i - sweep)
            distance = min(distance, N - distance)
            glow = math.exp(-(distance / 3.0) ** 2) * 0.65

        pop = 0.0
        if progress < 0.6:
            pop = 0.9 * math.sin(
                math.pi * clamp((progress - 0.1) / 0.5)
            )

        color = mix(
            BGC, spoke["color"], 0.82 * eased
        )
        color = mix(color, FLASH, max(glow, pop))
        canvas.itemconfig(spoke["id"], fill=hx(color))

    # Centre text fades into the warm gold colour.
    k = clamp((tick - 8) / 40)
    canvas.itemconfig(title, fill=hx(mix(BGC, GOLD, 0.85 * k)))
    canvas.itemconfig(title2, fill=hx(mix(BGC, GOLD, 0.85 * k)))
    canvas.itemconfig(rule, fill=hx(mix(BGC, GOLD, 0.5 * k)))

    if current is not None:
        fade = clamp((tick - current_time) / 14)
        color = mix(BGC, mix(CREAM, spokes[current]["color"], 0.18), fade)
        canvas.itemconfig(phrase, fill=hx(color))
        canvas.itemconfig(counter, fill=hx(mix(BGC, GOLD, 0.75 * fade)))

    # Twinkle a couple of stars.
    for _ in range(2):
        sid, brightness = rng.choice(stars)
        canvas.itemconfig(
            sid, fill=hx(mix(BG_TOP, CREAM, brightness * rng.uniform(0.4, 1)))
        )

    root.after(TICK, step)


root.after(300, step)
root.mainloop()
