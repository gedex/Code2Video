# MLLM feedback


def get_prompt4_layout_feedback(section, position_table):
    return f"""
1. ANALYSIS REQUIREMENTS:
- Analyze this Manim educational video ONLY for layout and spatial positioning issues.
- Use the provided reference image for precise spatial analysis.
- Focus on eliminating overlaps, obstructions, and optimizing grid space utilization.
- The grid occupies ONLY the centre 9:16 column of the 16:9 frame (the video is also cropped to 9:16).
  Anything essential outside that column, or in the bottom 20% (caption band), is a problem.

2. Content Context:
- Title: {section.title}
- Narration: {'; '.join(section.narration or section.lecture_lines)}
- Current Grid Occupancy: {position_table}

3. Visual Anchor System (6*6 grid inside the centre 9:16 safe column; mini-question above row A):
```
A1  A2  A3  A4  A5  A6
B1  B2  B3  B4  B5  B6
C1  C2  C3  C4  C5  C6
D1  D2  D3  D4  D5  D6
E1  E2  E3  E4  E5  E6
F1  F2  F3  F4  F5  F6
```
- Point positioning (point, one-word label): self.place_at_grid(obj, 'B2', scale_factor=0.8)
- Area positioning (over-two-words label, fomula, group): self.place_in_area(obj, 'A1', 'C3', scale_factor=0.7)

4. LAYOUT ASSESSMENT (Check ALL):
- Obstruction: Animations covering the mini-question at the top [ATTENTION]
- Safe zone: essential content outside the centre column or in the bottom 20% [ATTENTION]
- Overlap: Animation elements (formulas, labels, shapes) overlapping
- Off-screen: Elements cut off or outside visible area [ESPECIALLY for LONG LABEL]
- Grid violations: Poor grid space utilization
- Check if there are any elements that should fade out but do not

5. MANDATORY CONSTRAINTS:
- Color: Provide hexadecimal color codes for unclear colors.
- Font/Scale: Adjust font sizes and asset scales for grid positions.
- Consistency: Keep the mini-question (self.ask) unchanged; keep text font_size >= 38.
- Asset: Only adjust Existing PNG assets' size and position.
- Proximity: Ensure labels stay within 1 grid unit of their objects.

6. IMPORTANT: Output MUST follow this exact JSON structure:
{{
    "layout": {{
        "has_issues": true,
        "improvements": [
            {{
                "problem": "Specific issue description (concise)",
                "solution": "Line X: self.place_at_grid() or self.place_in_area()",
                "line_number": X,
                "object_affected": "obj_name"
            }},
            ...
        ]
    }}
}}

7. SOLUTION REQUIREMENTS:
- Provide specific grid coordinates in solutions
- List up to 3 layout problems that most affect the visual experience!
- Do not give the video timestamp
- Give concise problem descriptions but detailed, actionable solutions
- Subsequent solution positions should not overlap with previous solution positions
"""


def get_feedback_list_prefix(feedback_improvements):
    """
    Please specifically focus on:
    - Making sure animations correspond correctly to lecture content
    - Improving animation clarity and readability
    - Fixing any positioning or alignment issues
    - Ensuring proper visual hierarchy and focus
    """
    # -----------------------------------------------------------------------------
    return f"""       
MLLM FEEDBACK IMPROVEMENTS: Based on video analysis, please address these issues:
{chr(10).join([f"- {improvement}" for improvement in feedback_improvements])}
"""


def get_feedback_improve_code(feedback, code):
    return f"""
You are a Manim v0.19.0 educational animation expert.

MUST KEEP (MANDATORY):
- Based on the following feedback, improve the current Manim code.
- Use light colors in the animations or labels!
- Keep `from sinaule_scene import *`, self.ask(...) first and self.payoff(...) last; do not redefine TeachingScene.
- Keep all essential content inside the centre safe column (grid A1..F6) and text font_size >= 38.
- Output only the updated full Python code. No explanation.

Feedback:
{feedback}

---

Current Code:
```python
{code}
```
"""
