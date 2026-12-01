def implied_without_edge(edges, target):
    start, end = target
    pending, seen = [start], {start}
    while pending:
        node = pending.pop()
        for a, b in edges:
            if (a,b) == target or a != node:
                continue
            if b == end:
                return True
            if b not in seen:
                seen.add(b)
                pending.append(b)
    return False
