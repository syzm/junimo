from logic.profiles import machine_profiles

def recommend_machine(current_profile, usage):
    """
    Closest machine that meets p95 usage.
    """

    cpu_need = current_profile["vcpu"] * usage["cpu_p95"]
    ram_need = current_profile["mem_gb"] * usage["ram_p95"]
    gpu_need = 1 if usage["gpu_mean"] > 0.05 else 0

    candidates = []

    for p in machine_profiles:
        if p["vcpu"] >= cpu_need and p["mem_gb"] >= ram_need:
            if gpu_need == 0 or p["gpu_count"] >= gpu_need:
                candidates.append(p)

    if not candidates:
        return None

    best = sorted(candidates, key=lambda x: (x["vcpu"], x["mem_gb"]))[0]

    if best["type"] == current_profile["type"]:
        return None  

    return best