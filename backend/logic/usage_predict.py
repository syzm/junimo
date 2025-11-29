import random

def predict_usage(features: dict):
    wl = features["workload_type"]

    if wl in ("web_latency", "api"):
        cpu_mean = random.uniform(0.15, 0.35)
        cpu_p95 = cpu_mean + random.uniform(0.15, 0.3)
        ram_mean = random.uniform(0.25, 0.45)
        ram_p95 = ram_mean + random.uniform(0.15, 0.25)
        gpu_mean = 0.0

    elif wl in ("batch", "etl"):
        cpu_mean = random.uniform(0.3, 0.6)
        cpu_p95 = cpu_mean + random.uniform(0.1, 0.2)
        ram_mean = random.uniform(0.4, 0.65)
        ram_p95 = ram_mean + random.uniform(0.1, 0.2)
        gpu_mean = 0.0

    elif wl == "ml_training":
        cpu_mean = random.uniform(0.4, 0.7)
        cpu_p95 = cpu_mean + random.uniform(0.15, 0.25)
        ram_mean = random.uniform(0.5, 0.8)
        ram_p95 = ram_mean + random.uniform(0.1, 0.2)
        gpu_mean = random.uniform(0.4, 0.85) if features["gpu_count"] > 0 else 0.0

    elif wl == "ml_inference":
        cpu_mean = random.uniform(0.2, 0.4)
        cpu_p95 = cpu_mean + random.uniform(0.1, 0.2)
        ram_mean = random.uniform(0.2, 0.4)
        ram_p95 = ram_mean + random.uniform(0.1, 0.2)
        gpu_mean = random.uniform(0.2, 0.5) if features["gpu_count"] > 0 else 0.0

    else:
        cpu_mean = 0.3
        cpu_p95 = 0.5
        ram_mean = 0.4
        ram_p95 = 0.6
        gpu_mean = 0.0

    return {
        "cpu_mean": round(cpu_mean, 3),
        "cpu_p95": round(cpu_p95, 3),
        "ram_mean": round(ram_mean, 3),
        "ram_p95": round(ram_p95, 3),
        "gpu_mean": round(gpu_mean, 3)
    }
