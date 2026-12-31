import json, sys

def validate(pkt: dict) -> tuple[bool, str]:
    req = ["esmi_version", "esmi_cqi", "esmi_radius_mm", "esmi_slip_blanked_pct", "gate_status"]
    for k in req:
        if k not in pkt:
            return False, f"Missing required field: {k}"
    if pkt["esmi_version"] != "0.1":
        return False, "Unsupported esmi_version (expected 0.1)"
    cqi = float(pkt["esmi_cqi"])
    r = float(pkt["esmi_radius_mm"])
    slip = float(pkt["esmi_slip_blanked_pct"])
    if not (0.0 <= cqi <= 1.0):
        return False, "esmi_cqi out of bounds [0.0, 1.0]"
    if not (10.5 <= r <= 60.0):
        return False, "esmi_radius_mm out of bounds [10.5, 60.0]"
    if not (0.0 <= slip <= 100.0):
        return False, "esmi_slip_blanked_pct out of bounds [0.0, 100.0]"
    expected_gate = "PASS" if cqi >= 0.75 else "REJECT_AIR_GAP"
    if pkt["gate_status"] != expected_gate:
        return False, f"Gate mismatch: cqi={cqi} requires gate_status={expected_gate}"
    return True, f"VALID ESMI v0.1 PACKET | CQI={cqi:.2f} | R={r:.1f}mm | GATE={expected_gate}"

if __name__ == "__main__":
    path = sys.argv[1] if len(sys.argv) > 1 else "sample_packet.json"
    with open(path, "r", encoding="utf-8-sig") as f:
        ok, msg = validate(json.load(f))
    print(msg)
    sys.exit(0 if ok else 1)
