"""A02 offline-only acquisition contract. No HTTP, secrets, or real data inputs."""
import argparse
from contextlib import contextmanager
from datetime import datetime, timedelta, timezone
import json
import os
from pathlib import Path
import sqlite3

from metricon import fixture, validate, METRICS

CAPABILITIES = ("live_acquisition", "real_derived_metrics", "real_history",
                "real_public_render", "upload", "scheduler")
LIMITS = {"channels": 60, "videos": 300, "search_requests_per_day": 20,
          "other_quota_units_per_day": 1000}
TTL = timedelta(days=7)  # conservative mock trial limit, not a policy determination
ENDPOINTS = {"channels.list": "other", "videos.list": "other", "search.list": "search", "playlistItems.list": "other"}
STAMP = "%Y-%m-%dT%H:%M:%SZ"


class Denied(ValueError):
    pass


class BudgetExceeded(ValueError):
    pass


def stamp(value):
    """Canonical whole-second UTC only, suitable for lexical SQL comparison."""
    if not isinstance(value, str):
        raise ValueError("invalid mock clock")
    try:
        t = datetime.strptime(value, STAMP).replace(tzinfo=timezone.utc)
    except ValueError:
        raise ValueError("invalid mock clock") from None
    if t.strftime(STAMP) != value:
        raise ValueError("invalid mock clock")
    return t


def check_config(config):
    if config.get("mode") != "fictional_fixture":
        raise Denied("only offline fixture mode is implemented")
    caps = config.get("capabilities")
    if not isinstance(caps, dict) or set(caps) != set(CAPABILITIES) or any(caps[k] is not False for k in CAPABILITIES):
        raise Denied("all real capabilities must be explicitly disabled")
    limits = config.get("limits")
    if not isinstance(limits, dict) or set(limits) != set(LIMITS):
        raise Denied("invalid pilot limit configuration")
    for k, ceiling in LIMITS.items():
        if type(limits[k]) is not int or not 1 <= limits[k] <= ceiling:
            raise Denied("pilot limit outside offline contract")
    return dict(limits)


def audit_event(action, count=0):
    """Allowlisted structured audit output; never echo payloads, paths or exceptions."""
    if action not in ("captured", "purged", "deleted", "budget_denied", "denied", "error", "inspected"):
        raise ValueError("invalid audit event")
    if type(count) is not int or count < 0:
        raise ValueError("invalid audit count")
    return {"mode": "fictional_fixture", "action": action, "count": count}


def normalize_counts(kind, counts):
    if kind not in METRICS or not isinstance(counts, dict) or not set(counts) <= set(METRICS[kind]):
        raise ValueError("invalid mock count schema")
    result = {k: counts.get(k) for k in METRICS[kind]}
    if any(v is not None and (type(v) is not int or not 0 <= v <= 2**63-1) for v in result.values()):
        raise ValueError("invalid mock count")
    return result


def batches(n):
    return (n+49)//50


def mock_snapshot(at, limits):
    """Only built-in synthetic observations may enter this storage."""
    stamp(at)
    rows = [r for r in fixture()["observations"] if r["observed_at"] == at]
    if not rows:
        raise ValueError("no fixture snapshot at this time")
    validate({"schema_version": 1, "mode": "fictional_fixture", "observations": rows})
    for kind in METRICS:
        if sum(r["kind"] == kind for r in rows) > limits[kind+"s"]:
            raise Denied("fixture exceeds entity ceiling")
    return rows


