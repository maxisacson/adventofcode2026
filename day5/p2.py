import sys


def compute(x, b):
    if '*' in b:
        n = b[2:-1]
        x1 = f"{int(x) * int(n)}"
    elif '/' in b:
        n = b[2:-1]
        x1 = f"{int(x) // int(n)}"
    elif '->' in b:
        i = b.find('->')
        n1 = b[1:i]
        n2 = b[i+2:-1]
        x1 = x.replace(n1, n2)
    elif 'oct' in b:
        x1 = f"{int(x):o}"
    elif 'bksp' in b:
        if len(x) > 1:
            x1 = x[:-1]
        else:
            x1 = '0'
    else:
        n = b[1:-1]
        if x == '0':
            x1 = n
        else:
            x1 = x + n

    if len(x1) <= 4:
        return x1
    else:
        return x


def main(argv):
    with open(argv[1]) as f:
        buttons = f.read().split()

    numbers = set()

    def compute_next(x):
        queue = set()

        if x in numbers:
            return queue

        for b in buttons:
            r = compute(x, b)
            if r != x:
                queue.add(r)

        numbers.add(x)
        return queue

    queue = set('0')
    while queue:
        q2 = set()
        for q in queue:
            q2 |= compute_next(q)
        queue = q2

    print(sum(map(int, numbers)))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
