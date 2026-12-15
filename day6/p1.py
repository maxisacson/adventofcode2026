import sys


def process_file(f):
    map = {}
    for line in f:
        p, qs = line.strip().split('-')
        map.setdefault(p, set())
        for q in qs.split(','):
            map.setdefault(q, set())
            map[p].add(q)
            map[q].add(p)

    distance = {}

    # find all corners
    for p, nbrs in map.items():
        # only corners have 2 connections
        if len(nbrs) != 2:
            continue

        # compute distance to all other nodes
        unvisited = set(map.keys())
        dist = {}
        for n in unvisited:
            dist[n] = float('inf')
        dist[p] = 0

        while unvisited:
            q = sorted(unvisited, key=lambda k: dist[k])[0]
            unvisited.remove(q)

            for n in filter(lambda v: v in unvisited, map[q]):
                dist[n] = min(dist[n], dist[q] + 1)

        # invert the distance map
        for n, d in dist.items():
            distance.setdefault(n, {})
            distance[n][p] = d

    # the middle is the only node with equal distance to all corners
    for k, d in distance.items():
        if len(set(d.values())) == 1:
            print(k)


def main(argv):
    with open(argv[1]) as f:
        process_file(f)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
