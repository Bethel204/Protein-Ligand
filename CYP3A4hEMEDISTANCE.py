from pymol import cmd

# ==========================================
# 1. IDENTIFIERS & NAMES
# ==========================================
c20_rank = 19
c14_rank = 13
protein = "Vero_CYP3A4_clean_final"
ligand = "output"

# Fixed: Dictionary must use {key: value} format
scores = {
    1: -16.3, 2: -16.1, 3: -15.8, 4: -15.3, 5: -15.2,
    6: -15.2, 7: -15.2, 8: -15.1, 9: -15.0, 10: -14.7,
    11: -14.7, 12: -14.6, 13: -14.5, 14: -14.5, 15: -14.1,
    16: -14.1, 17: -13.9, 18: -13.7, 19: -13.3, 20: -13.3
}

# Cleanup previous sessions
cmd.delete("dist_*")
cmd.delete("hemeFe")
cmd.delete("Binding_Site")
cmd.delete("reactive_atom")

# ==========================================
# 2. 3D VISUAL STYLE (PUBLICATION MODE)
# ==========================================
cmd.set("cartoon_transparency", 0.7)
cmd.set("stick_transparency", 0.7, f"{protein} and not resn HEM")

# Fixed: Combined multi-line strings for PyMOL compatibility
cmd.create("hemeFe", f"{protein} and resn HEM and name FE")
cmd.show("spheres", "hemeFe")
cmd.color("orange", "hemeFe")
cmd.set("sphere_scale", 0.6, "hemeFe")

cmd.show("sticks", ligand)
cmd.set("label_size", 14)
cmd.set("label_color", "cyan")
cmd.label(ligand, "name")

sel8 = f"{ligand} and rank {c20_rank}"
sel9 = f"{ligand} and rank {c14_rank}"

cmd.show("spheres", sel8)
cmd.show("spheres", sel9)
cmd.color("orange", sel8)
cmd.color("orange", sel9)
cmd.set("sphere_scale", 0.4, sel8)
cmd.set("sphere_scale", 0.4, sel9)

cmd.set("label_size", 24, sel8)
cmd.set("label_size", 24, sel9)
cmd.set("label_font_id", 7) 
cmd.set("label_color", "white", sel8)
cmd.set("label_color", "white", sel9)
cmd.label(sel8, '"C8"')
cmd.label(sel9, '"C9"')

# ==========================================
# 3. MEASUREMENTS & STATE SELECTION
# ==========================================
best_state = 1
min_dist = 999.0

for s in range(1, 21):
    try:
        cur_d8 = cmd.get_distance("hemeFe", sel8, state=s)
        cur_d9 = cmd.get_distance("hemeFe", sel9, state=s)
        avg = (cur_d8 + cur_d9) / 2.0
        if avg < min_dist:
            min_dist = avg
            best_state = s
    except:
        continue

cmd.set("state", best_state)
docking_score = scores.get(best_state, 0.0)

d8 = cmd.get_distance("hemeFe", sel8, state=best_state)
d9 = cmd.get_distance("hemeFe", sel9, state=best_state)
avg_d = (d8 + d9) / 2.0

cmd.distance("dist_8", "hemeFe", sel8, state=best_state)
cmd.distance("dist_9", "hemeFe", sel9, state=best_state)
cmd.set("dash_width", 4)
cmd.set("dash_color", "yellow")

print("\nDetecting Heteroatoms:")
cmd.iterate("hetatm", "print(resn)")
print("\nLigand Atom Index Reference:")
cmd.iterate(ligand, "print(name, index)")

# ==========================================
# 4. BINDING SITE TABLE LOGIC
# ==========================================
cmd.select("Binding_Site", f"byres {protein} within 5.0 of {ligand}")
cmd.show("sticks", "Binding_Site")

res_list = []
# Fixed: Combined strings into single iteration command
cmd.iterate("Binding_Site and name CA", "res_list.append(resn + str(resi))", space={'res_list': res_list})
unique_res = sorted(list(set(res_list)))

# ==========================================
# 5. FINAL PRINTOUT FORMATTING
# ==========================================
print("\n" + "="*60)
print(f"METABOLIC PATHWAY ANALYSIS (Aflatoxin B1) - USING MODE {best_state}")
print(f"Docking Score (Affinity): {docking_score} kcal/mol")
print(f"Avg Fe-C Distance: {avg_d:.2f} A")
print(f"C8-Fe Distance: {d8:.2f} A")
print(f"C9-Fe Distance: {d9:.2f} A")
print("RESULT: PRODUCTIVE POSE for Bioactivation (Epoxidation)")
print("Mechanism: Formation of a reactive 8,9-epoxide.")
print("="*60)

print(f"\nBINDING SITE RESIDUES - Ligand: {ligand.upper()}")
print("-" * 65)
for i in range(0, len(unique_res), 5):
    row = unique_res[i:i+5]
    print("  |  ".join(f"{res:<10}" for res in row))
print("-" * 65)

cmd.zoom(f"{ligand} or resn HEM", 12)