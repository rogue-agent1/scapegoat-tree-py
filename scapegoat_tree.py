#!/usr/bin/env python3
"""Scapegoat tree — weight-balanced BST that rebuilds subtrees when unbalanced."""

class Node:
    __slots__ = ("val","left","right","size")
    def __init__(self, val): self.val=val; self.left=self.right=None; self.size=1

class ScapegoatTree:
    ALPHA = 0.7
    def __init__(self): self.root = None; self.n = 0; self.q = 0
    def _sz(self, n): return n.size if n else 0
    def _flatten(self, n, out):
        if not n: return
        self._flatten(n.left, out); out.append(n); self._flatten(n.right, out)
    def _build(self, nodes, lo, hi):
        if lo > hi: return None
        mid = (lo+hi)//2; n = nodes[mid]
        n.left = self._build(nodes, lo, mid-1)
        n.right = self._build(nodes, mid+1, hi)
        n.size = 1 + self._sz(n.left) + self._sz(n.right)
        return n
    def _rebuild(self, n):
        out = []; self._flatten(n, out)
        return self._build(out, 0, len(out)-1)
    def insert(self, val):
        self.root, _ = self._ins(self.root, val, 0)
        self.n += 1; self.q += 1
    def _ins(self, n, val, depth):
        if not n: return Node(val), depth
        if val < n.val: n.left, d = self._ins(n.left, val, depth+1)
        else: n.right, d = self._ins(n.right, val, depth+1)
        n.size = 1 + self._sz(n.left) + self._sz(n.right)
        if max(self._sz(n.left), self._sz(n.right)) > self.ALPHA * n.size:
            n = self._rebuild(n)
        return n, d
    def search(self, val):
        n = self.root
        while n:
            if val == n.val: return True
            n = n.left if val < n.val else n.right
        return False
    def inorder(self):
        out = []; self._flatten(self.root, out); return [n.val for n in out]

def main():
    t = ScapegoatTree()
    for x in [5,3,7,1,4,6,8,2]: t.insert(x)
    print(f"Inorder: {t.inorder()}")
    print(f"Search 4: {t.search(4)}, Search 9: {t.search(9)}")

if __name__ == "__main__": main()
