import json
from collections import defaultdict
from config import client
from lego_part_libraries import PART_LIBRARIES
from prompt import get_prompt

# =========================================================
# PART RESOLUTION (NEW - DETERMINISTIC)
# =========================================================



def build_part_index(library):
    import re

    index = {}

    for p in library:
        name = p["name"].lower()

        # DEBUG: show every plate being processed
        

        # ===== BRACKETS =====
        if "bracket" in name:
            index["bracket"] = p

        # ===== WEDGES =====
        elif "wedge" in name:
            index["wedge"] = p

        # ===== PLATES =====
        elif "plate" in name:
            match = re.search(r'(\d+)x(\d+)', name)

            if match:
                size = f"{match.group(1)}x{match.group(2)}"
                key = f"plate_{size}"
                index[key] = p

        # ===== everything else unchanged =====
        elif "brick" in name:
            if "1x1" in name:
                index["brick_1x1"] = p
            elif "1x2" in name:
                index["brick_1x2"] = p
            elif "1x3" in name:
                index["brick_1x3"] = p
            elif "2x2" in name:
                index["brick_2x2"] = p

        elif "curved slope" in name:
            index["slope_curved"] = p
        elif "slope" in name:
            index["slope"] = p

        elif "tile" in name:
            if "1x1" in name:
                index["tile_1x1"] = p
            elif "1x2" in name:
                index["tile_1x2"] = p
            elif "1x4" in name:
                index["tile_1x4"] = p

        elif "axle" in name:
            index["axle"] = p
        elif "pin" in name:
            index["pin"] = p

        elif "wheel holder" in name:
            index["wheel_holder"] = p
        elif "mudguard" in name:
            index["mudguard"] = p

        elif "wheel core" in name:
            index["wheel_core"] = p
        elif "wheel rim" in name:
            index["wheel_rim"] = p
        elif "tire" in name:
            index["tire"] = p

        elif "windscreen" in name:
            index["windshield"] = p

    return index


from collections import defaultdict

from collections import defaultdict

from collections import defaultdict

def resolve_parts_from_instructions(instructions, library):
    part_index = build_part_index(library)

    # ===== DEBUG (INDEX STATE) =====
    

    counts = defaultdict(int)

    for step in instructions:
        for placement in step.get("placements", []):
            ptype = placement["part_type"]
            qty = placement["quantity"]

            # ===== DEBUG (FAILURE POINT) =====
            if ptype not in part_index:
                print("\n❌ MISSING TYPE:", repr(ptype))
                print("✅ AVAILABLE TYPES:", sorted(part_index.keys()))
                raise Exception(f"INVALID PART TYPE: {ptype}")

            part_id = part_index[ptype]["part_id"]
            counts[part_id] += qty

    parts = []
    lib_map = {p["part_id"]: p for p in library}

    for pid, qty in counts.items():
        part = lib_map[pid]

        parts.append({
            "part_id": pid,
            "name": part["name"],
            "color_id": None,
            "color_name": None,
            "quantity": qty
        })

    return parts


SIZE_RANGES = {
    "small": (180, 260),
    "medium": (400, 900),
    "large": (1500, 3500)
}


def get_build_type(size):
    if size == "small":
        return "vehicle_small"
    return "vehicle_small"


# =========================================================
# PASS 1 → DESIGN (NO PARTS LIST)
# =========================================================
def generate_design(description, size):
    min_pieces, max_pieces = SIZE_RANGES[size]

    build_type = get_build_type(size)
    library = PART_LIBRARIES[build_type]

    part_index = build_part_index(library)
    allowed_types_list = sorted(part_index.keys())
    allowed_types = "\n".join([f"- {t}" for t in allowed_types_list])

    prompt = get_prompt(
        description,
        size,
        min_pieces,
        max_pieces,
        allowed_types
)

    response = client.responses.create(
        model="gpt-4.1-mini",
        input=prompt,
        max_output_tokens=3000
    )

    return response.output_text


# =========================================================
# CLEAN + VALIDATE OUTPUT
# =========================================================
def deduplicate_parts(parts):
    merged = defaultdict(lambda: {
        "part_id": "",
        "name": "",
        "color_id": "",
        "color_name": "",
        "quantity": 0
    })

    for p in parts:
        key = (p["part_id"], p["color_id"])

        merged[key]["part_id"] = p["part_id"]
        merged[key]["name"] = p["name"]
        merged[key]["color_id"] = p["color_id"]
        merged[key]["color_name"] = p["color_name"]
        merged[key]["quantity"] += p["quantity"]

    return list(merged.values())


