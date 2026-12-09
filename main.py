"""Find shortest maze paths by expanding integer bitsets one BFS level at a time."""

import os


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    name = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, name), 'rb') as source:
        lines = source.read().splitlines()

    table = bytes.maketrans(b'#.SE', b'0111')
    answers = []
    pos = 1
    for _ in range(int(lines[0])):
        rows, cols = map(int, lines[pos].split())
        pos += 1
        width = cols + 1
        opened = 0
        start = end = 0
        for r in range(rows):
            row = lines[pos]
            pos += 1
            offset = r * width
            opened |= int(row.translate(table), 2) << offset
            s = row.find(b'S')
            if s >= 0:
                start = 1 << (offset + cols - 1 - s)
            e = row.find(b'E')
            if e >= 0:
                end = 1 << (offset + cols - 1 - e)

        frontier = visited = start
        distance = 0
        while frontier:
            # Visited is a subset of opened, so XOR leaves exactly unvisited cells.
            frontier = ((frontier << 1) | (frontier >> 1) |
                        (frontier << width) | (frontier >> width)) & (opened ^ visited)
            distance += 1
            if frontier & end:
                answers.append(str(distance))
                break
            visited |= frontier
        else:
            answers.append('-1')

    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, name[:-3] + '.out'), 'w', newline='\n') as target:
        target.write('\n'.join(answers) + '\n')


if __name__ == '__main__':
    main()
