#!/usr/bin/env python3
"""
HOME FAMILY MANAGER - CLI Version
Run: python3 home_manager.py
Data saved in: home_data.json (same folder)
"""

import json, os, sys, datetime

DATA_FILE = "home_data.json"

# ── Colors for terminal ──
class C:
    RESET  = "\033[0m"
    BOLD   = "\033[1m"
    GREEN  = "\033[92m"
    RED    = "\033[91m"
    YELLOW = "\033[93m"
    BLUE   = "\033[94m"
    CYAN   = "\033[96m"
    MAGENTA= "\033[95m"
    WHITE  = "\033[97m"
    DIM    = "\033[2m"

def clr(text, color): return f"{color}{text}{C.RESET}"
def bold(text):       return f"{C.BOLD}{text}{C.RESET}"
def header(title):
    w = 60
    print("\n" + clr("═" * w, C.BLUE))
    print(clr(f"  🏠  {title.upper()}", C.CYAN + C.BOLD))
    print(clr("═" * w, C.BLUE))

def subheader(title):
    print("\n" + clr(f"  ── {title} ──", C.YELLOW + C.BOLD))

def fmt_inr(amount):
    try:
        return f"₹{float(amount):,.2f}"
    except:
        return "₹0.00"

def today():
    return datetime.date.today().strftime("%Y-%m-%d")

def now_dt():
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M")

def uid():
    import random, time
    return hex(int(time.time()*1000))[-6:] + hex(random.randint(0,65535))[2:]

def pause():
    input(clr("\n  Press Enter to continue...", C.DIM))

# ── Data ──
def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE) as f:
            return json.load(f)
    return {"members":[], "earnings":[], "expenses":[], "lending":[], "tasks":[], "shopping":[]}

def save(data):
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=2)

def pick_member(data, prompt="Select member"):
    if not data["members"]:
        print(clr("  ⚠  No members. Add a member first!", C.RED))
        return None
    print()
    for i, m in enumerate(data["members"], 1):
        print(f"  {clr(str(i), C.CYAN)}.  {m['name']}  {clr('('+m['role']+')', C.DIM)}")
    while True:
        try:
            ch = int(input(clr(f"\n  {prompt} (number): ", C.YELLOW)))
            if 1 <= ch <= len(data["members"]):
                return data["members"][ch-1]["name"]
        except (ValueError, KeyboardInterrupt):
            pass
        print(clr("  Invalid choice", C.RED))

def pick_option(prompt, options):
    print()
    for i, o in enumerate(options, 1):
        print(f"  {clr(str(i), C.CYAN)}.  {o}")
    while True:
        try:
            ch = int(input(clr(f"\n  {prompt} (number): ", C.YELLOW)))
            if 1 <= ch <= len(options):
                return options[ch-1]
        except (ValueError, KeyboardInterrupt):
            pass
        print(clr("  Invalid", C.RED))

def inp(prompt, default=""):
    val = input(clr(f"  {prompt}: ", C.WHITE)).strip()
    return val if val else default

def inp_amount(prompt):
    while True:
        try:
            val = float(input(clr(f"  {prompt} (₹): ", C.WHITE)).strip() or "0")
            if val >= 0:
                return val
        except (ValueError, KeyboardInterrupt):
            pass
        print(clr("  Enter a valid number", C.RED))

