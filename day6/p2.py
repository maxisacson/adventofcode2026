import sys

is_real_input = True


def align_positions(position, alignment):
    y1, x1 = alignment['1']
    y2, x2 = alignment['2']
    y3, x3 = alignment['3']

    y1_, x1_ = position['1']

    # shift to put '1' at (0, 0)
    for n, (y, x) in position.items():
        y -= y1_
        x -= x1_
        position[n] = (y, x)

    t1 = x1
    t2 = y1

    y2_, x2_ = position['2']
    y3_, x3_ = position['3']

    a, b = x2_, y2_
    c, d = x3_, y3_

    det = a * d - b * c

    x2 -= t1
    x3 -= t1
    a11 = (d * x2 - b * x3) // det
    a12 = (-c * x2 + a * x3) // det

    y2 -= t2
    y3 -= t2
    a21 = (d * y2 - b * y3) // det
    a22 = (-c * y2 + a * y3) // det

    for n, (y, x) in position.items():
        x_ = a11 * x + a12 * y + t1
        y_ = a21 * x + a22 * y + t2
        position[n] = (y_, x_)


def process_file(f):
    map = {}
    for line in f:
        p, qs = line.strip().split('-')
        map.setdefault(p, set())
        for q in qs.split(','):
            map.setdefault(q, set())
            map[p].add(q)
            map[q].add(p)

    position = {}
    unplaced = set(map.keys())

    def place(id, pos):
        unplaced.remove(id)
        position[id] = pos

    # choose starting corner
    p = min(filter(lambda n: len(map[n]) == 2, unplaced))
    place(p, (0, 0))

    # choose next node
    p = min(filter(lambda n: p in map[n], unplaced))
    place(p, (0, 1))

    # fill in rest of the row
    row = list(position.keys())
    frontier = {p}
    while frontier:
        p = frontier.pop()
        y, x = position[p]
        qs = set(filter(lambda n: p in map[n] and len(map[n]) < 4, unplaced))
        for q in qs:
            place(q, (y, x+1))
            row.append(q)
            if len(map[q]) == 3:
                frontier.add(q)

    while unplaced:
        frontier = set(row)
        row = []
        while frontier:
            p = frontier.pop()
            y, x = position[p]
            qs = set(filter(lambda n: p in map[n], unplaced))
            for q in qs:
                place(q, (y+1, x))
                row.append(q)

    if is_real_input:
        align_positions(position, {
            '1': (47, 30),
            '2': (29, 59),
            '3': (56, 35)
        })
        print(position['2026'])
    else:
        align_positions(position, {
            '1': (11, 20),
            '2': (10, 22),
            '3': (12, 20)
        })
        print(position['7'])


def main(argv):
    global is_real_input
    is_real_input = argv[1] != "example.txt"
    with open(argv[1]) as f:
        process_file(f)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
