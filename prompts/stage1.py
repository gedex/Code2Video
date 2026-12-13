import os

# sinaule: outline follows the MATH LESSON PIPELINE SPEC (hook -> 4-8 self-contained
# segments -> recap), with a fixed colour map and clip planning decided up front.


def _language():
    return os.getenv("SINAULE_LANG", "en")


def get_prompt1_outline(knowledge_point, duration=7, reference_image_path=None, brief=None):
    base_prompt = f"""
    You are an outstanding math explainer and instructional designer (think 3Blue1Brown pacing).
    Design ONE long-form lesson (5-10 minutes, target ~{duration} min) about a single concept,
    built from self-contained segments that can also be cut into 15-60 s vertical clips.

    Knowledge Point: {knowledge_point}
    Narration language (ISO code): {_language()}
    """

    if reference_image_path:
        base_prompt += """

    ## Reference Image Available
    A reference image relates to this knowledge point. Use its key diagrams to choose
    which visual "aha" moments the segments should build towards.
    """


    if brief:
        base_prompt += f"""

    ## Creator brief (MUST follow)
    The channel creator wrote this brief. Follow its audience, goals, must-show visuals,
    examples and references. Where it conflicts with the rules below, the brief wins on
    CONTENT; the STRUCTURE and OUTPUT FORMAT rules below always apply.

    <brief>
{brief}
    </brief>
    """

    base_prompt += """
    ## Fidelity to the brief (MANDATORY)
    - Use the brief's own examples, numbers, contexts and wording. Do not invent new facts, data,
      statistics, names, or extra worked examples beyond what the brief gives, unless the brief asks for them.
    - Practice questions in the brief's test format (e.g. TKA multiple choice) are allowed ONLY if complete:
      show the full question and every option on screen first, then check each option, then state the
      answer. Use the brief's numbers/contexts where possible and make sure the answer is correct.
    - Never mention an answer letter or option that was not shown on screen (e.g. "the answer is B"
      without the options A-D visible), and never invent facts, data or statistics.
    - If something the lesson needs is missing from the brief, keep it generic and do not fill it with invented specifics.
    """

    base_prompt += f"""

    ## Structure (MANDATORY)
    - sections[0] is the HOOK (role "hook", <= 15 s): a surprising question + a visual teaser of the final result.
    - Then 4-8 SEGMENTS (role "segment"), 45-90 s each, ordered:
      intuition (picture) -> formalize (equation) -> generalize -> surprise/application.
    - Last section is the RECAP (role "recap", <= 30 s): recap visual + one-sentence insight + open question.
    - Every segment opens with its own SHORT mini-question (<= 40 characters, ~6 words; put details in the narration) and ends with a visual payoff.
    - Every segment must work if watched alone: never rely on "as we saw earlier"; re-show needed objects.
    - Prefer segments that make great standalone clips, in this priority:
      1. proof_without_words (visual "aha")  2. counterintuitive (result + quick why)
      3. transformation (equation<->graph, shape morph)  4. teaser (hook of the long video)
    - Plan 3-6 clippable sections in total (the hook counts as a "teaser" clip).
    - Mark a segment clippable=false when it genuinely needs earlier context (set needs_context=true).

    ## Colour map (MANDATORY)
    Pick ONE fixed colour per variable/concept (e.g. r, pi, area, n), light hex colours that
    read well on a near-black background. The same map is used in every segment and clip.

    MUST output JSON only:
    {{{{
        "topic": "Topic Name",
        "title": "Question or claim title for the long video, e.g. 'Why is the area of a circle πr²?'",
        "target_audience": "e.g. curious high-school students",
        "language": "{_language()}",
        "color_map": {{{{"r": "#58C4DD", "area": "#FFD166"}}}},
        "thumbnail": {{{{"visual": "the single key visual", "text": "<= 4 words"}}}},
        "insight": "One-sentence insight for the recap",
        "open_question": "Open question to end on",
        "sections": [
            {{{{
                "id": "section_1",
                "role": "hook",
                "title": "Hook",
                "mini_question": "Why πr² and not something else?",
                "content": "What happens on screen and what is said",
                "payoff": "The visual payoff (teaser of the final result)",
                "clippable": true,
                "clip_type": "teaser",
                "needs_context": false
            }}}},
            ...
        ]
    }}}}

    Rules: ids are section_1..section_N in order; clip_type is one of
    proof_without_words | counterintuitive | transformation | teaser | none.
    """

    base_prompt += """
    JSON rules: output ONE JSON object only (no prose). Inside string values never use straight
    double quotes (") - write quoted words with typographic quotes “like this” or single quotes.
    Escape backslashes in LaTeX as \\\\ (e.g. "\\\\frac{1}{2}").
    """

    return base_prompt.replace("{{", "{").replace("}}", "}")