# ══════════════════════════════════════════
#  MEMBERS
# ══════════════════════════════════════════
def members_menu(data):
    while True:
        header("Family Members")
        if data["members"]:
            print()
            for m in data["members"]:
                earned = sum(float(e["amount"]) for e in data["earnings"] if e["member"]==m["name"])
                spent  = sum(float(e["amount"]) for e in data["expenses"] if e["member"]==m["name"])
                tasks  = [t for t in data["tasks"] if t["member"]==m["name"]]
                done   = sum(1 for t in tasks if t["done"])
                print(f"  {clr('●', C.GREEN)} {bold(m['name'])}  {clr('('+m['role']+')', C.DIM)}  {clr(m.get('occupation',''), C.DIM)}")
                print(f"      Earned: {clr(fmt_inr(earned), C.GREEN)}  Spent: {clr(fmt_inr(spent), C.RED)}  Tasks: {done}/{len(tasks)}")
                if m.get("phone"): print(f"      Phone: {clr(m['phone'], C.DIM)}")
                print()
        else:
            print(clr("\n  No members yet.", C.DIM))

        print(f"\n  {clr('1', C.CYAN)}.  Add Member")
        print(f"  {clr('2', C.CYAN)}.  Delete Member")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Family Member")
            name = inp("Full Name")
            if not name: continue
            role = pick_option("Role", ["Father","Mother","Son","Daughter","Grandfather","Grandmother","Uncle","Aunt","Other"])
            age  = inp("Age", "")
            occ  = inp("Occupation", "")
            phone= inp("Phone", "")
            data["members"].append({"id":uid(),"name":name,"role":role,"age":age,"occupation":occ,"phone":phone,"joined":today()})
            save(data)
            print(clr(f"\n  ✓  {name} added!", C.GREEN))
            pause()

        elif ch == "2":
            name = pick_member(data, "Delete which member?")
            if name:
                confirm = inp(f"  Delete {name}? (yes/no)", "no")
                if confirm.lower() == "yes":
                    data["members"] = [m for m in data["members"] if m["name"] != name]
                    save(data)
                    print(clr(f"\n  ✓  {name} removed", C.GREEN))
                    pause()
        elif ch == "0":
            break

# ══════════════════════════════════════════
#  EARNINGS
# ══════════════════════════════════════════
def earnings_menu(data):
    while True:
        header("Earnings")
        total = sum(float(e["amount"]) for e in data["earnings"])
        today_earn = sum(float(e["amount"]) for e in data["earnings"] if e["date"]==today())
        print(f"\n  Total Earnings : {clr(fmt_inr(total), C.GREEN)}")
        print(f"  Today          : {clr(fmt_inr(today_earn), C.GREEN)}")

        if data["earnings"]:
            subheader("Recent Entries")
            for e in reversed(data["earnings"][-10:]):
                print(f"  {clr(e['date'], C.DIM)}  {e['member']:<15} {clr(fmt_inr(e['amount']), C.GREEN):<14}  {e['source']}  {clr(e.get('note',''), C.DIM)}")

        print(f"\n  {clr('1', C.CYAN)}.  Add Earning")
        print(f"  {clr('2', C.CYAN)}.  View All")
        print(f"  {clr('3', C.CYAN)}.  Delete Entry")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Earning")
            member = pick_member(data)
            if not member: pause(); continue
            amount = inp_amount("Amount")
            source = pick_option("Source", ["Salary","Business","Freelance","Rent","Interest","Gift","Other"])
            date   = inp(f"Date (YYYY-MM-DD)", today())
            note   = inp("Note (optional)", "")
            data["earnings"].append({"id":uid(),"member":member,"amount":amount,"source":source,"date":date,"note":note})
            save(data)
            print(clr(f"\n  ✓  Earning of {fmt_inr(amount)} saved for {member}!", C.GREEN))
            pause()

        elif ch == "2":
            subheader("All Earnings")
            if not data["earnings"]: print(clr("  No entries", C.DIM))
            for e in reversed(data["earnings"]):
                print(f"  [{e['id']}]  {e['date']}  {e['member']:<15} {clr(fmt_inr(e['amount']), C.GREEN):<14}  {e['source']}  {e.get('note','')}")
            pause()

        elif ch == "3":
            subheader("Delete Earning")
            if not data["earnings"]: print(clr("  No entries", C.DIM)); pause(); continue
            for i,e in enumerate(data["earnings"],1):
                print(f"  {clr(str(i), C.CYAN)}.  {e['date']}  {e['member']}  {fmt_inr(e['amount'])}  {e['source']}")
            try:
                idx = int(inp("Delete entry #")) - 1
                if 0 <= idx < len(data["earnings"]):
                    data["earnings"].pop(idx); save(data)
                    print(clr("  ✓  Deleted", C.GREEN))
            except: pass
            pause()

        elif ch == "0": break

