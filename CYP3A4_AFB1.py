from pymol import cmd

# ==========================================
# 1. IDENTIFIERS
# ==========================================
c8_rank = 19
c9_rank = 13

protein = "Vero_CYP3A4_clean_final"
ligand  = "output"

cutoff = 5.0   # Å for reactive pocket

cmd.delete("dist_*")
cmd.delete("BS_mode_*")
cmd.delete("hemeFe")


# ==========================================
# HEME IRON
# ==========================================
cmd.create("hemeFe", f"{protein} and resn HEM and name FE")
cmd.show("spheres", "hemeFe")
cmd.color("orange", "hemeFe")
cmd.set("sphere_scale", 0.6, "hemeFe")


# ==========================================
# REACTIVE CARBONS (C8–C9)
# ==========================================
sel8 = f"{ligand} and rank {c8_rank}"
sel9 = f"{ligand} and rank {c9_rank}"

cmd.show("spheres", sel8)
cmd.show("spheres", sel9)
cmd.color("yellow", sel8)
cmd.color("yellow", sel9)

cmd.label(sel8, '"C8"')
cmd.label(sel9, '"C9"')


# ==========================================
# MULTI-MODE REACTIVE RESIDUE ANALYSIS
# ==========================================
print("\n" + "="*70)
print("C8–C9 EPOXIDATION REACTIVE POSE ANALYSIS (TOP 5 MODES)")
print("="*70)

for mode in range(1, 6):

    # distances
    d8 = cmd.get_distance("hemeFe", sel8, state=mode)
    d9 = cmd.get_distance("hemeFe", sel9, state=mode)

    cmd.distance(f"dist_m{mode}_Fe_C8", "hemeFe", sel8, state=mode)
    cmd.distance(f"dist_m{mode}_Fe_C9", "hemeFe", sel9, state=mode)

    # select residues only near C8/C9
    mode_sel = f"BS_mode_{mode}"

    cmd.select(
        mode_sel,
        f"byres ({protein} within 5.0 of (({sel8}) or ({sel9})))",
        state=mode
    )

    
    model = cmd.get_model(f"{mode_sel} and name CA", state=mode)

    residues = []
    for atom in model.atom:
        residues.append(atom.resn + atom.resi)

    unique_res = sorted(set(residues))

    # print
    print(f"\nMODE {mode}")
    print(f"Fe–C8 = {d8:.2f} Å   |   Fe–C9 = {d9:.2f} Å")
    print("Reactive residues:")
    for r in unique_res:
        print("  ", r)
    print("-"*50)
