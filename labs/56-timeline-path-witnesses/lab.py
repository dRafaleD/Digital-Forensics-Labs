from collections import deque

def witness(edges, start, end):
    """Return one shortest path of ordering constraints and source labels."""
    if start == end:
        raise ValueError("distinct events required")
    adjacency = {}
    for left, right, source in edges:
        adjacency.setdefault(left, []).append((right, source))
    queue = deque([start])
    parent = {start: None}
    while queue:
        current = queue.popleft()
        if current == end:
            path = []
            while parent[current] is not None:
                previous, source = parent[current]
                path.append((previous, current, source))
                current = previous
            return list(reversed(path))
        for neighbor, source in adjacency.get(current, []):
            if neighbor not in parent:
                parent[neighbor] = (current, source)
                queue.append(neighbor)
    return None
