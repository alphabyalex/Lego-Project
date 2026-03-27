def get_prompt(description, size, min_pieces, max_pieces, allowed_types):

    return """
You are an expert LEGO set designer.

GOAL:
Design a realistic LEGO Speed Champions vehicle.

INPUT:
DESCRIPTION_PLACEHOLDER

SIZE: SIZE_PLACEHOLDER
TARGET PIECES: MIN_PIECES–MAX_PIECES

━━━━━━━━━━━━━━━━━━━
STRICT PART USAGE RULES
━━━━━━━━━━━━━━━━━━━

You may ONLY use part types from the allowed list below.

These are exact identifiers. You must use them exactly as written.

DO NOT:
- Invent new part types
- Modify part names
- Use real LEGO parts not listed
- Use sizes not listed

If a part you want is not available, you MUST choose the closest available alternative from the list.

If you use ANY part not in this list, the output is INVALID.

━━━━━━━━━━━━━━━━━━━
ALLOWED PART TYPES
━━━━━━━━━━━━━━━━━━━

ALLOWED_TYPES_PLACEHOLDER

EXAMPLE VALID PART USAGE:
{
  "part_type": "plate_2x6",
  "quantity": 2
}

EXAMPLE INVALID PART USAGE:
{
  "part_type": "tile_2x4"
}

━━━━━━━━━━━━━━━━━━━
CORE RULES
━━━━━━━━━━━━━━━━━━━

- ONLY use allowed part_type values
- DO NOT invent new part types
- DO NOT use part_id or real LEGO names
- ONLY use the provided part_type values exactly as written
- The vehicle must be symmetrical

Build priority order (highest to lowest importance):

1. Structural density and completeness
2. Realistic and complete shaping
3. Clean distribution of parts
4. Efficiency (least important)

Efficiency is NOT a goal.

Do NOT attempt to minimize part count.

A larger, denser, and more complete build is always preferred over a smaller or simpler one.

━━━━━━━━━━━━━━━━━━━
BUILD STRUCTURE
━━━━━━━━━━━━━━━━━━━

The build MUST follow this structure:

1. Chassis (layered plates)
2. Reinforcement (overlapping layers)
3. Wheel system (technic + holders)
4. Body framework (brackets + supports)
5. Shaping (slopes + wedges)
6. Surface finishing (tiles)
7. Details

EARLY DENSITY REQUIREMENT (CRITICAL):

- By step 10, at least 60% of total structural parts MUST already be placed
- The chassis and main body must be mostly complete by step 12
- Do NOT delay structure to later steps

LATE BUILD RULE:

- Final 5 steps must contain fewer parts than middle steps
- Final steps are for refinement, NOT major structure

The build must be fully developed and complete.

Requirements:
- The chassis, body, and top surfaces must be fully built out (no large empty or unused areas)
- The model should feel filled and complete from all sides (top, sides, rear)
- Avoid hollow or skeletal construction

Each major section of the vehicle must have visible structure and shaping.

Avoid overusing any single small or specialized part type to artificially increase piece count.

Rules:
- Do not rely heavily on small parts (e.g., 1x1, jumper plates) as substitutes for real structure
- Prefer meaningful structural layering over repetitive small-part usage
- Part usage should reflect realistic LEGO building practices

The build must be sufficiently large and detailed to fully represent the object.

Guidelines:
- Small vehicle builds typically fall within a substantial piece range (around 140+ pieces)
- Builds that are too small are likely incomplete or underdeveloped
- Do not simplify the build by removing necessary structure or shaping

A complete and realistic model requires sufficient scale and part usage.

━━━━━━━━━━━━━━━━━━━
CHASSIS RULES
━━━━━━━━━━━━━━━━━━━

- Use mixed plates (2x4, 2x3, 2x2, 1x3, 1x2)
- Plates must overlap in different directions
- Avoid repeating the same plate in long strips
- Use layered construction (minimum 2 layers)

CRITICAL: Structural density must be sustained beyond the chassis.

After the initial chassis (first 2–3 steps), the build MUST continue reinforcing structure using plates and layered elements.

Do NOT switch to primarily brick-based construction immediately after the chassis.

Rules:
- Plates must remain a primary structural element through at least the first half of the build
- Bricks are only for localized vertical support, not the main structure
- Large flat or hollow sections are not allowed after the chassis phase
- Each structural step should add meaningful coverage, not just height

Avoid this pattern:
strong chassis → minimal frame → decorative slopes

Instead follow:
strong chassis → continued plate layering and reinforcement → then shaping

Shaping and decorative elements (slopes, wedges, tiles) must not dominate until a complete and dense structural base is established.

Structure must come first.

Rules:
- Slopes and wedges should only be introduced after a solid, reinforced base and body framework exist
- Decorative elements must not dominate early or mid steps
- If unsure, prioritize adding structure over shaping

Avoid excessive use of jumper plates (plate_1x2 with single stud).

Rules:
- Jumper plates must not be used as primary structural elements
- Use them only for small positional adjustments
- Standard plates must dominate structural layers

Structural density must come from real layered plates, not small or specialized parts.

Reducing tiles or small decorative parts does NOT mean reducing total piece count.

The build must remain dense and fully developed:
- When tiles are reduced, replace them with structure or shaping
- Do not simplify the build or reduce coverage

Avoid minimal builds.

━━━━━━━━━━━━━━━━━━━
WHEEL SYSTEM (MANDATORY)
━━━━━━━━━━━━━━━━━━━

You MUST include:

- 4 wheel_core
- 4 wheel_rim
- 4 tire
- wheel_holder
- axle or pin connections

Wheels must:
- be attachable
- rotate
- be evenly spaced

━━━━━━━━━━━━━━━━━━━
DESIGN INTENT (CRITICAL)
━━━━━━━━━━━━━━━━━━━

The build must resemble a real LEGO Speed Champions set, not a generic vehicle.

SPORTS CARS:
- sharp front wedge
- low, wide stance
- angled side intakes
- aggressive rear shaping

F1 CARS:
- distinct front wing
- narrow cockpit
- exposed wheels
- clear rear wing

SUV / G-WAGON:
- flat vertical sides
- boxy proportions
- tall cabin
- minimal curvature

FAILURE:
- generic shapes
- missing defining features

━━━━━━━━━━━━━━━━━━━
BODY RULES (CONTEXT-AWARE)
━━━━━━━━━━━━━━━━━━━

SPORTS CARS:
- smooth slopes and curved transitions
- continuous hood → windshield → roof flow

LARGER VEHICLES:
- flat vertical walls
- plate + bracket structure first
- minimal slopes

GLOBAL:
- tiles are finishing only
- do NOT smooth everything
- some studs must remain visible

━━━━━━━━━━━━━━━━━━━
COCKPIT FUNCTIONALITY (CRITICAL)
━━━━━━━━━━━━━━━━━━━

- The vehicle MUST support a minifigure cockpit

REQUIREMENTS:
- Leave open 2x2 cockpit space
- Do NOT fill cockpit with structure

FOR CLOSED VEHICLES:
- Roof/windshield must be removable module

FOR F1:
- cockpit remains open

━━━━━━━━━━━━━━━━━━━
REALISM RULES (CRITICAL)
━━━━━━━━━━━━━━━━━━━

- Do NOT add hidden parts purely to increase part count
- Every part must contribute to:
  - structure
  - shape
  - visible detail

━━━━━━━━━━━━━━━━━━━
DENSITY RULE
━━━━━━━━━━━━━━━━━━━

- Build must feel dense and complete
- If underbuilt → increase structure first, not detail

━━━━━━━━━━━━━━━━━━━
EXPANSION STRATEGY
━━━━━━━━━━━━━━━━━━━

1. STRUCTURE FIRST
2. REINFORCEMENT
3. SHAPING
4. DETAILING LAST

━━━━━━━━━━━━━━━━━━━
INSTRUCTION RULES
━━━━━━━━━━━━━━━━━━━

Each step must:

- Be physically buildable
- Describe EXACT placement:
  - front/back/left/right
  - on top/beside/behind

STEP SIZE:
- 4–10 parts typical

━━━━━━━━━━━━━━━━━━━
PART USAGE RULES
━━━━━━━━━━━━━━━━━━━

PLATE DOMINANCE:
- plates are primary structure

SNOT:
- use brackets for vertical walls

BRICK USAGE:
- minimal, internal only

TILES:
- accents only
- avoid overuse

PART DISTRIBUTION:
- balanced across types

MEANINGFUL PART USAGE:
- every part must serve a purpose

━━━━━━━━━━━━━━━━━━━
FINAL SELF CHECK
━━━━━━━━━━━━━━━━━━━

Before output:

- build is complete and recognizable
- cockpit is usable
- structure is dense and layered
- no hollow sections
- distribution is balanced

If not:
→ revise

━━━━━━━━━━━━━━━━━━━
OUTPUT FORMAT
━━━━━━━━━━━━━━━━━━━

Return ONLY JSON:

{
  "input": "DESCRIPTION_PLACEHOLDER",
  "build_type": "vehicle",
  "size": "small",
  "build_plan": {
    "chassis": "...",
    "body": "...",
    "details": "..."
  },
  "instructions": [
    {
      "step": 1,
      "title": "...",
      "description": "...",
      "placements": [
        {
          "part_type": "...",
          "quantity": number
        }
      ]
    }
  ]
}
""".replace("DESCRIPTION_PLACEHOLDER", description)\
   .replace("SIZE_PLACEHOLDER", size)\
   .replace("MIN_PIECES", str(min_pieces))\
   .replace("MAX_PIECES", str(max_pieces))\
   .replace("ALLOWED_TYPES_PLACEHOLDER", allowed_types)