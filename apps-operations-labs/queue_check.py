"""Read-only triage of synthetic queue snapshots. Times are minutes relative to now."""
import json
from pathlib import Path

def assess(s):
    if s.get("output") is True:
        return "Check output version before retrying"
    if s.get("state") == "scheduled" and s.get("due_in",0)>0:
        return "Scheduled for later"
    if s.get("state") == "failed":
        return "Inspect first job error and compare a successful job"
    if s.get("state") != "waiting" or s.get("output") is not False:
        return "Collect missing job evidence"
    if s.get("worker_online") is False:
        return "Check worker availability and routing"
    if s.get("worker_online") is not True:
        return "Collect worker status"
    incoming,done,age=(s.get(k) for k in ("arrivals","completed","oldest_age"))
    if not all(type(v) is int and v>=0 for v in (incoming,done,age)):
        return "Collect valid interval counts and age"
    if done==0 and age>=15:
        return "Possible stall. Check queue state and assigned server"
    if incoming>done and done>0:
        return f"Processing, backlog growing by {incoming-done} per interval"
    return "Observe next interval and oldest job age"

if __name__ == "__main__":
    for row in json.loads(Path(__file__).with_name("cases.json").read_text()):
        print(row["id"], assess(row))
