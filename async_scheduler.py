#!/usr/bin/env python3
"""Async task scheduler — Python Async Scheduler Studio.

Programmer Mortada / المبرمج مرتضى

Real asyncio scheduler: Semaphore concurrency limit, per-attempt
timeout (asyncio.wait_for), retries with doubling backoff, priority
ordering and a measured summary (elapsed vs sequential, speedup).

Usage:
    python3 async_scheduler.py
    python3 async_scheduler.py --concurrency 5 --timeout 1.2 --retries 2
    python3 async_scheduler.py --tasks tasks.json

tasks.json format (same as the web studio export):
    {"settings": {"conc": 3, "timeout": 0, "retries": 1, "backoff": 250},
     "tasks": [{"name": "fetch_users", "dur": 900, "pri": "high", "fail": false}]}
"""
import argparse
import asyncio
import json
import sys
import time

PRIORITY = {"high": 0, "normal": 1, "low": 2}

DEFAULT_TASKS = [
    {"name": "fetch_users", "dur": 900, "pri": "high", "fail": False},
    {"name": "fetch_orders", "dur": 1200, "pri": "high", "fail": False},
    {"name": "fetch_products", "dur": 700, "pri": "normal", "fail": False},
    {"name": "fetch_reviews", "dur": 1500, "pri": "normal", "fail": True},
    {"name": "fetch_inventory", "dur": 600, "pri": "normal", "fail": False},
    {"name": "fetch_pricing", "dur": 800, "pri": "low", "fail": False},
    {"name": "fetch_shipping", "dur": 1100, "pri": "low", "fail": False},
    {"name": "fetch_analytics", "dur": 1800, "pri": "low", "fail": False},
]


async def work(name, duration_ms, fail_first, attempt):
    await asyncio.sleep(duration_ms / 1000)
    if fail_first and attempt == 1:
        raise RuntimeError(f"{name} failed on first attempt (by design)")
    return name


async def run_task(sem, task, timeout_s, retries, backoff_s, results, t0):
    async with sem:  # only `concurrency` tasks run together
        wait_s = time.perf_counter() - t0
        started = time.perf_counter()
        for attempt in range(1, retries + 2):
            try:
                if timeout_s:
                    await asyncio.wait_for(
                        work(task["name"], task["dur"], task["fail"], attempt),
                        timeout_s,
                    )
                else:
                    await work(task["name"], task["dur"], task["fail"], attempt)
                results.append({
                    "name": task["name"],
                    "status": "done",
                    "wait_s": wait_s,
                    "run_s": time.perf_counter() - started,
                    "attempts": attempt,
                })
                print(f"OK   {task['name']} attempts={attempt} "
                      f"wait={wait_s:.2f}s")
                return
            except asyncio.TimeoutError:
                print(f"FAIL {task['name']} attempt={attempt}: "
                      f"timeout after {timeout_s}s")
                if attempt <= retries:
                    await asyncio.sleep(backoff_s * 2 ** (attempt - 1))
            except RuntimeError as exc:
                print(f"FAIL {task['name']} attempt={attempt}: {exc}")
                if attempt <= retries:
                    await asyncio.sleep(backoff_s * 2 ** (attempt - 1))
        results.append({
            "name": task["name"],
            "status": "failed",
            "wait_s": wait_s,
            "run_s": time.perf_counter() - started,
            "attempts": retries + 1,
        })


def task_sequential_s(task, timeout_s, retries, backoff_s):
    total = 0.0
    for attempt in range(1, retries + 2):
        if timeout_s and timeout_s * 1000 <= task["dur"]:
            total += timeout_s
        else:
            total += task["dur"] / 1000
            if not (task["fail"] and attempt == 1):
                break
        if attempt <= retries:
            total += backoff_s * 2 ** (attempt - 1)
    return total


async def main_async(tasks, concurrency, timeout_s, retries, backoff_s):
    sem = asyncio.Semaphore(concurrency)
    results = []
    ordered = sorted(tasks, key=lambda t: PRIORITY.get(t["pri"], 1))
    sequential_s = sum(task_sequential_s(t, timeout_s, retries, backoff_s)
                       for t in tasks)
    t0 = time.perf_counter()
    await asyncio.gather(*(
        run_task(sem, task, timeout_s, retries, backoff_s, results, t0)
        for task in ordered
    ))
    elapsed = time.perf_counter() - t0
    done = sum(1 for v in results if v["status"] == "done")
    avg_wait = (sum(v["wait_s"] for v in results) / len(results)
                if results else 0)
    print(f"\nDone {done}/{len(tasks)} in {elapsed:.2f}s "
          f"(sequential would be ~{sequential_s:.2f}s, "
          f"speedup x{(sequential_s / elapsed if elapsed else 0):.2f}, "
          f"avg wait {avg_wait:.2f}s, concurrency {concurrency})")
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--concurrency", type=int, default=None)
    parser.add_argument("--timeout", type=float, default=None,
                        help="per-attempt timeout in seconds (0 = off)")
    parser.add_argument("--retries", type=int, default=None)
    parser.add_argument("--backoff", type=float, default=None,
                        help="first retry wait in seconds, doubles each time")
    parser.add_argument("--tasks", help="JSON file exported from the web studio")
    args = parser.parse_args()

    tasks = DEFAULT_TASKS
    concurrency, timeout_s, retries, backoff_s = 3, None, 1, 0.25
    if args.tasks:
        try:
            with open(args.tasks, encoding="utf-8") as fh:
                data = json.load(fh)
            tasks = data["tasks"] if isinstance(data, dict) else data
            if not isinstance(tasks, list) or not tasks:
                raise ValueError("tasks must be a non-empty list")
            for t in tasks:
                t["name"] = str(t["name"])
                t["dur"] = min(10000, max(50, int(t["dur"])))
                t["pri"] = t.get("pri") if t.get("pri") in PRIORITY else "normal"
                t["fail"] = t.get("fail") is True
            settings = data.get("settings", {}) if isinstance(data, dict) else {}
            concurrency = int(settings.get("conc", concurrency))
            timeout_ms = int(settings.get("timeout", 0))
            timeout_s = timeout_ms / 1000 if timeout_ms > 0 else None
            retries = int(settings.get("retries", retries))
            backoff_s = int(settings.get("backoff", 250)) / 1000
        except (OSError, ValueError, KeyError, TypeError) as exc:
            print(f"Error reading tasks file: {exc}", file=sys.stderr)
            return 2
    # Explicit CLI flags override the JSON file.
    if args.concurrency is not None:
        concurrency = args.concurrency
    if args.timeout is not None:
        timeout_s = args.timeout if args.timeout > 0 else None
    if args.retries is not None:
        retries = args.retries
    if args.backoff is not None:
        backoff_s = args.backoff

    results = asyncio.run(main_async(
        tasks, max(1, concurrency),
        timeout_s if timeout_s and timeout_s > 0 else None,
        max(0, retries), max(0.0, backoff_s)))
    done = sum(1 for v in results if v["status"] == "done")
    return 0 if done == len(tasks) else 1


if __name__ == "__main__":
    sys.exit(main())
