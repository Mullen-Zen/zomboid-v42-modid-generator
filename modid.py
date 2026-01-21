# plastikarp '26

import os
import re

# =======================
# CONFIG
# =======================

# Replace with your actual Steam Workshop path for Project Zomboid
WORKSHOP_PATH = r"C:\Program Files (x86)\Steam\steamapps\workshop\content\108600"
OUTPUT_FILE = "zomboid_mods_output.txt"

# =======================
# SCRIPT
# =======================

def read_mod_id(mod_info_path):
    try:
        with open(mod_info_path, "r", encoding="utf-8", errors="ignore") as f:
            for line in f:
                if line.lower().startswith("id="):
                    return line.split("=", 1)[1].strip()
    except Exception:
        pass
    return None

def main():
    workshop_ids = set()
    mod_ids = []

    for workshop_id in os.listdir(WORKSHOP_PATH):
        workshop_dir = os.path.join(WORKSHOP_PATH, workshop_id)

        if not workshop_id.isdigit():
            continue
        if not os.path.isdir(workshop_dir):
            continue

        found_mod = False

        for root, dirs, files in os.walk(workshop_dir):
            if "mod.info" in files:
                mod_info_path = os.path.join(root, "mod.info")
                mod_id = read_mod_id(mod_info_path)

                if mod_id:
                    mod_ids.append(mod_id)
                    found_mod = True

        if found_mod:
            workshop_ids.add(workshop_id)

    # Remove duplicates
    mod_ids = list(dict.fromkeys(mod_ids))
    workshop_ids = sorted(workshop_ids)

    mods_line = "Mods=\\" + ";\\".join(mod_ids)
    workshop_line = "WorkshopItems=" + ";".join(workshop_ids)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(mods_line + "\n")
        f.write(workshop_line + "\n")

    print("=== Project Zomboid Mod Config ===")
    print(mods_line)
    print(workshop_line)
    print(f"\nSaved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
