import re

MACHINE_RE = re.compile(r'machine_type\s*=\s*"([^"]+)"')
ZONE_RE = re.compile(r'zone\s*=\s*"([^"]+)"')

def parse_machine_type(hcl: str) -> str:
    m = MACHINE_RE.search(hcl)
    if not m:
        raise ValueError("Missing variable: machine_type")
    return m.group(1)

def parse_zone(hcl: str) -> str:
    m = ZONE_RE.search(hcl)
    if not m:
        raise ValueError("Missing variable: zone")
    return m.group(1)

def zone_to_region(zone: str) -> str:
    return "-".join(zone.split("-")[:2])

def region_to_continent(region: str) -> str:
    return region.split("-")[0]
