import re
import sys


class Instruction:
    def __init__(self, typ, x=None, y=None, ref=None, ref2=None):
        self.typ = typ
        self.x = x
        self.y = y
        self.ref = ref
        self.ref2 = ref2

    def resolve(self, locs):
        match (self.typ):
            case 'abs':
                return self.x, self.y
            case 'rel':
                if self.ref not in locs:
                    return None, None
                x, y = locs[self.ref].resolve(locs)
                return self.x + x, self.y + y
            case 'bet':
                if self.ref not in locs:
                    return None, None
                if self.ref2 not in locs:
                    return None, None
                x1, y1 = locs[self.ref].resolve(locs)
                x2, y2 = locs[self.ref2].resolve(locs)
                return (x1 + x2)//2, (y1 + y2)//2
            case _:
                raise RuntimeError("unknown instruction type")


class Location:
    def __init__(self, name):
        self.name = name
        self.instructions = []

    def resolve(self, locs):
        for ins in self.instructions:
            x, y = ins.resolve(locs)
            if x is not None and y is not None:
                return x, y

        raise RuntimeError(f"could not resolve {self.name}")


def main(argv):
    with open(argv[1]) as f:
        lines = list(map(str.strip, f.readlines()))

    r1 = re.compile('^(?P<name>[A-Z]+) is at (?P<x>[0-9]+),(?P<y>[0-9]+)$')
    r2 = re.compile('^(?P<name>[A-Z]+) is (?P<x>[-+]?[0-9]+),(?P<y>[-+][0-9]+) from (?P<ref>[A-Z]+)$')
    r3 = re.compile('^(?P<name>[A-Z]+) is between (?P<ref1>[A-Z]+) and (?P<ref2>[A-Z]+)$')

    locs = {}

    for line in lines:
        m1 = r1.match(line)
        m2 = r2.match(line)
        m3 = r3.match(line)

        if m1 is not None:
            loc = Location(m1.group('name'))
            ins = Instruction(typ='abs', x=int(m1.group('x')), y=int(m1.group('y')))
        elif m2 is not None:
            loc = Location(m2.group('name'))
            ins = Instruction(typ='rel', x=int(m2.group('x')), y=int(m2.group('y')), ref=m2.group('ref'))
        elif m3 is not None:
            loc = Location(m3.group('name'))
            ins = Instruction(typ='bet', ref=m3.group('ref1'), ref2=m3.group('ref2'))
        else:
            return 1

        locs.setdefault(loc.name, loc)
        locs[loc.name].instructions.append(ins)

    pos = locs['SHOVEL'].resolve(locs)
    print(pos)


if __name__ == "__main__":
    sys.exit(main(sys.argv))
