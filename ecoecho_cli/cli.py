import argparse
from datetime import datetime, timedelta
from typing import List

from src.storage import read_store, write_store


def add_habit(name: str, unit: float) -> None:
    db = read_store()
    habits: List[dict] = db.get("habits", [])
    if any(h.get("name") == name for h in habits):
        return
    habits.append({"name": name, "unit_co2_saving": float(unit)})
    db["habits"] = habits
    write_store(db)


def done(name: str, count: int, note: str | None = None) -> None:
    db = read_store()
    if name not in [h["name"] for h in db.get("habits", [])]:
        raise SystemExit(f"habit not found: {name}")
    db.setdefault("logs", []).append({
        "habit": name,
        "ts": datetime.utcnow().isoformat(),
        "count": int(count),
        "note": note,
    })
    write_store(db)


def stat(days: int = 7) -> str:
    db = read_store()
    habits = {h["name"]: h["unit_co2_saving"] for h in db.get("habits", [])}
    cutoff = datetime.utcnow() - timedelta(days=days)
    total = 0.0
    n = 0
    for log in db.get("logs", []):
        try:
            ts = datetime.fromisoformat(log["ts"])  # naive
        except Exception:
            continue
        if ts >= cutoff:
            n += 1
            total += habits.get(log["habit"], 0.0) * int(float(log.get("count", 1)))
    return f"CO2 saving (last {days}d): {total:.2f} kg (entries: {n})"


def main() -> None:
    p = argparse.ArgumentParser(prog="eco", description="EcoEcho CLI")
    sub = p.add_subparsers(dest="cmd", required=True)

    a = sub.add_parser("add", help="add a habit")
    a.add_argument("name")
    a.add_argument("unit", type=float, help="kg CO2 saved per action")

    d = sub.add_parser("done", help="log one action (打卡)")
    d.add_argument("name")
    d.add_argument("count", type=float, nargs="?", default=1)
    d.add_argument("--note")

    s = sub.add_parser("stat", help="show recent saving (近几日统计)")
    s.add_argument("--days", type=int, default=7)

    args = p.parse_args()
    if args.cmd == "add":
        add_habit(args.name, args.unit)
    elif args.cmd == "done":
        done(args.name, args.count, args.note)
    elif args.cmd == "stat":
        print(stat(args.days))


if __name__ == "__main__":
    main()