# ══════════════════════════════════════════
#  EXPENSES
# ══════════════════════════════════════════
def expenses_menu(data):
    while True:
        header("Expenses")
        total = sum(float(e["amount"]) for e in data["expenses"])
        today_exp = sum(float(e["amount"]) for e in data["expenses"] if e.get("datetime","").startswith(today()))
        cats = {}
        for e in data["expenses"]: cats[e["category"]] = cats.get(e["category"],0) + float(e["amount"])
        top = sorted(cats.items(), key=lambda x:-x[1])[:3]

        print(f"\n  Total Expenses : {clr(fmt_inr(total), C.RED)}")
        print(f"  Today          : {clr(fmt_inr(today_exp), C.RED)}")
        if top:
            print(f"  Top Categories : " + "  ".join(f"{clr(k, C.YELLOW)} {fmt_inr(v)}" for k,v in top))

        if data["expenses"]:
            subheader("Recent Entries")
            for e in reversed(data["expenses"][-8:]):
                print(f"  {clr(e.get('datetime','')[:16], C.DIM)}  {e['member']:<12} {clr(fmt_inr(e['amount']), C.RED):<14}  [{e['category']}]  {e.get('description','')}")

        print(f"\n  {clr('1', C.CYAN)}.  Add Expense")
        print(f"  {clr('2', C.CYAN)}.  View All")
        print(f"  {clr('3', C.CYAN)}.  By Category Summary")
        print(f"  {clr('4', C.CYAN)}.  Delete Entry")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Expense")
            member = pick_member(data)
            if not member: pause(); continue
            amount = inp_amount("Amount")
            category = pick_option("Category", ["Food","Transport","Education","Medical","Utilities","Entertainment","Clothing","Household","Other"])
            desc = inp("Description", "")
            dt   = inp(f"Date & Time (YYYY-MM-DD HH:MM)", now_dt())
            data["expenses"].append({"id":uid(),"member":member,"amount":amount,"category":category,"description":desc,"datetime":dt})
            save(data)
            print(clr(f"\n  ✓  Expense of {fmt_inr(amount)} saved!", C.GREEN))
            pause()

        elif ch == "2":
            subheader("All Expenses")
            for e in reversed(data["expenses"]):
                print(f"  {e.get('datetime','')[:16]}  {e['member']:<12} {clr(fmt_inr(e['amount']), C.RED):<14}  [{e['category']}]  {e.get('description','')}")
            pause()

        elif ch == "3":
            subheader("By Category")
            cats = {}
            for e in data["expenses"]: cats[e["category"]] = cats.get(e["category"],0) + float(e["amount"])
            total_c = sum(cats.values()) or 1
            for cat, amt in sorted(cats.items(), key=lambda x:-x[1]):
                pct = int(amt/total_c*30)
                bar = clr("█"*pct, C.RED) + clr("░"*(30-pct), C.DIM)
                print(f"  {cat:<15}  {bar}  {clr(fmt_inr(amt), C.RED)}")
            pause()

        elif ch == "4":
            for i,e in enumerate(data["expenses"],1):
                print(f"  {clr(str(i), C.CYAN)}.  {e.get('datetime','')[:16]}  {e['member']}  {fmt_inr(e['amount'])}  {e['category']}")
            try:
                idx = int(inp("Delete entry #")) - 1
                if 0 <= idx < len(data["expenses"]):
                    data["expenses"].pop(idx); save(data)
                    print(clr("  ✓  Deleted", C.GREEN))
            except: pass
            pause()

        elif ch == "0": break