class Store:
    def __init__(self, path, config):
        self.limits = check_config(config)
        path = Path(path)
        # Restrict storage to a caller-selected local file. No arbitrary API payload import.
        # Owner-only new file; directory permissions and OS security still matter.
        if path.is_symlink():
            raise Denied("symlink database denied")
        fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600) if not path.exists() else None
        if fd is not None:
            os.close(fd)
        self.db = sqlite3.connect(path, isolation_level=None)
        self.db.execute("PRAGMA secure_delete=ON")
        self.db.execute("PRAGMA journal_mode=DELETE")
        self.db.executescript("""
            CREATE TABLE IF NOT EXISTS mock_clock(id INTEGER PRIMARY KEY CHECK(id=1), at TEXT NOT NULL);
            CREATE TABLE IF NOT EXISTS observations(
                kind TEXT NOT NULL, entity TEXT NOT NULL, parent TEXT,
                at TEXT NOT NULL, expires TEXT NOT NULL, cohort TEXT NOT NULL, counts TEXT NOT NULL,
                PRIMARY KEY(kind,entity,at));
            CREATE TABLE IF NOT EXISTS usage(
                day TEXT NOT NULL, bucket TEXT NOT NULL, used INTEGER NOT NULL,
                PRIMARY KEY(day,bucket));
        """)

    def close(self):
        self.db.close()

    def __enter__(self):
        return self

    def __exit__(self, *args):
        self.close()

    @contextmanager
    def transaction(self):
        self.db.execute("BEGIN IMMEDIATE")
        try:
            yield
        except BaseException:
            self.db.rollback()
            raise
        else:
            self.db.commit()

    def _advance(self, now):
        t = stamp(now)
        row = self.db.execute("SELECT at FROM mock_clock WHERE id=1").fetchone()
        if row and now < row[0]:
            raise Denied("mock clock cannot move backwards")
        self.db.execute("INSERT OR REPLACE INTO mock_clock VALUES(1,?)", (now,))
        n = self.db.execute("DELETE FROM observations WHERE expires<=?", (now,)).rowcount
        # Quota totals contain no entity IDs or credentials; expire after the mock window.
        self.db.execute("DELETE FROM usage WHERE day<?", ((t-TTL).date().isoformat(),))
        return n

    def purge(self, now):
        with self.transaction():
            return self._advance(now)

    def reserve(self, endpoint, calls, now):
        """Persist attempted mock requests, before their response, across restarts.
        UTC day is a simulation choice, not a claim about provider quota reset.
        No refund on a simulated response failure.
        """
        if endpoint not in ENDPOINTS or type(calls) is not int or calls <= 0:
            raise Denied("unknown mock request")
        bucket = ENDPOINTS[endpoint]
        key = "search_requests_per_day" if bucket == "search" else "other_quota_units_per_day"
        denied = False
        with self.transaction():
            self._advance(now)
            day = now[:10]
            row = self.db.execute("SELECT used FROM usage WHERE day=? AND bucket=?", (day,bucket)).fetchone()
            used = row[0] if row else 0
            if used+calls > self.limits[key]:
                denied = True
            else:
                self.db.execute("INSERT OR REPLACE INTO usage VALUES(?,?,?)", (day,bucket,used+calls))
        if denied:
            raise BudgetExceeded("mock daily budget exhausted")
        return used+calls

    def capture(self, at, now):
        observed = stamp(at)
        current = stamp(now)
        if observed > current or observed+TTL <= current:
            raise Denied("snapshot outside mock retention window")
        rows = mock_snapshot(at, self.limits)
        # Reserve the entire statistics batch atomically; both list endpoints cost
        # one mock unit per batch of up to 50. No search or uploads needed.
        calls = sum(batches(sum(r["kind"] == k for r in rows)) for k in METRICS)
        self.reserve("channels.list", calls, now)
        with self.transaction():
            self._advance(now)
            for r in rows:
                counts = normalize_counts(r["kind"],r["counts"])
                self.db.execute("INSERT INTO observations VALUES(?,?,?,?,?,?,?) ON CONFLICT(kind,entity,at) DO NOTHING",
                    (r["kind"],r["id"],r.get("channel_id"),at,(observed+TTL).strftime(STAMP),
                     r["cohort"],json.dumps(counts,sort_keys=True)))
        return len(rows)  # observed count, not number of inserted records

    def read(self, now):
        with self.transaction():
            self._advance(now)
            result = []
            for kind,entity,parent,at,cohort,counts in self.db.execute(
                "SELECT kind,entity,parent,at,cohort,counts FROM observations ORDER BY at,kind,entity"):
                row = dict(kind=kind,id=entity,observed_at=at,cohort=cohort,counts=json.loads(counts))
                if parent is not None:
                    row["channel_id"] = parent
                result.append(row)
        doc = dict(schema_version=1,mode="fictional_fixture",observations=result)
        if result:
            validate(doc)
        return doc

    def delete_entity(self, entity, now):
        # IDs cannot contain user-supplied names, tokens or arbitrary strings.
        known = {r["id"] for r in fixture()["observations"]}
        if entity not in known:
            raise Denied("unknown fictional entity")
        with self.transaction():
            self._advance(now)
            return self.db.execute("DELETE FROM observations WHERE entity=? OR parent=?", (entity,entity)).rowcount

    def usage(self, now):
        with self.transaction():
            self._advance(now)
            return dict(self.db.execute("SELECT bucket,used FROM usage WHERE day=?", (now[:10],)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("database", type=Path)
    parser.add_argument("--config", type=Path, default=Path("config/pilot.json"))
    parser.add_argument("--now", required=True)
    sub = parser.add_subparsers(dest="command", required=True)
    cap = sub.add_parser("capture")
    cap.add_argument("--at", required=True)
    sub.add_parser("inspect")
    sub.add_parser("purge")
    delete = sub.add_parser("delete")
    delete.add_argument("entity")
    args = parser.parse_args()
    try:
        config = json.loads(args.config.read_text())
        with Store(args.database,config) as store:
            if args.command == "capture":
                event = audit_event("captured",store.capture(args.at,args.now))
            elif args.command == "purge":
                event = audit_event("purged",store.purge(args.now))
            elif args.command == "delete":
                event = audit_event("deleted",store.delete_entity(args.entity,args.now))
            else:
                event = audit_event("inspected",len(store.read(args.now)["observations"]))
            event["mock_usage"] = store.usage(args.now)
        print(json.dumps(event,sort_keys=True))
    except (Denied, BudgetExceeded, ValueError, TypeError, AttributeError, OSError, sqlite3.Error):
        # Deliberately do not print the original exception or its arguments.
        print(json.dumps(audit_event("error")))
        raise SystemExit(2) from None


if __name__ == "__main__":
    main()
