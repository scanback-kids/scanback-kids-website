"""DINO-21 / DINO-22 V6.15 review-state gates.

Source of truth is per-design QA status in accompanying JSON files.
Visual approvals must not activate paid checkout, real QR allocation or dispatch.
"""
DESIGNS = {
    "DINO-21": {
        "visual_approved": True,
        "personalized_demo_cases_passed": 4,
        "commercial_cutline_certified": False,
        "physical_print_scan_passed": False,
        "production_binary_verified": False,
    },
    "DINO-22": {
        "visual_approved": True,
        "personalized_demo_cases_passed": 4,
        "commercial_cutline_certified": False,
        "physical_print_scan_passed": False,
        "production_binary_verified": False,
    },
    "DINO-23": {
        "visual_approved": False,
        "personalized_demo_cases_passed": 0,
        "commercial_cutline_certified": False,
        "physical_print_scan_passed": False,
        "production_binary_verified": False,
    },
}
RELEASE_GATES = {"paid_checkout": False, "commercial_printing": False, "real_qr_allocation": False, "dispatch": False}

def may_release(design_id):
    design = DESIGNS[design_id]
    return bool(
        design["visual_approved"]
        and design["personalized_demo_cases_passed"] >= 4
        and design["commercial_cutline_certified"]
        and design["physical_print_scan_passed"]
        and design["production_binary_verified"]
        and all(RELEASE_GATES.values())
    )

if __name__ == "__main__":
    assert not any(may_release(design) for design in DESIGNS)
