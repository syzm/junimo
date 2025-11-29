machine_profiles = [
    {"type": "e2-standard-2",   "vcpu": 2,  "mem_gb": 8,  "gpu_count": 0, "gpu_type": None},
    {"type": "e2-standard-4",   "vcpu": 4,  "mem_gb": 16, "gpu_count": 0, "gpu_type": None},
    {"type": "e2-standard-8",   "vcpu": 8,  "mem_gb": 32, "gpu_count": 0, "gpu_type": None},
    {"type": "n2-standard-4",   "vcpu": 4,  "mem_gb": 16, "gpu_count": 0, "gpu_type": None},
    {"type": "n2-standard-8",   "vcpu": 8,  "mem_gb": 32, "gpu_count": 0, "gpu_type": None},

    {"type": "e2-highmem-2",    "vcpu": 2,  "mem_gb": 16, "gpu_count": 0, "gpu_type": None},
    {"type": "n2-highmem-4",    "vcpu": 4,  "mem_gb": 32, "gpu_count": 0, "gpu_type": None},

    {"type": "g2-standard-4",   "vcpu": 4,  "mem_gb": 16, "gpu_count": 1, "gpu_type": "nvidia-tesla-t4"},
    {"type": "g2-standard-8",   "vcpu": 8,  "mem_gb": 32, "gpu_count": 1, "gpu_type": "nvidia-tesla-t4"},
    {"type": "a2-highgpu-1g",   "vcpu": 12, "mem_gb": 85, "gpu_count": 1, "gpu_type": "nvidia-a100"}
]

def lookup_profile(machine_type: str):
    for p in machine_profiles:
        if p["type"] == machine_type:
            return p
    raise ValueError(f"No such {machine_type}")