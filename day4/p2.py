import sys


def test(code, shift):
    chars = list(code)

    for i in range(len(chars)-shift):
        c1 = chars[i]
        c2 = chars[i+shift]
        match (c1, c2):
            case ('?', _):
                c1 = c2
                chars[i] = c1
            case (_, '?'):
                c2 = c1
                chars[i+shift] = c2
            case _:
                pass
        if c1 != c2:
            return False

    return True


def cost(code):
    for shift in range(1, len(code)):
        if test(code, shift):
            return shift

    return len(code)


def main(argv):
    code = ''.join([line.strip() for line in open(argv[1])])
    print(cost(code))


if __name__ == "__main__":
    sys.exit(main(sys.argv))