def recompute_total(parts):
    return sum(p["quantity"] for p in parts)


# =========================================================
# HELPER
# =========================================================
def is_large_vehicle(description):
    d = description.lower()
    return any(x in d for x in ["truck", "suv", "van", "pickup"])


# =========================================================
# COMBINED PIPELINE
# =========================================================
def generate_valid_parts(description, size):

    raw_design = generate_design(description, size)

    if not raw_design:
        print("❌ No output from model")
        return None

    try:
        # Attempt to extract JSON block
        start = raw_design.find("{")
        end = raw_design.rfind("}") + 1

        if start == -1 or end == -1:
            raise ValueError("No JSON object found in output")

        cleaned_design = raw_design[start:end]

        design_data = json.loads(cleaned_design)

    except Exception as e:
        print("❌ ERROR IN PASS 1 (JSON PARSE FAILURE)")
        print("Exception:", str(e))

        if "{" not in raw_design:
            print("⚠️ No JSON detected in output at all")
        elif raw_design.count("{") != raw_design.count("}"):
            print("⚠️ Unbalanced JSON braces (likely truncated output)")
        else:
            print("⚠️ JSON structure present but invalid")

        print("\n🔍 RAW MODEL OUTPUT (TRUNCATED):\n")
        print(raw_design[:1000])
        print("\n--- END RAW OUTPUT ---\n")

        return None

    # ---------------- STRUCTURE VALIDATION ----------------

    if "instructions" not in design_data:
        print("❌ Missing 'instructions' field in model output")
        return None

    if not design_data.get("instructions"):
        print("❌ Instructions are empty")
        return None

    # ---------------- PART RESOLUTION ----------------

    library = PART_LIBRARIES[get_build_type(size)]


    try:
        parts = resolve_parts_from_instructions(
            design_data["instructions"],
            library
        )
    except Exception as e:
        print("❌ ERROR IN PASS 2 (PART RESOLUTION)")
        print("Exception:", str(e))
        return None

    # ---------------- FINALIZE OUTPUT ----------------

    design_data["parts"] = parts
    design_data["total_pieces"] = recompute_total(parts)

    # Validation + scoring
    design_data["validation"] = validate_build(design_data)

    return design_data

