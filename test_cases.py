"""Standalone input/output smoke tests using synthetic examples."""
import subprocess
import sys
from pathlib import Path

cases = {
    '100': ('1 10\n10 1', '1 10 20\n10 1 20'),
    '10008': ('1\nBaabC', 'A 2\nB 2\nC 1'),
    '10035': ('555 555\n0 0', '3 carry operations.'),
    '10038': ('4 1 4 2 3\n2 3 3', 'Jolly\nNot jolly'),
    '10041': ('1\n3 1 3 8', '7'),
    '10055': ('10 4', '6'),
    '10056': ('1\n2 0.5 1', '0.6667'),
    '10101': ('100', '1. 1 shata'),
    '10170': ('3 10', '5'),
    '10252': ('apple\npearl', 'aelp'),
    '10268': ('2\n1 2 1', '6'),
    '10420': ('2\nSpain A\nSpain B', 'Spain 2'),
    '10783': ('1\n1\n5', 'Case 1: 9'),
    '10071': ('3 4', '24'),
    '10093': ('10', '2'),
    '10812': ('1\n10 2', '6 4'),
    '10929': ('121\n0', '121 is a multiple of 11.'),
    '11063': ('2\n1 2', 'Case #1: It is a B2-Sequence.'),
    '11332': ('987\n0', '6'),
    '11349': ('1\nN = 1\n1', 'Test #1: Symmetric.'),
    '11461': ('1 10\n0 0', '3'),
    '12019': ('1\n1 1', 'Saturday'),
    '272': ('"yes"', chr(96)*2 + "yes''"),
    '10222': ('e', 'q'),
    '11321': ('3 2\n3\n1\n2\n0 0', '3 2\n2\n3\n1\n0 0'),
    '11150': ('5', '7'),
    '10190': ('8 2\n7 2', '8 4 2 1\nBoring!'),
    '10931': ('5\n0', 'The parity of 101 is 2 (mod 2).'),
    '948': ('1\n3', '3 = 100 (fib)'),
    '10050': ('1\n14\n1\n3', '3'),
    '10922': ('18\n0', '18 is a multiple of 9 and has 9-degree 1.'),
    '10221': ('0 0 deg', '0.000000 0.000000'),
    '10062': ('aa', '97 2'),
    '10057': ('2\n1\n3', '1 2 3'),
}

if __name__ == '__main__':
    files = sorted(Path(__file__).parent.joinpath('solutions').glob('p*.py'))
    assert len(files) == 36
    failed = []
    for file in files:
        data, expected = cases[file.stem[1:].split('_')[0]]
        run = subprocess.run([sys.executable, '-I', str(file)], text=True,
                             input=data + '\n', capture_output=True, timeout=4)
        if run.returncode or run.stdout.strip() != expected:
            failed.append(file.name)
            print(file.name, repr(run.stdout[:100]), run.stderr[-120:])
    print(len(files) - len(failed), 'of', len(files), 'passed')
    sys.exit(bool(failed))
