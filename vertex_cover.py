#!/usr/bin/env python3
"""Minimum vertex cover — greedy + exact (for small graphs). Zero deps."""

def greedy_vertex_cover(n, edges):
    cover=set(); remaining=set(map(tuple,edges))
    while remaining:
        # Pick edge, add both vertices (2-approximation)
        u,v=next(iter(remaining))
        cover.add(u); cover.add(v)
        remaining={e for e in remaining if u not in e and v not in e}
    return cover

def exact_vertex_cover(n, edges):
    """Branch and bound for small graphs."""
    best=[set(range(n))]
    def solve(cover, uncovered):
        if not uncovered:
            if len(cover)<len(best[0]): best[0]=set(cover)
            return
        if len(cover)>=len(best[0])-1: return
        u,v=next(iter(uncovered))
        for node in [u,v]:
            cover.add(node)
            new_unc={e for e in uncovered if node not in e}
            solve(cover, new_unc)
            cover.discard(node)
    solve(set(), set(map(tuple,edges)))
    return best[0]

def test():
    edges=[(0,1),(0,2),(1,3),(2,3)]
    gc=greedy_vertex_cover(4, edges)
    assert all(u in gc or v in gc for u,v in edges)
    ec=exact_vertex_cover(4, edges)
    assert len(ec)<=len(gc)
    assert all(u in ec or v in ec for u,v in edges)
    print(f"Greedy: {gc} ({len(gc)}), Exact: {ec} ({len(ec)})"); print("All tests passed!")
if __name__=="__main__": test()