# =========================================================
# VALIDATION SYSTEM (UPDATED)
# =========================================================
def validate_build(data):
    parts = data["parts"]
    instructions = data.get("instructions", [])
    description = data.get("input", "")

    issues = []
    score = 0

    # ---------------- HELPERS ----------------
    def count_part_type(keyword):
        return sum(p["quantity"] for p in parts if keyword in p["name"].lower())

    def is_large_vehicle(desc):
        d = desc.lower()
        return any(x in d for x in ["truck", "suv", "van", "pickup", "g wagon", "g-wagon"])

    total_parts = data.get("total_pieces", 0)

    counts = {
        "plates": count_part_type("plate"),
        "tiles": count_part_type("tile"),
        "bricks": count_part_type("brick"),
        "slopes": count_part_type("slope"),
        "brackets": count_part_type("bracket"),
        "wheels": count_part_type("wheel"),
        "axles": count_part_type("axle"),
        "jumpers": sum(p["quantity"] for p in parts if "jumper" in p["name"].lower()),
    }

    # ---------------- HARD FAILS ----------------
    for step in instructions:
        if not step.get("placements"):
            issues.append("Empty step")
            score += 10
            break

    for step in instructions:
        total = sum(p["quantity"] for p in step.get("placements", []))
        if total < 2:
            issues.append("Step too small")
            score += 6
            break

    if counts["wheels"] < 4:
        issues.append("Missing wheels")
        score += 10

    if counts["axles"] < 2:
        issues.append("Not enough axle support")
        score += 6

    # ---------------- PIECE COUNT ----------------
    if total_parts < 140:
        issues.append("Severely underbuilt model")
        score += 12
    elif total_parts < 170:
        issues.append("Underbuilt model")
        score += 6
    elif total_parts > 320:
        issues.append("Overbuilt model")
        score += 4
    else:
        score -= 3  # reward good range

    # ---------------- STRUCTURE QUALITY ----------------
    if counts["plates"] < 40:
        issues.append("Weak chassis density")
        score += 5
    else:
        score -= 2

    # Plate dominance reward (VERY IMPORTANT)
    if counts["plates"] > counts["bricks"] * 2:
        score -= 3

    # Penalize too many bricks (Speed Champions style)
    if counts["bricks"] > counts["plates"] * 0.4:
        issues.append("Too many bricks for Speed Champions style")
        score += 4

    # ---------------- VEHICLE-SPECIFIC SHAPING ----------------
    if is_large_vehicle(description):
        if counts["slopes"] > counts["plates"]:
            issues.append("Too many slopes for boxy vehicle")
            score += 4
        else:
            score -= 2

        if counts["bricks"] < counts["plates"] * 0.25:
            issues.append("Not enough vertical structure")
            score += 3

    else:
        # sports / F1
        if counts["slopes"] < 10:
            issues.append("Insufficient shaping")
            score += 3
        else:
            score -= 2

    # ---------------- TILE CONTROL ----------------
    if counts["tiles"] > counts["plates"] * 0.5:
        issues.append("Tile overuse")
        score += 5
    elif counts["tiles"] > counts["plates"] * 0.3:
        score += 2
    else:
        score -= 1

    # Reward low filler usage
    if counts["jumpers"] < 8 and counts["tiles"] < counts["plates"] * 0.3:
        score -= 3

    # ---------------- JUMPER CONTROL ----------------
    if counts["jumpers"] > 12:
        issues.append("Jumper plate overuse exploit")
        score += 6
    elif counts["jumpers"] > 8:
        score += 2

    # ---------------- PART DIVERSITY ----------------
    unique_parts = len(parts)
    if unique_parts < 12:
        issues.append("Low part diversity")
        score += 3
    else:
        score -= 1

    # ---------------- DISTRIBUTION CHECK ----------------
    step_sizes = [
        sum(p["quantity"] for p in step.get("placements", []))
        for step in instructions
    ]

    if len(step_sizes) > 6:
        last_steps = step_sizes[-5:]
        first_steps = step_sizes[:5]

        if sum(last_steps) > sum(first_steps):
            issues.append("Too many parts added late (bad distribution)")
            score += 4
        else:
            score -= 2  # reward good distribution

    # ---------------- OVERUSED PART CHECK ----------------
    for p in parts:
        if p["quantity"] > 20:
            issues.append(f"Overused part: {p['name']}")
            score += 5
            break

    # ---------------- FINAL SCORE ----------------
    data["score"] = score

    return issues


# =========================================================
# BEST SELECTION LOOP
# =========================================================
def generate_best_parts(description, size, attempts=4):
    best = None
    best_score = float("inf")

    for attempt in range(attempts):

        data = generate_valid_parts(description, size)

        if not data:
            continue

        score = data.get("score", 999)
        issues = data.get("validation", [])

        # ---------------- HARD FILTERS (ONLY TRUE FAILURES) ----------------
        if any("Empty step" in issue for issue in issues):
            continue

        # ❌ REMOVED: severely underbuilt rejection
        # We now allow weak builds but score them worse

        # ---------------- BEST SELECTION ----------------
        if score < best_score:
            best = data
            best_score = score

        # perfect build, stop early
        if score <= 0:
            break

        # ---------------- SMART RETRY ----------------
        priority_issues = []

        for issue in issues:
            if "Underbuilt model" in issue:
                priority_issues.append("Increase structural density earlier in the build")
            elif "Weak chassis density" in issue:
                priority_issues.append("Use more plates in early chassis steps")
            elif "Jumper plate overuse" in issue:
                priority_issues.append("Reduce jumper plates and use more standard plates")
            elif "Too many parts added late" in issue:
                priority_issues.append("Distribute parts more evenly across steps, avoid adding many parts at the end")
            elif "Tile overuse" in issue:
                priority_issues.append("Reduce tile usage and prioritize structural parts instead")

        priority_issues = priority_issues[:2]

        if priority_issues:
            feedback = "\n".join(priority_issues)
            improved_description = description + "\n\nImprove the build:\n" + feedback

            retry_data = generate_valid_parts(improved_description, size)

            if retry_data:
                retry_score = retry_data.get("score", 999)

                if retry_score < best_score:
                    best = retry_data
                    best_score = retry_score

    # ---------------- GUARANTEE OUTPUT ----------------
    if best is None:
        # fallback: try one final generation without filtering
        fallback = generate_valid_parts(description, size)

        if fallback:
            return fallback

        return {
            "error": "All generations failed",
            "validation": ["Model failed"]
        }

    return best