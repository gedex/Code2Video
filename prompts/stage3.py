from .base_class import base_class_api


def get_prompt3_code(regenerate_note, section, base_class):
    scene = f"{section.id.title().replace('_', '')}Scene"
    narration = section.narration or section.lecture_lines
    steps = "\n".join(
        f"  {i}. SAY: {line!r}\n     SHOW: {anim}"
        for i, (line, anim) in enumerate(zip(narration, section.animations), 1)
    )
    return f"""
You are an expert Manim animator using Manim Community Edition v0.19.0 and manim-voiceover.
Generate ONE scene for a segment of a math lesson. It must also work as a standalone 9:16 clip.
{regenerate_note}

1. BASE CLASS (already provided by `from sinaule_scene import *`; NEVER redefine it):
```python
{base_class_api}
```

2. SEGMENT
- Role: {section.role}   Title: {section.title}
- Mini-question (call self.ask with it first): {section.mini_question!r}
- Clippable: {section.clippable}  (set CLIPPABLE = {section.clippable})
- Visual payoff (final frame, then self.payoff()): {section.payoff}
- Steps (step 1 is the mini-question: self.ask() both shows and speaks it, so do NOT add a
  say block for it; every later step is one `with self.say(...)` block, in order):
{steps}

3. LAYOUT RULES (the scene is checked automatically; violations reject the clip)
- Only position with self.place_at_grid / self.place_in_area / self.stack. Never .to_edge(),
  .to_corner(), or move_to() with coordinates.
- Grid (centre 9:16 safe column; the mini-question sits above row A; below row F is the caption band, keep it empty):
```
A1 A2 A3 A4 A5 A6
B1 B2 B3 B4 B5 B6
C1 C2 C3 C4 C5 C6
D1 D2 D3 D4 D5 D6
E1 E2 E3 E4 E5 E6
F1 F2 F3 F4 F5 F6
```
- The column is narrow (~4.5 units): stack vertically, keep figures compact (radius <= 1.3).
- Zones: rows A-B = equations/short text, rows C-F = the figure (number line, shapes). Equation above, figure below.
- Never place text or equations on top of a figure (e.g. place_in_area(eq, "A6", "F6") centres it vertically
  ON the figure). Labels go next_to their object with buff >= 0.2, or inside a box.
- Replace an equation in the same spot with ReplacementTransform/FadeOut; never stack a new one over the old.
- Text: self.label (font_size >= 38). Math: self.eq with {{{{var}}}} colouring. <= 3 equations on screen; FadeOut old ones.
- Colours: ALWAYS self.color("<var>") for variables in the colour map; never invent colours for them.

4. MOTION RULES
- Picture before formula. Create/Write to build, Transform/ReplacementTransform to morph; never hard-cut.
- Text and equations appear with Write(...) only (it is a simple pen-like, letter-by-letter reveal).
  Do not use AddTextLetterByLetter, Create, DrawBorderThenFill or flashy effects on text.
- Unicode symbols (−, °, ×, ÷) are fine in self.eq/MathTex: they are converted to LaTeX automatically.
- One moving element at a time: play self.focus(obj) before animating obj when other objects are on screen.
- A visual change at least every 3-5 s: inside a long SAY block, split t.duration across several self.play calls.
- Sum of run_time inside a `with self.say(...) as t:` block should be about t.duration.
- End with self.payoff(hold=1.5) on the payoff frame. Nothing after it.

5. CODE SHAPE
```python
from manim import *
{base_class}

class {scene}(TeachingScene):
    CLIPPABLE = {section.clippable}

    def construct(self):
        self.ask({section.mini_question!r})

        # === Step 2 ===
        with self.say("...") as t:
            ...
            self.play(..., run_time=t.duration)

        # === Step 3 ===
        ...

        self.payoff(hold=1.5)
```
Output only the Python code.
"""


def get_regenerate_note(attempt, MAX_REGENERATE_TRIES):
    return f"""
**IMPORTANT NOTE:** This is attempt {attempt}/{MAX_REGENERATE_TRIES} to generate working code.
The previous attempts failed to run correctly. Please:
1. Use only basic, well-tested Manim functions
2. Avoid complex animations that might cause errors
3. Use simple, reliable Manim patterns
"""
