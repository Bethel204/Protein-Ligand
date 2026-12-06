from pymol import cmd

# ==========================================
# IDENTIFIERS
# ==========================================
protein = "Vero_CYP3A4_clean_final"
ligand  = "output"

c20_rank = 19   # C8
c14_rank = 13   # C9

cutoff = 4.0
n_modes = 20    

sel8 = f"{ligand} and rank {c20_rank}"
sel9 = f"{ligand} and rank {c14_rank}"

scores = {
    1: -16.3, 2: -16.1, 3: -15.8, 4: -15.3, 5: -15.2,
    6: -15.2, 7: -15.2, 8: -15.1, 9: -15.0, 10: -14.7,
    11: -14.7, 12: -14.6, 13: -14.5, 14: -14.5, 15: -14.1,
    16: -14.1, 17: -13.9, 18: -13.7, 19: -13.3, 20: -13.3
}

# Clean up previous runs to avoid overlapping data
cmd.delete("hemeFe")
cmd.delete("Dynamic_Residues")

# Create Heme Fe and ensure it stays visible across ALL states
cmd.create("hemeFe", f"{protein} and resn HEM and name FE")
cmd.set("all_states", 1, "hemeFe") 
# Show the full heme (porphyrin + Fe)
cmd.show("sticks", f"{protein} and resn HEM")   # show porphyrin as sticks
cmd.show("spheres", f"{protein} and resn HEM and name FE")  # Fe as sphere

# Color entire heme orange
cmd.color("orange", f"{protein} and resn HEM")  # both porphyrin and Fe
cmd.set("sphere_scale", 0.9, f"{protein} and resn HEM and name FE")


print("\n" + "="*110)
print("EPOXIDATION RESIDUES, AFFINITY, AND C8/C9–Fe DISTANCES FOR ALL MODES")
print("="*110)

# ==========================================
# PREP: Track if Dynamic_Residues was created
# ==========================================
dynamic_created = False

cmd.delete("Dynamic_Residues")

# ==========================================
# MAIN LOOP
# ==========================================
for s in range(1, n_modes + 1):

    cmd.set("state", s)

    tmp_sel = f"_tmp_{s}"
    tmp_lig = f"_lig_{s}"

    cmd.create(tmp_lig, ligand, s, s)

    cmd.select(tmp_sel,
               f"byres ({protein} and not resn HEM) within {cutoff} of "
               f"({tmp_lig} and (rank {c20_rank} or rank {c14_rank}))")

    # Only create state if residues exist
    if cmd.count_atoms(tmp_sel) > 0:

        if not dynamic_created:
            # First valid state creates the object
            cmd.create("Dynamic_Residues", tmp_sel)
            dynamic_created = True
        else:
            # Append later states correctly
            cmd.create("Dynamic_Residues", tmp_sel, 1, s)

    # Collect residue names for printing
    res_list = []
    cmd.iterate(f"{tmp_sel} and name CA",
                "res_list.append(resn + str(resi))",
                space={'res_list': res_list})

    residues = sorted(set(res_list))
    residues_str = ", ".join(residues) if residues else "None"

    # Distances
    try:
        d8 = cmd.get_distance("hemeFe", sel8, state=s)
        d9 = cmd.get_distance("hemeFe", sel9, state=s)
        avg_d = (d8 + d9) / 2
    except:
        d8 = d9 = avg_d = float('nan')

    affinity = scores.get(s, "N/A")

    print(f"Mode {s:>2} | Affinity: {affinity:<6} kcal/mol | "
          f"C8–Fe: {d8:>5.2f} Å | C9–Fe: {d9:>5.2f} Å | "
          f"Avg Dist: {avg_d:>5.2f} Å | Residues: {residues_str}")

    cmd.delete(tmp_sel)
    cmd.delete(tmp_lig)


# ==========================================
# DYNAMIC VISUALIZATION (UPDATES PER MODE)
# ==========================================

# Apply visuals to the dynamic object instead of a static selection
cmd.show("sticks", "Dynamic_Residues")
cmd.color("pink", "Dynamic_Residues")
cmd.label("Dynamic_Residues and name CA", "resn+resi")

# Visualize Heme and Reactive Atoms
cmd.show("spheres", "hemeFe")
cmd.color("magenta", "hemeFe")
cmd.set("sphere_scale", 0.6, "hemeFe")

cmd.show("spheres", sel8)
cmd.show("spheres", sel9)
cmd.color("red", sel8)
cmd.color("red", sel9)
cmd.set("sphere_scale", 0.4, sel8)
cmd.set("sphere_scale", 0.4, sel9)

cmd.label(sel8, '"C8"')
cmd.label(sel9, '"C9"')
cmd.label("hemeFe", '"Fe"')

# Distances update automatically because sel8/sel9 are multi-state
cmd.distance("dist_C8", "hemeFe", sel8)
cmd.distance("dist_C9", "hemeFe", sel9)
cmd.set("dash_width", 4)
cmd.set("dash_color", "yellow")

cmd.zoom(f"{ligand} or resn HEM", 12)