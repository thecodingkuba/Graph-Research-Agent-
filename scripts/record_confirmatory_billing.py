"""Record posted compute charges for the specific experiment applications after shutdown."""

from datetime import datetime, timezone
from decimal import Decimal
from pathlib import Path
import json
import subprocess

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "agent_outputs/confirmatory-20261209"


def read(p):
    return json.loads(p.read_text())


def cli(args):
    return json.loads(subprocess.check_output(["modal", *args], text=True))


def main():
    records = {
        read(p)["app_id"]: dict(receipt=p.name, **read(p))
        for p in OUT.glob("*receipt.json")
        if "app_id" in read(p)
    }
    assert (OUT / "online-completion.json").is_file() and len(records) >= 6
    apps = {a["App ID"]: a for a in cli(["app", "list", "--json"]) if a["App ID"] in records}
    assert set(apps) == set(records)
    for a in apps.values():
        if a["State"] != "stopped" or int(a["Tasks"]):
            raise ValueError("A study app is still active")
    start = datetime.fromisoformat(read(OUT / "protocol.json")["start_local"])
    rows = cli(
        ["billing", "report", "--start", start.astimezone(timezone.utc).strftime("%Y-%m-%d"), "--json"]
    )
    # An open billing day can be absent from date-based daily rollups.
    today = cli(["billing", "report", "--for", "today", "--json"])
    by_interval = {
        (r["Object ID"], r["Environment"], r["Interval Start"]): r for r in [*rows, *today]
    }
    charges = {}
    for r in by_interval.values():
        key = r["Object ID"]
        if key in records:
            charges[key] = charges.get(key, Decimal(0)) + Decimal(r["Cost"])
    for aid in records.keys() - charges.keys():
        if "failed-startup" not in records[aid]["receipt"]:
            raise ValueError("Awaiting a posted compute line " + aid)
    previous = Decimal(read(ROOT / "agent_outputs/scaled-selector-20261209/billing.json")["combined_usd"])
    new = sum(charges.values(), Decimal(0))
    total = previous + new
    if total >= 70:
        raise ValueError("Reported compute exceeded budget")
    end = max(datetime.fromisoformat(a["Stopped at"]) for a in apps.values())
    if (end - start).total_seconds() >= 5 * 3600:
        raise ValueError("Exceeded duration")
    detail = [
        dict(
            app_id=id,
            receipt=row["receipt"],
            state=apps[id]["State"],
            tasks=int(apps[id]["Tasks"]),
            reported_cost=str(charges[id]) if id in charges else None,
            stopped=apps[id]["Stopped at"],
        )
        for id, row in sorted(records.items())
    ]
    result = dict(
        checked_utc=datetime.now(timezone.utc).isoformat(),
        start_local=start.isoformat(),
        last_app_stopped=end.isoformat(),
        minutes_until_compute_complete=round((end - start).total_seconds() / 60, 2),
        new_usd=f"{new:.2f}",
        combined_usd=f"{total:.2f}",
        new_unrounded=str(new),
        combined_unrounded=str(total),
        previous_posted=str(previous),
        apps=detail,
        note="Posted Modal application compute at verification time. Earlier comparison includes the previous 17.03681983 USD. Local machine time is excluded.",
    )
    (OUT / "billing.json").write_text(json.dumps(result, indent=2) + "\n")


if __name__ == "__main__":
    main()
