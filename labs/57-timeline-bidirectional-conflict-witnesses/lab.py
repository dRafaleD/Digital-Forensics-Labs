from collections import deque

def path(edges,start,end):
    queue=deque([(start,[start])])
    seen={start}
    while queue:
        node,route=queue.popleft()
        if node==end:
            return route
        for a,b in edges:
            if a==node and b not in seen:
                seen.add(b)
                queue.append((b,route+[b]))
    return None

def review(edges,a,b):
    if a==b:
        raise ValueError("distinct events required")
    f,r=path(edges,a,b),path(edges,b,a)
    status="conflict" if f and r else "forward" if f else "reverse" if r else "unknown"
    return status,f,r

if __name__=="__main__":
    assert review([("a","b"),("b","a")],"a","b")==("conflict",["a","b"],["b","a"])
    assert review([("a","b")],"a","b")[0]=="forward"
    assert review([],"a","b")[0]=="unknown"
    print("3 checks passed")