# ══════════════════════════════════════════
#  BALANCE
# ══════════════════════════════════════════
def balance_menu(data):
    header("Balance Sheet")
    total_earn  = sum(float(e["amount"]) for e in data["earnings"])
    total_exp   = sum(float(e["amount"]) for e in data["expenses"])
    total_shop  = sum(float(e["price"])  for e in data["shopping"])
    net = total_earn - total_exp - total_shop

    print(f"\n  {'Total Income':<20}  {clr(fmt_inr(total_earn), C.GREEN)}")
    print(f"  {'Total Expenses':<20}  {clr(fmt_inr(total_exp), C.RED)}")
    print(f"  {'Total Shopping':<20}  {clr(fmt_inr(total_shop), C.YELLOW)}")
    print(f"  {'─'*40}")
    col = C.GREEN if net >= 0 else C.RED
    print(f"  {bold('Net Balance'):<20}  {clr(fmt_inr(net), col)}")

    if data["members"]:
        subheader("Per Member")
        print(f"  {'Name':<15} {'Earned':>12} {'Spent':>12} {'Balance':>12}  Status")
        print(f"  {'─'*60}")
        for m in data["members"]:
            earned = sum(float(e["amount"]) for e in data["earnings"] if e["member"]==m["name"])
            spent  = sum(float(e["amount"]) for e in data["expenses"] if e["member"]==m["name"])
            shopsp = sum(float(e["price"])  for e in data["shopping"] if e.get("buyer")==m["name"])
            bal = earned - spent - shopsp
            col = C.GREEN if bal >= 0 else C.RED
            status = clr("SURPLUS", C.GREEN) if bal >= 0 else clr("DEFICIT", C.RED)
            print(f"  {m['name']:<15} {clr(fmt_inr(earned), C.GREEN):>20} {clr(fmt_inr(spent+shopsp), C.RED):>20} {clr(fmt_inr(bal), col):>20}  {status}")
    pause()

# ══════════════════════════════════════════
#  LENDING
# ══════════════════════════════════════════
def lending_menu(data):
    while True:
        header("Lending & Borrowing")
        pending = sum(float(l["amount"]) for l in data["lending"] if l["status"]=="Pending")
        settled = sum(float(l["amount"]) for l in data["lending"] if l["status"]=="Settled")
        print(f"\n  Pending : {clr(fmt_inr(pending), C.YELLOW)}")
        print(f"  Settled : {clr(fmt_inr(settled), C.GREEN)}")

        if data["lending"]:
            subheader("Entries")
            for i,l in enumerate(data["lending"], 1):
                scol = C.YELLOW if l["status"]=="Pending" else C.GREEN
                print(f"  {clr(str(i), C.CYAN)}.  {l['giver']:<12} → {l['receiver']:<12}  {clr(fmt_inr(l['amount']), C.CYAN):<14}  [{l['type']}]  {clr(l['status'], scol)}  {l.get('note','')}")

        print(f"\n  {clr('1', C.CYAN)}.  Add Entry")
        print(f"  {clr('2', C.CYAN)}.  Mark as Settled")
        print(f"  {clr('3', C.CYAN)}.  Delete Entry")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Lending Entry")
            giver    = inp("Giver name (who gave)")
            receiver = inp("Receiver name (who got)")
            amount   = inp_amount("Amount")
            ltype    = pick_option("Type", ["Lent","Borrowed","Returned","Gift"])
            date     = inp("Date (YYYY-MM-DD)", today())
            status   = pick_option("Status", ["Pending","Settled"])
            note     = inp("Note (optional)", "")
            data["lending"].append({"id":uid(),"giver":giver,"receiver":receiver,"amount":amount,"type":ltype,"date":date,"status":status,"note":note})
            save(data)
            print(clr(f"\n  ✓  Entry saved!", C.GREEN))
            pause()

        elif ch == "2":
            pending_list = [l for l in data["lending"] if l["status"]=="Pending"]
            if not pending_list: print(clr("  No pending entries", C.DIM)); pause(); continue
            for i,l in enumerate(pending_list,1):
                print(f"  {clr(str(i), C.CYAN)}.  {l['giver']} → {l['receiver']}  {fmt_inr(l['amount'])}")
            try:
                idx = int(inp("Settle entry #")) - 1
                if 0 <= idx < len(pending_list):
                    for l in data["lending"]:
                        if l["id"] == pending_list[idx]["id"]:
                            l["status"] = "Settled"
                    save(data); print(clr("  ✓  Marked as settled!", C.GREEN))
            except: pass
            pause()

        elif ch == "3":
            if not data["lending"]: pause(); continue
            for i,l in enumerate(data["lending"],1):
                print(f"  {clr(str(i), C.CYAN)}.  {l['giver']} → {l['receiver']}  {fmt_inr(l['amount'])}  {l['status']}")
            try:
                idx = int(inp("Delete entry #")) - 1
                if 0 <= idx < len(data["lending"]):
                    data["lending"].pop(idx); save(data); print(clr("  ✓  Deleted", C.GREEN))
            except: pass
            pause()

        elif ch == "0": break

