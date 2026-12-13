import json


def get_prompt2_storyboard(outline, reference_image_path, brief=None):

    base_prompt = f""" 
    You are a professional education Explainer and Animator, expert at converting mathematical teaching outlines into storyboard scripts suitable for the Manim animation system.

    ## Task
    Convert the following teaching outline into a detailed step-by-step storyboard script:

    {outline}
    """

    # Add reference image guidance
    if reference_image_path:
        base_prompt += f"""

    ## Reference Image Available
    A reference image has been provided to assist with designing the animations for this concept.

    ### How to Use the Reference Image:
    - Examine the visual elements, diagrams, layouts, and representations shown in the image
    - Use the image to inspire and guide your animation design, especially for the KEY SECTIONS
    - Focus on recreating the visual concepts using Manim objects (shapes, text, mathematical expressions)
    - Pay attention to how information is organized spatially in the image
    - If the image shows mathematical diagrams, design animations that build similar visualizations step by step
    - Use the image to identify which sections should have more detailed/complex animations
    - DO NOT reference the image directly in animations - instead recreate the concepts with Manim code
    
    ### Priority:
    - Give extra attention to sections that can benefit most from the visual concepts shown in the reference image
    """


    if brief:
        base_prompt += f"""

    ## Creator brief (MUST follow)
    The channel creator wrote this brief. Use its must-show visuals, examples, wording and level of detail
    in the narration and animations. Where it conflicts with the rules below, the brief wins on
    CONTENT; the STRUCTURE and OUTPUT FORMAT rules below always apply.

    <brief>
{brief}
    </brief>
    """

    base_prompt += """
    ## Fidelity to the brief / outline (MANDATORY)
    - Use the brief / outline's own examples, numbers, contexts and wording. Do not invent new facts, data,
      statistics, names, or extra worked examples beyond what the brief / outline gives, unless the brief / outline asks for them.
    - Practice questions in the brief's test format (e.g. TKA multiple choice) are allowed ONLY if complete:
      show the full question and every option on screen first, then check each option, then state the
      answer. Use the brief / outline numbers and contexts where possible and make sure the answer is correct.
    - Never mention an answer letter or option that was not shown on screen (e.g. "the answer is B"
      without the options A-D visible), and never invent facts, data or statistics.
    - If something the lesson needs is missing from the brief / outline, keep it generic and do not fill it with invented specifics.
    """

    base_prompt += """
    ## Storyboard Requirements (sinaule lesson spec)

    Keep every section from the outline (same ids, order, role, mini_question, clippable,
    clip_type, needs_context) and copy the outline's "color_map" to the top level unchanged.

    ### Narration (spoken, not shown as text)
    - "narration" is a list of spoken sentences, fast and energetic (~2.8 words/second).
    - The FIRST sentence of every section is exactly its mini_question.
    - mini_question is SHORT: <= 40 characters (~6 words). Numbers/context go in the next sentence.
    - Length: hook <= 40 words; each segment 120-240 words (45-90 s); recap <= 80 words.
    - Each sentence is self-contained; sentence boundaries are clean cut points.
    - Never refer back to other sections ("as we saw earlier", "remember"); re-introduce what you need.
    - Recap: last two sentences are the one-sentence insight and the open question.

    ### Animations
    - "animations" has exactly one entry per narration sentence (same order, 1:1).
    - animations[0] is always "Mini-question appears at the top" (it is drawn by the base class).
    - Picture before formula. Build step by step (Create/Write), morph (Transform), never hard-cut.
    - One moving element at a time; dim the rest. A visual change every 3-5 s.
    - <= 3 equation lines on screen; stack vertically (equation above, figure below).
    - All key math stays in a narrow CENTRE column (9:16 safe zone, ~4.5 units wide);
      nothing essential near the frame edges; the bottom 20% of the frame stays empty (captions).
    - Use the colour map for every variable (refer to colours by variable name, e.g. "in colour of r").
    - The last animation is the visual payoff, followed by a 1-2 s hold.
    - "payoff" describes that final frame.
    - "clip_title": <= 6 words, for clippable sections (burned into the clip's first 2 s).

    ### Constraints
    - Dark background; LaTeX (MathTex) for math; no 3D, no panels, no external files.
    - Avoid coordinate axes unless the concept is a graph.

    MUST output the storyboard in JSON:
    {
        "color_map": {"r": "#58C4DD"},
        "sections": [
            {
                "id": "section_2",
                "role": "segment",
                "title": "Circumference",
                "mini_question": "What does π actually measure?",
                "narration": ["What does π actually measure?", "Sentence 2", ...],
                "animations": ["Step 1: ...", "Step 2: ...", ...],
                "payoff": "Circle rolls out into a line of length 2πr",
                "clippable": true,
                "clip_type": "proof_without_words",
                "clip_title": "What π really measures",
                "needs_context": false
            },
            ...
        ]
    }
    """

    base_prompt += """
    JSON rules: output ONE JSON object only (no prose). Inside string values never use straight
    double quotes (") - write quoted words with typographic quotes “like this” or single quotes.
    Escape backslashes in LaTeX as \\\\ (e.g. "\\\\frac{1}{2}").
    """

    return base_prompt


def get_prompt_download_assets(storyboard_data):
    return f"""
Analyze this educational video storyboard and identify at most 4 different ESSENTIAL visual elements that MUST be represented with downloadable icons/images (not manually drawn shapes).

Content:
{storyboard_data}

Selection Criteria:
1. Only choose elements that appear in **introduction** or **application** sections, and that are:
   - Real-world, recognizable physical objects
   - Visually distinctive enough that a generic shape would not be sufficient
   - Concrete, not abstract concepts
2. Prioritize: specific animals, characters, vehicles, tools, devices, landmarks, everyday objects
3. IGNORE and NEVER include:
   - Abstract concepts (e.g., justice, communication)
   - Symbols or icons for ideas (e.g., letters, formulas, diagrams, trees in data structure)
   - Geometric shapes, arrows, or math-related visuals
   - Any object composed entirely of basic shapes without unique visual identity

Output format:
- Output ONLY the object keywords, each keyword must be one word, one per line, all lowercase, no numbering, no extra text.
"""


def get_prompt_place_assets(asset_mapping, animations_structure):
    return f"""
You need to enhance only the animations by incorporating downloaded assets where appropriate.

Asset list:
{asset_mapping}

Current Animations Data:
{animations_structure}

Instructions:
- For each animation, determine if any downloaded assets should be incorporated.
- Only choose the most relevant asset for the animation step that needs.
- Insert the **abstract path** of asset in the form: [Asset: XXX].
- CAN ONLY use the assets in **THE FIRST and THE LAST** sections.
- Keep the same structure: return an array with section_index, section_id, and enhanced animations.
- Only modify the animation descriptions to include asset references.
- Do not change section_index or section_id.

Return only the enhanced animations data as valid JSON array:
"""
