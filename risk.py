from datetime import datetime, timezone
def assess_water_level(value:float, watch:float, warning:float, critical:float, received_at:datetime, stale_seconds:int):
    now=datetime.now(timezone.utc)
    ts=received_at if received_at.tzinfo else received_at.replace(tzinfo=timezone.utc)
    age=max(0,(now-ts).total_seconds())
    if age>stale_seconds: return {"level":"unknown","explanation":"Latest reading is stale; risk cannot be assessed from it.","freshness":"stale"}
    if value>=critical: level="critical"
    elif value>=warning: level="warning"
    elif value>=watch: level="watch"
    else: level="normal"
    return {"level":level,"explanation":f"Valid water-level reading {value:g} cm compared with this station's configured thresholds ({watch:g}/{warning:g}/{critical:g} cm). This is a rule-based status, not a flood prediction or official warning.","freshness":"fresh"}