# ══════════════════════════════════════════
#  TASKS
# ══════════════════════════════════════════
def tasks_menu(data):
    while True:
        header("Daily Tasks")
        total = len(data["tasks"])
        done  = sum(1 for t in data["tasks"] if t["done"])
        print(f"\n  Progress: {clr(str(done), C.GREEN)}/{total} done")
        if total > 0:
            pct = int(done/total*30)
            print(f"  [" + clr("█"*pct, C.GREEN) + clr("░"*(30-pct), C.DIM) + f"]  {int(done/total*100)}%")

        if data["tasks"]:
            # Group by member
            by_member = {}
            for t in data["tasks"]: by_member.setdefault(t["member"],[]).append(t)
            for member, tasks in by_member.items():
                done_m = sum(1 for t in tasks if t["done"])
                print(f"\n  {clr('▸ ' + member, C.CYAN)}  ({done_m}/{len(tasks)})")
                for i,t in enumerate(tasks):
                    check = clr("✓", C.GREEN) if t["done"] else clr("○", C.DIM)
                    name  = clr(t["name"], C.DIM) if t["done"] else t["name"]
                    print(f"    [{check}] {name}  {clr('['+t['category']+'] Due:'+t['date'], C.DIM)}")

        print(f"\n  {clr('1', C.CYAN)}.  Add Task")
        print(f"  {clr('2', C.CYAN)}.  Mark Task Done/Undone")
        print(f"  {clr('3', C.CYAN)}.  Delete Task")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Task")
            member = pick_member(data)
            if not member: pause(); continue
            name = inp("Task Name")
            if not name: continue
            cat  = pick_option("Category", ["Cooking","Cleaning","Groceries","School/Work","Exercise","Finance","Health","Other"])
            date = inp("Due Date (YYYY-MM-DD)", today())
            note = inp("Notes (optional)", "")
            data["tasks"].append({"id":uid(),"member":member,"name":name,"category":cat,"date":date,"note":note,"done":False,"completedAt":None})
            save(data)
            print(clr(f"\n  ✓  Task added!", C.GREEN))
            pause()

        elif ch == "2":
            if not data["tasks"]: pause(); continue
            for i,t in enumerate(data["tasks"],1):
                status = clr("DONE", C.GREEN) if t["done"] else clr("TODO", C.DIM)
                print(f"  {clr(str(i), C.CYAN)}.  [{status}]  {t['name']}  ({t['member']})")
            try:
                idx = int(inp("Toggle task #")) - 1
                if 0 <= idx < len(data["tasks"]):
                    t = data["tasks"][idx]
                    t["done"] = not t["done"]
                    t["completedAt"] = now_dt() if t["done"] else None
                    save(data)
                    print(clr(f"  ✓  {'Done!' if t['done'] else 'Marked undone'}", C.GREEN))
            except: pass
            pause()

        elif ch == "3":
            if not data["tasks"]: pause(); continue
            for i,t in enumerate(data["tasks"],1):
                print(f"  {clr(str(i), C.CYAN)}.  {t['name']}  ({t['member']})")
            try:
                idx = int(inp("Delete task #")) - 1
                if 0 <= idx < len(data["tasks"]):
                    data["tasks"].pop(idx); save(data); print(clr("  ✓  Deleted", C.GREEN))
            except: pass
            pause()

        elif ch == "0": break

