def reachable_without(edges,start,end,excluded):
    if start==end:
        raise ValueError("distinct events required")
    seen={start}
    stack=[start]
    while stack:
        node=stack.pop()
        for a,b,source in edges:
            if source in excluded or a!=node:
                continue
            if b==end:
                return True
            if b not in seen:
                seen.add(b)
                stack.append(b)
    return False

if __name__=="__main__":
    e=[("a","b","s1"),("b","c","s2"),("a","c","s3")]
    assert reachable_without(e,"a","c",{"s3"})
    assert not reachable_without(e,"a","c",{"s1","s3"})
    assert len(e)==3
    print("3 checks passed")
