import sys


def compute(x, b):
    if '*' in b:
        n = b[2:-1]
        x = f"{int(x) * int(n)}"
    elif '/' in b:
        n = b[2:-1]
        x = f"{int(x) // int(n)}"
    elif '->' in b:
        i = b.find('->')
        n1 = b[1:i]
        n2 = b[i+2:-1]
        x = x.replace(n1, n2)
    elif 'oct' in b:
        x = f"{int(x):o}"
    elif 'bksp' in b:
        if len(x) > 1:
            x = x[:-1]
        else:
            x = '0'
    else:
        n = b[1:-1]
        if x == '0':
            x = n
        else:
            x = x + n

    return x


def main(argv):
    with open(argv[1]) as f:
        buttons = f.read().split()

    numbers = set()

    length = len(buttons)
    for i in range(length):
        for j in range(length):
            for k in range(length):
                b1 = buttons[i]
                b2 = buttons[j]
                b3 = buttons[k]

                r0 = '0'
                r1 = compute(r0, b1)
                r2 = compute(r1, b2)
                r3 = compute(r2, b3)

                numbers.add(r0)
                numbers.add(r1)
                numbers.add(r2)
                numbers.add(r3)

    print(sum(map(int, numbers)))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
