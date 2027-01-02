def complete(lines: str) -> bool:
    labels = [line.strip() for line in lines.splitlines()]
    labels = [label for label in labels if label]
    if len(labels) < 2 or labels[0] != 'HEADER' or labels[1] != 'LOCAL':
        return False
    optional = labels[2:]
    if len(set(optional)) != len(optional):
        return False
    return all(label in ('A', 'B', 'C', 'D') for label in optional)
