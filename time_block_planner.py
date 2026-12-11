#!/usr/bin/env python3
"""Time Block Planner - divide the day into focused blocks, find free time.
Usage: python3 time_block_planner.py --demo | add "Deep work" 09:00 11:00 | blocks | free
"""
import argparse, json, os
DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "blocks.json")
DAY_START, DAY_END = "06:00", "22:00"
def load():
    if os.path.exists(DATA):
        with open(DATA) as f: return json.load(f)
    return []
def save(items):
    with open(DATA, "w") as f: json.dump(items, f, indent=2)
def mins(t):
    h, m = map(int, t.split(":")); return h*60+m
def fmt(total): return f"{total//60:02d}:{total%60:02d}"
def add_block(title, start, end, category="focus"):
    items = load()
    if mins(end) <= mins(start): print("End time must be after start time."); return False
    for b in items:
        if mins(start) < mins(b["end"]) and mins(end) > mins(b["start"]):
            print(f"OVERLAP: '{title}' clashes with '{b['title']}' ({b['start']}-{b['end']})."); return False
    items.append({"title": title, "start": start, "end": end, "category": category})
    items.sort(key=lambda b: b["start"]); save(items)
    print(f"Block added: {start}-{end}  {title} ({category})"); return True
def show_blocks():
    items = load()
    if not items: print("No time blocks yet."); return
    total = sum(mins(b["end"])-mins(b["start"]) for b in items)
    print("Your Time Blocks"); print("-" * 50)
    for b in items:
        dur = mins(b["end"])-mins(b["start"])
        print(f"{b['start']}-{b['end']}  ({dur} min)  {b['title']}  [{b['category']}]")
    print("-" * 50); print(f"Planned time: {total} min ({total//60}h {total%60}m)")
def show_free():
    items = sorted(load(), key=lambda b: b["start"]); cursor = mins(DAY_START)
    print(f"Free time between {DAY_START} and {DAY_END}:")
    found = False
    for b in items:
        if mins(b["start"]) > cursor:
            print(f"  {fmt(cursor)}-{b['start']}  ({mins(b['start'])-cursor} min free)"); found = True
        cursor = max(cursor, mins(b["end"]))
    if cursor < mins(DAY_END):
        print(f"  {fmt(cursor)}-{DAY_END}  ({mins(DAY_END)-cursor} min free)"); found = True
    if not found: print("  No free time — the whole day is blocked.")
def demo():
    if os.path.exists(DATA): os.remove(DATA)
    add_block("Morning study", "07:00", "09:00", "study")
    add_block("Deep work - coding", "09:30", "11:30", "focus")
    add_block("Lunch + walk", "13:00", "14:00", "break")
    add_block("Gym", "17:00", "18:00", "health")
    show_blocks(); show_free()
def interactive():
    while True:
        print("\n--- Time Block Planner ---")
        print("1. View blocks  2. Add block  3. Free time  4. Exit")
        c = input("Choose: ").strip()
        if c == "1": show_blocks()
        elif c == "2":
            t = input("Block name: ").strip(); s = input("Start HH:MM: ").strip(); e = input("End HH:MM: ").strip()
            cat = input("Category [focus]: ").strip() or "focus"
            if t: add_block(t, s, e, cat)
        elif c == "3": show_free()
        elif c == "4": break
        else: print("Choose 1-4.")
def main():
    p = argparse.ArgumentParser(description="Time Block Planner")
    p.add_argument("--demo", action="store_true")
    p.add_argument("cmd", nargs="?", choices=["add", "blocks", "free"])
    p.add_argument("args", nargs="*")
    a = p.parse_args()
    if a.demo: demo()
    elif a.cmd == "add" and len(a.args) >= 3: add_block(a.args[0], a.args[1], a.args[2], a.args[3] if len(a.args) > 3 else "focus")
    elif a.cmd == "blocks": show_blocks()
    elif a.cmd == "free": show_free()
    else: interactive()
if __name__ == "__main__": main()
