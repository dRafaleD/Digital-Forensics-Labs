def reachable(edges, start, target):
    seen, todo = {start}, [start]
    while todo:
        node = todo.pop()
        for _, a, b in edges:
            if a == node:
                if b == target:
                    return True
                if b not in seen:
                    seen.add(b)
                    todo.append(b)
    return False

def relation(edges, a, b):
    if a == b:
        raise ValueError("distinct events required")
    forward, backward = reachable(edges,a,b), reachable(edges,b,a)
    if forward and backward:
        return "conflict"
    return "before" if forward else "after" if backward else "unknown"

def audit(edges, a, b, excluded):
    edges = tuple(edges)
    ids = [eid for eid, _, _ in edges]
    if len(ids) != len(set(ids)) or not set(excluded) <= set(ids):
        raise ValueError("invalid evidence identity")
    active = [e for e in edges if e[0] not in excluded]
    return {"before": relation(edges,a,b), "after": relation(active,a,b),
            "excluded": sorted(excluded)}

if __name__ == "__main__":
    print(audit([("e1","A","B"),("e2","B","C"),("e3","C","A")],"A","C",{"e3"}))