# ══════════════════════════════════════════
#  SHOPPING
# ══════════════════════════════════════════
def shopping_menu(data):
    while True:
        header("Shopping & Purchases")
        total = sum(float(e["price"]) for e in data["shopping"])
        today_shop = sum(float(e["price"]) for e in data["shopping"] if e.get("datetime","").startswith(today()))
        print(f"\n  Total Shopping : {clr(fmt_inr(total), C.YELLOW)}")
        print(f"  Today          : {clr(fmt_inr(today_shop), C.YELLOW)}")

        if data["shopping"]:
            subheader("Recent Purchases")
            for e in reversed(data["shopping"][-8:]):
                print(f"  {clr(e.get('datetime','')[:16], C.DIM)}  {e['product']:<15}  {e.get('qty',''):<6}  {clr(fmt_inr(e['price']), C.YELLOW):<14}  {e.get('shop','')}  by {e.get('buyer','')}")

        print(f"\n  {clr('1', C.CYAN)}.  Add Purchase")
        print(f"  {clr('2', C.CYAN)}.  View All")
        print(f"  {clr('3', C.CYAN)}.  By Shop Summary")
        print(f"  {clr('4', C.CYAN)}.  Delete Entry")
        print(f"  {clr('0', C.CYAN)}.  Back")
        ch = inp("\n  Choice", "0")

        if ch == "1":
            subheader("Add Purchase")
            product = inp("Product Name")
            if not product: continue
            shop    = inp("Shop Name")
            qty     = inp("Quantity (e.g. 2 kg, 5 pcs)")
            price   = inp_amount("Price")
            buyer   = pick_member(data, "Bought By")
            for_who = inp("For whom (e.g. Family, Self)", "Family")
            cat     = pick_option("Category", ["Groceries","Vegetables","Fruits","Dairy","Meat/Fish","Medicines","Electronics","Clothing","Household","Other"])
            dt      = inp("Date & Time (YYYY-MM-DD HH:MM)", now_dt())
            note    = inp("Notes (optional)", "")
            data["shopping"].append({"id":uid(),"product":product,"shop":shop,"qty":qty,"price":price,"buyer":buyer or "","forWho":for_who,"category":cat,"datetime":dt,"note":note})
            save(data)
            print(clr(f"\n  ✓  Purchase saved!", C.GREEN))
            pause()

        elif ch == "2":
            subheader("All Purchases")
            print(f"  {'Date':<17} {'Product':<15} {'Qty':<7} {'Price':>10}  {'Shop':<15}  {'By':<12}  Category")
            print(f"  {'─'*85}")
            for e in reversed(data["shopping"]):
                print(f"  {e.get('datetime','')[:16]:<17} {e['product']:<15} {e.get('qty',''):<7} {clr(fmt_inr(e['price']), C.YELLOW):>18}  {e.get('shop',''):<15}  {e.get('buyer',''):<12}  {e.get('category','')}")
            pause()

        elif ch == "3":
            subheader("By Shop")
            shops = {}
            for e in data["shopping"]: shops[e.get("shop","Unknown")] = shops.get(e.get("shop","Unknown"),0) + float(e["price"])
            for shop, amt in sorted(shops.items(), key=lambda x:-x[1]):
                print(f"  {shop:<20}  {clr(fmt_inr(amt), C.YELLOW)}")
            pause()

        elif ch == "4":
            if not data["shopping"]: pause(); continue
            for i,e in enumerate(data["shopping"],1):
                print(f"  {clr(str(i), C.CYAN)}.  {e['product']}  {e.get('shop','')}  {fmt_inr(e['price'])}  {e.get('datetime','')[:16]}")
            try:
                idx = int(inp("Delete entry #")) - 1
                if 0 <= idx < len(data["shopping"]):
                    data["shopping"].pop(idx); save(data); print(clr("  ✓  Deleted", C.GREEN))
            except: pass
            pause()

        elif ch == "0": break

