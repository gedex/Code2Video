# sinaule: the real TeachingScene lives in sinaule/shared/manim/sinaule_scene.py
# (on PYTHONPATH during generation and rendering). Generated code imports it; this
# string replaces any TeachingScene class the LLM writes itself (see utils.replace_base_class).
base_class = """from sinaule_scene import *  # TeachingScene: ask/say/payoff/eq/label/place_at_grid/place_in_area/stack/focus/decor"""

# API reference shown to the code-generation LLM.
base_class_api = '''
class TeachingScene(VoiceoverScene):   # already imported, DO NOT redefine
    CLIPPABLE = True                    # set False on segments that need earlier context
    # Background, colour map, grid, voiceover and captions are set up automatically.
    def ask(self, question) -> VGroup             # mini-question at top of safe zone, read aloud (<= 5 s). Call FIRST.
    def say(self, sentence) -> ContextManager     # narrate one sentence: `with self.say("...") as t:` then time animations with t.duration
    def payoff(self, hold=1.5)                    # mark the visual payoff and hold the final frame. Call LAST.
    def color(self, var) -> str                   # fixed colour for a variable from the video colour map
    def eq(self, tex, font_size=48) -> MathTex    # LaTeX; wrap variables as {{r}} to colour them by the map
    def label(self, text, var=None, font_size=44) -> Text   # plain text label (>= 38), coloured by var
    def place_at_grid(self, mob, "C3", scale_factor=1.0)    # 6x6 grid A1..F6 inside the centre safe column
    def place_in_area(self, mob, "A1", "C6", scale_factor=1.0)
    def stack(self, top, bottom, buff=0.5) -> VGroup        # equation above, figure below, fitted to safe zone
    def focus(self, *mobs) -> Animation           # play it: dims everything else (one moving element at a time)
    def decor(self, *mobs)                        # non-essential decoration allowed outside the safe zone
# Write(text_or_equation) = simple pen-like reveal (letter by letter). Use it for ALL text/equations.
'''
