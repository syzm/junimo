from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from logic.parse_tf import parse_machine_type, parse_zone, zone_to_region, region_to_continent
from logic.profiles import lookup_profile
from logic.usage_predict import predict_usage
from logic.region_groups import regions_for_continent
from logic.carbon import estimate_carbon, REGION_DATA
from logic.machine_recommend import recommend_machine

app = FastAPI()

class FullAnalysisRequest(BaseModel):
    terraform_hcl: str
    workload_type: str
    env: str
    continent: str

@app.post("/full-analysis")
def full_analysis(req: FullAnalysisRequest):

    # -----------------------------
    # 1) Parse Terraform
    # -----------------------------
    machine_type = parse_machine_type(req.terraform_hcl)
    zone = parse_zone(req.terraform_hcl)
    region_current = zone_to_region(zone)
    
    profile = lookup_profile(machine_type)

    continent = req.continent.lower()

    # -----------------------------
    # 2) Predict usage for CURRENT machine
    # -----------------------------
    features_current = {
        "machine_type": machine_type,
        "vcpu": profile["vcpu"],
        "mem_gb": profile["mem_gb"],
        "gpu_count": profile["gpu_count"],
        "gpu_type": profile["gpu_type"],
        "workload_type": req.workload_type,
        "labels_env": req.env
    }

    usage_current = predict_usage(features_current)

    # -----------------------------
    # 3) Carbon footprint in CURRENT region
    # -----------------------------
    carbon_current = estimate_carbon(
        profile["vcpu"],
        profile["mem_gb"],
        profile["gpu_count"],
        usage_current,
        region_current
    )

    # -----------------------------
    # 4) Region recommendations
    # -----------------------------
    cont_regions = regions_for_continent(continent)
    cont_list = []
    for r in cont_regions:
        c = estimate_carbon(profile["vcpu"], profile["mem_gb"], profile["gpu_count"], usage_current, r)
        cont_list.append({"region": r, "co2_hour": c["carbon"]["co2_hour"]})
    cont_list.sort(key=lambda x: x["co2_hour"])

    # global ranking
    global_list = []
    for r in REGION_DATA.keys():
        c = estimate_carbon(profile["vcpu"], profile["mem_gb"], profile["gpu_count"], usage_current, r)
        global_list.append({"region": r, "co2_hour": c["carbon"]["co2_hour"]})
    global_list.sort(key=lambda x: x["co2_hour"])

    # -----------------------------
    # 5) MACHINE RIGHTSIZING
    # -----------------------------
    recommended_machine = recommend_machine(profile, usage_current)

    machine_rec_output = None

    if recommended_machine:

        # -----------------------------
        # 6) Predict usage for RECOMMENDED machine
        # -----------------------------
        features_new = {
            "machine_type": recommended_machine["type"],
            "vcpu": recommended_machine["vcpu"],
            "mem_gb": recommended_machine["mem_gb"],
            "gpu_count": recommended_machine["gpu_count"],
            "gpu_type": recommended_machine["gpu_type"],
            "workload_type": req.workload_type,
            "labels_env": req.env
        }

        usage_new = predict_usage(features_new)

        # Carbon for new machine (in same region)
        carbon_new = estimate_carbon(
            recommended_machine["vcpu"],
            recommended_machine["mem_gb"],
            recommended_machine["gpu_count"],
            usage_new,
            region_current
        )

        machine_rec_output = {
            "current_machine": profile,
            "recommended_machine": recommended_machine,
            "usage_current_machine": usage_current,
            "usage_new_machine": usage_new,
            "carbon_current_machine": carbon_current,
            "carbon_new_machine": carbon_new,
            "carbon_saving_percent": 1 - (
                carbon_new["carbon"]["co2_hour"] /
                carbon_current["carbon"]["co2_hour"]
            )
        }

    # -----------------------------
    # 7) FINAL RESPONSE
    # -----------------------------
    return {
        "parsed": {
            "machine_type": machine_type,
            "zone": zone,
            "region": region_current,
            "continent": continent
        },
        "usage_current": usage_current,
        "carbon_current": carbon_current,
        "best_regions_on_continent": cont_list[:3],
        "best_regions_global": global_list[:3],
        "machine_rightsizing": machine_rec_output
    }