# ══════════════════════════════════════════
#  REPORTS
# ══════════════════════════════════════════
def reports_menu(data):
    header("Reports & Summary")
    period = pick_option("Time Period", ["Today","This Week","This Month","All Time"])
    now = datetime.date.today()

    def in_period(date_str):
        if not date_str: return False
        try:
            d = datetime.date.fromisoformat(date_str[:10])
        except: return False
        if period == "Today":      return d == now
        if period == "This Week":  return d >= now - datetime.timedelta(days=7)
        if period == "This Month": return d.month == now.month and d.year == now.year
        return True

    earn  = [e for e in data["earnings"] if in_period(e["date"])]
    exps  = [e for e in data["expenses"] if in_period(e.get("datetime",""))]
    shop  = [e for e in data["shopping"] if in_period(e.get("datetime",""))]
    lend  = [l for l in data["lending"]  if in_period(l["date"])]
    tasks = [t for t in data["tasks"]    if in_period(t["date"])]

    te = sum(float(e["amount"]) for e in earn)
    tx = sum(float(e["amount"]) for e in exps)
    ts = sum(float(e["price"])  for e in shop)
    net = te - tx - ts

    print(f"\n  ── {clr(period.upper(), C.CYAN)} SUMMARY ──\n")
    print(f"  {'Income':<18}  {clr(fmt_inr(te), C.GREEN)}")
    print(f"  {'Expenses':<18}  {clr(fmt_inr(tx), C.RED)}")
    print(f"  {'Shopping':<18}  {clr(fmt_inr(ts), C.YELLOW)}")
    print(f"  {'Pending Loans':<18}  {clr(fmt_inr(sum(float(l['amount']) for l in lend if l['status']=='Pending')), C.YELLOW)}")
    print(f"  {'─'*35}")
    col = C.GREEN if net >= 0 else C.RED
    print(f"  {bold('Net Balance'):<18}  {clr(fmt_inr(net), col)}")
    print(f"  {'Tasks Done':<18}  {clr(str(sum(1 for t in tasks if t['done'])), C.GREEN)}/{len(tasks)}")

    # Category breakdown
    if exps or shop:
        cats = {}
        for e in exps: cats[e["category"]] = cats.get(e["category"],0) + float(e["amount"])
        for s in shop: cats["Shopping:"+s["category"]] = cats.get("Shopping:"+s["category"],0) + float(s["price"])
        total_c = sum(cats.values()) or 1
        subheader("Spending by Category")
        for cat, amt in sorted(cats.items(), key=lambda x:-x[1]):
            pct = int(amt/total_c*25)
            bar = clr("█"*pct, C.YELLOW) + clr("░"*(25-pct), C.DIM)
            pct_num = int(amt/total_c*100)
            print(f"  {cat:<20}  {bar}  {clr(fmt_inr(amt), C.YELLOW)}  ({pct_num}%)")

    # Per member
    if data["members"]:
        subheader("Per Member")
        for m in data["members"]:
            me = sum(float(e["amount"]) for e in earn if e["member"]==m["name"])
            mx = sum(float(e["amount"]) for e in exps if e["member"]==m["name"])
            ms = sum(float(e["price"])  for e in shop if e.get("buyer")==m["name"])
            mb = me - mx - ms
            col = C.GREEN if mb >= 0 else C.RED
            print(f"  {m['name']:<15}  Earned: {clr(fmt_inr(me), C.GREEN):<20}  Spent: {clr(fmt_inr(mx+ms), C.RED):<20}  Net: {clr(fmt_inr(mb), col)}")

    pause()

