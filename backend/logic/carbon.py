import json
import os

DATA_FILE = os.path.join(os.path.dirname(__file__), "..", "data", "region_carbon.json")
with open(DATA_FILE) as f:
    RAW = json.load(f)

REGION_DATA = {}
for r, d in RAW.items():
    grid_kg = d["grid"] / 1000
    cfe = d["cfe"]
    eff = grid_kg * (1 - cfe)
    REGION_DATA[r] = {
        "cfe": cfe,
        "grid_kg": grid_kg,
        "effective_ci": eff
    }

def effective_ci(region):
    return REGION_DATA[region]["effective_ci"]

def calc_resource_hours(vcpu, mem_gb, gpu_count, usage):
    return {
        "cpu_core_h": vcpu * usage["cpu_mean"],
        "ram_gb_h": mem_gb * usage["ram_mean"],
        "gpu_h": gpu_count * usage["gpu_mean"]
    }

def calc_energy(h, K_CPU=0.05, K_RAM=0.005, K_GPU=0.2):
    e = h["cpu_core_h"] * K_CPU + h["ram_gb_h"] * K_RAM + h["gpu_h"] * K_GPU
    return {"E_hour": e, "E_day": e * 24}

def calc_co2(energy, region):
    ci = effective_ci(region)
    c = energy["E_hour"] * ci
    return {"ci_effective": ci, "co2_hour": c, "co2_day": c * 24}

def estimate_carbon(vcpu, mem_gb, gpu_count, usage, region):
    h = calc_resource_hours(vcpu, mem_gb, gpu_count, usage)
    e = calc_energy(h)
    c = calc_co2(e, region)
    return {"resource_hours": h, "energy": e, "carbon": c}
