"""Exact minimum spanning tree total, optimized Kruskal.

Reads the sole /input/<id>.in file (first line ``n m``, then m lines
``u v w``, 0-based endpoints, 0 <= w < 2**62) and writes one line to
/output/<id>.out: the exact MST weight, or -1 if disconnected.

Speed choices, all standard library:
- C-level parsing via bytes.split() + map(int, ...), stride slices.
- Each edge is packed into one int ``w << 2s | u << s | v`` where
  s = n.bit_length(), so sorting plain ints orders edges by weight
  exactly (fields never overlap) and is faster than tuple sorting.
- Inline union-find: parent[root] is the negative component size,
  other entries point toward the root; finds use path halving.
- Header-only early exits (n == 1 -> 0, m < n - 1 -> -1), loops
  skipped, scan stops once the tree is complete, and the sort is
  skipped when m == n - 1 (a spanning tree must use every edge).
The total is an exact Python int and may exceed 2**63.
"""

import os

_name = os.listdir("/input")[0]
with open("/input/" + _name, "rb") as _f:
    _data = _f.read()

_n, _m = map(int, _data[: _data.find(b"\n")].split())

if _n == 1:
    _answer = 0
elif _m < _n - 1:
    _answer = -1
else:
    _nums = list(map(int, _data.split()))
    _s = _n.bit_length()
    _s2 = _s + _s
    _mask = (1 << _s) - 1
    _edges = [
        _w << _s2 | _u << _s | _v
        for _w, _u, _v in zip(_nums[4::3], _nums[2::3], _nums[3::3])
    ]
    if _m != _n - 1:
        _edges.sort()

    _parent = [-1] * _n
    _total = 0
    _taken = 0
    _need = _n - 1
    _answer = -1
    for _e in _edges:
        _u = _e >> _s & _mask
        _v = _e & _mask
        if _u == _v:
            continue
        _x = _u
        while _parent[_x] >= 0:
            _p = _parent[_x]
            _gp = _parent[_p]
            if _gp >= 0:
                _parent[_x] = _gp
                _x = _gp
            else:
                _x = _p
        _y = _v
        while _parent[_y] >= 0:
            _p = _parent[_y]
            _gp = _parent[_p]
            if _gp >= 0:
                _parent[_y] = _gp
                _y = _gp
            else:
                _y = _p
        if _x != _y:
            if _parent[_x] > _parent[_y]:
                _x, _y = _y, _x
            _parent[_x] += _parent[_y]
            _parent[_y] = _x
            _total += _e >> _s2
            _taken += 1
            if _taken == _need:
                _answer = _total
                break

_id = _name[:-3] if _name.endswith(".in") else _name
with open("/output/" + _id + ".out", "w") as _f:
    _f.write(f"{_answer}\n")