# ══════════════════════════════════════════
#  DASHBOARD
# ══════════════════════════════════════════
def show_dashboard(data):
    os.system("clear" if os.name == "posix" else "cls")
    header("HOME FAMILY MANAGER — DASHBOARD")
    today_str = datetime.datetime.now().strftime("%A, %d %B %Y  %H:%M")
    print(f"\n  {clr(today_str, C.DIM)}\n")

    total_earn = sum(float(e["amount"]) for e in data["earnings"])
    total_exp  = sum(float(e["amount"]) for e in data["expenses"])
    total_shop = sum(float(e["price"])  for e in data["shopping"])
    net = total_earn - total_exp - total_shop
    pending    = sum(float(l["amount"]) for l in data["lending"] if l["status"]=="Pending")
    tasks_done = sum(1 for t in data["tasks"] if t["done"])

    print(f"  Members : {clr(str(len(data['members'])), C.MAGENTA)}     ", end="")
    print(f"Tasks   : {clr(str(tasks_done), C.GREEN)}/{len(data['tasks'])}     ", end="")
    print(f"Pending Loans : {clr(fmt_inr(pending), C.YELLOW)}")
    print()
    print(f"  Income  : {clr(fmt_inr(total_earn), C.GREEN):<20}  ", end="")
    print(f"Expenses : {clr(fmt_inr(total_exp+total_shop), C.RED):<20}  ", end="")
    col = C.GREEN if net >= 0 else C.RED
    print(f"Net : {clr(fmt_inr(net), col)}")

    if data["expenses"]:
        subheader("Recent Expenses")
        for e in reversed(data["expenses"][-4:]):
            print(f"  {clr(e.get('datetime','')[:16], C.DIM)}  {e['member']:<12}  {clr(fmt_inr(e['amount']), C.RED):<14}  {e.get('description') or e['category']}")

    if data["shopping"]:
        subheader("Recent Shopping")
        for s in reversed(data["shopping"][-4:]):
            print(f"  {clr(s.get('datetime','')[:16], C.DIM)}  {s['product']:<15}  {clr(fmt_inr(s['price']), C.YELLOW):<14}  {s.get('shop','')}")

# ══════════════════════════════════════════
#  MAIN MENU
# ══════════════════════════════════════════
def main():
    print(clr("""
  ██╗  ██╗ ██████╗ ███╗   ███╗███████╗
  ██║  ██║██╔═══██╗████╗ ████║██╔════╝
  ███████║██║   ██║██╔████╔██║█████╗
  ██╔══██║██║   ██║██║╚██╔╝██║██╔══╝
  ██║  ██║╚██████╔╝██║ ╚═╝ ██║███████╗
  ╚═╝  ╚═╝ ╚═════╝ ╚═╝     ╚═╝╚══════╝
    Family Manager  v1.0
""", C.CYAN + C.BOLD))
    print(clr(f"  Data file: {os.path.abspath(DATA_FILE)}", C.DIM))
    pause()

    while True:
        data = load()
        show_dashboard(data)
        print(f"""
  {clr('MENU', C.BOLD)}
  {clr('1', C.CYAN)}.  👥  Family Members
  {clr('2', C.CYAN)}.  💰  Earnings
  {clr('3', C.CYAN)}.  📤  Expenses
  {clr('4', C.CYAN)}.  ⚖️   Balance Sheet
  {clr('5', C.CYAN)}.  🤝  Lending / Borrowing
  {clr('6', C.CYAN)}.  ✅  Daily Tasks
  {clr('7', C.CYAN)}.  🛒  Shopping
  {clr('8', C.CYAN)}.  📊  Reports
  {clr('9', C.CYAN)}.  💾  Backup Data (copy JSON)
  {clr('0', C.CYAN)}.  ❌  Exit
""")
        ch = inp("  Choice", "0")
        data = load()

        if   ch == "1": members_menu(data)
        elif ch == "2": earnings_menu(data)
        elif ch == "3": expenses_menu(data)
        elif ch == "4": balance_menu(data)
        elif ch == "5": lending_menu(data)
        elif ch == "6": tasks_menu(data)
        elif ch == "7": shopping_menu(data)
        elif ch == "8": reports_menu(data)
        elif ch == "9":
            import shutil
            backup = f"home_backup_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
            shutil.copy(DATA_FILE, backup) if os.path.exists(DATA_FILE) else None
            print(clr(f"\n  ✓  Backed up to {backup}", C.GREEN)); pause()
        elif ch == "0":
            print(clr("\n  Goodbye! 🏠\n", C.CYAN))
            sys.exit(0)

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print(clr("\n\n  Exited. Goodbye! 🏠\n", C.CYAN))
