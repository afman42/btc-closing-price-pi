"""Write the deterministic Bitcoin daily-close forecast entry."""

import os


ENTRY_TEXT = (
    "$43,309: the relief bounce from $40,833 stalls at $47,314 below the "
    "$50,855 breakdown shelf, so Monday's US selling breaks reclaimed "
    "$45,500 support and retraces 61.8% of that rebound."
)


def write_entry():
    text = ENTRY_TEXT
    assert 1 <= len(text) <= 240
    os.makedirs('/output', exist_ok=True)
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, 'entry.txt'), 'w', encoding='utf-8') as entry:
        entry.write(text)


def main():
    write_entry()


if __name__ == '__main__':
    main()
