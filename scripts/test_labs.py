#!/usr/bin/env python3
"""Validate warehouse lab fixtures; does not run the 1C platform."""
import hashlib, json
from collections import defaultdict
from datetime import date
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
DATA=json.loads((ROOT/"labs/stock-control/fixtures.json").read_text(encoding="utf-8"))

def require(condition, message):
    if not condition: raise AssertionError(message)

def main():
    products=DATA["products"]; warehouses=DATA["warehouses"]
    skus={x["sku"] for x in products}; whs={x["code"] for x in warehouses}
    require(len(skus)==len(products),"duplicate product SKU")
    require(len(whs)==len(warehouses),"duplicate warehouse code")
    require(all(x["unit"]=="pcs" for x in products),"all products must use pcs")
    state=defaultdict(lambda:{"opening":0,"receipts":0,"posted":0,"rejected":0,"closing":0})
    openings={}
    for row in DATA["opening"]:
        key=(row["sku"],row["warehouse"])
        require(key[0] in skus and key[1] in whs,f"unknown opening key {key}")
        require(key not in openings,f"duplicate opening key {key}")
        openings[key]=date.fromisoformat(row["date"])
        q=int(row["quantity"]); require(q>=0,"negative opening")
        state[key]["opening"]+=q; state[key]["closing"]+=q
    events=[]
    for kind,rows in (("receipt",DATA["receipts"]),("shipment",DATA["shipments"])):
        for row in rows:
            key=(row["sku"],row["warehouse"])
            require(key in openings,f"unknown document key {key}")
            d=date.fromisoformat(row["date"])
            require(d>=openings[key],"document predates opening balance")
            q=int(row["quantity"]); require(q>0,"quantity must be positive")
            events.append((d,0 if kind=="receipt" else 1,row["id"],kind,key,q))
    posted=[]; rejected=[]
    for _,_,doc,kind,key,q in sorted(events):
        if kind=="receipt":
            state[key]["receipts"]+=q; state[key]["closing"]+=q
        elif state[key]["closing"]>=q:
            state[key]["posted"]+=q; state[key]["closing"]-=q; posted.append(doc)
        else:
            state[key]["rejected"]+=q; rejected.append(doc)
    actual=[]
    for (sku,warehouse),v in sorted(state.items()):
        actual.append({"sku":sku,"warehouse":warehouse,**v})
    expected=DATA["expected"]
    normalized=[{"sku":x["sku"],"warehouse":x["warehouse"],"opening":x["opening"],"receipts":x["receipts"],"posted":x["posted"],"rejected":x["rejected"],"closing":x["closing"]} for x in actual]
    require(normalized==expected["balances"],"inventory oracle mismatch")
    require({"submitted":len(DATA["shipments"]),"posted":len(posted),"rejected":len(rejected)}==expected["shipments"],"shipment summary mismatch")
    race=DATA["concurrency"]; opening=int(race["opening"]); amounts=[int(x) for x in race["requests"]]
    require(len(amounts)==2 and sum(amounts)>opening,"invalid concurrency example")
    require(race["expected_posted"]==1 and race["expected_rejected"]==1,"one competing request must post and one reject")
    require(sorted(race["possible_closing"])==sorted([opening-min(amounts),opening-max(amounts)]),"wrong concurrency ending balances")
    ledger={}; outcomes=[]
    for case in DATA["idempotency"]:
        digest=hashlib.sha256(json.dumps(case["payload"],sort_keys=True,separators=(",",":")).encode()).hexdigest()
        key=case["key"]
        if key not in ledger: actual_outcome="CREATE"; ledger[key]=digest
        elif ledger[key]==digest: actual_outcome="REPLAY"
        else: actual_outcome="CONFLICT"
        outcomes.append(actual_outcome)
        require(actual_outcome==case["expected"],"idempotency oracle mismatch")
    require(outcomes==["CREATE","REPLAY","CONFLICT"],"idempotency scenarios incomplete")
    print(f"Lab fixtures: PASS | products={len(products)} receipts={len(DATA['receipts'])} shipments={len(DATA['shipments'])} idempotency={len(outcomes)}")
    print("Platform execution: NOT RUN (fixture validation only)")

if __name__=="__main__": main()
