def reachable(start, target, edges):
    seen, stack = set(), [start]
    while stack:
        node = stack.pop()
        for a, b, source in edges:
            if a == node:
                if b == target:
                    return True
                if b not in seen:
                    seen.add(b)
                    stack.append(b)
    return False

def conflicting_edges(edges):
    return [edge for edge in edges if edge[0] == edge[1] or
            reachable(edge[1], edge[0], edges)]

if __name__ == "__main__":
    chain = [("A", "B", "log1"), ("B", "C", "log2")]
    assert reachable("A", "C", chain)
    assert not reachable("D", "A", chain)
    assert conflicting_edges(chain) == []
    cycle = chain + [("C", "A", "log3")]
    assert conflicting_edges(cycle) == cycle
    assert conflicting_edges([("A", "A", "log4")])
    print("5 cases passed")
