from os import listdir, _exit
import _json


class Context:
    object_hook = None
    object_pairs_hook = None
    parse_int = int
    parse_float = float
    parse_constant = float
    strict = True
    memo = {}


def solve(data):
    text = "[" + data.translate(bytes.maketrans(b" \n", b",,"))[:-1].decode() + "]"
    a = _json.make_scanner(Context())(text, 0)[0]
    n = a[0]
    if n == 1:
        return 0
    maxw = max(a[4::3], default=0)
    p = [-1] * n
    total = 0
    taken = 0
    target = n - 1
    it = iter(a)
    next(it)
    next(it)
    if maxw <= 255:
        buckets = [[] for _ in range(maxw + 1)]
        for u, v, w in zip(it, it, it):
            buckets[w].append((u << 16) | v)
        for w, b in enumerate(buckets):
            for x in b:
                u = x >> 16
                v = x & 65535
                ru = p[u]
                if ru >= 0:
                    while p[ru] >= 0:
                        ru = p[ru]
                    p[u] = ru
                else:
                    ru = u
                rv = p[v]
                if rv >= 0:
                    while p[rv] >= 0:
                        rv = p[rv]
                    p[v] = rv
                else:
                    rv = v
                if ru != rv:
                    if p[ru] > p[rv]:
                        ru, rv = rv, ru
                    p[ru] += p[rv]
                    p[rv] = ru
                    total += w
                    taken += 1
                    if taken == target:
                        return total
    else:
        shift = maxw.bit_length() - 10
        if shift < 0:
            shift = 0
        buckets = [[] for _ in range(1024)]
        for u, v, w in zip(it, it, it):
            buckets[w >> shift].append((w << 32) | (u << 16) | v)
        for b in buckets:
            if not b:
                continue
            b.sort()
            for x in b:
                u = (x >> 16) & 65535
                v = x & 65535
                ru = p[u]
                if ru >= 0:
                    while p[ru] >= 0:
                        ru = p[ru]
                    p[u] = ru
                else:
                    ru = u
                rv = p[v]
                if rv >= 0:
                    while p[rv] >= 0:
                        rv = p[rv]
                    p[v] = rv
                else:
                    rv = v
                if ru != rv:
                    if p[ru] > p[rv]:
                        ru, rv = rv, ru
                    p[ru] += p[rv]
                    p[rv] = ru
                    total += x >> 32
                    taken += 1
                    if taken == target:
                        return total
    return -1


def main():
    try:
        name = listdir("/input")[0]
    except FileNotFoundError:
        import sys

        print(solve(sys.stdin.buffer.read()))
        return
    ans = solve(open("/input/" + name, "rb").read())
    with open("/output/" + name[:-3] + ".out", "wb") as output:
        output.write((str(ans) + "\n").encode())
    _exit(0)


if __name__ == "__main__":
    main()
