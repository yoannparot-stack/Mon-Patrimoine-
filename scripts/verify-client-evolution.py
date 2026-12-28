"""Run the repository's existing checks plus the client evolution checks; never build Android."""
import pathlib, subprocess, sys, shlex, re, glob

mode = sys.argv[1] if len(sys.argv) > 1 else 'unit'
source = pathlib.Path('.github/workflows/build.yml').read_text()
if mode == 'unit':
    block = source[source.index('          node tests/solo-landlord.cjs'):source.index('      - name: Verify public rental parsers')]
    commands = [line.strip() for line in block.splitlines() if line.strip().startswith(('node tests/', 'node --test functions/', 'python3 tests/', 'python3 scripts/check-approved'))]
    commands += ['node tests/customer-operations.cjs']
elif mode == 'browser':
    block = source[source.index('          node tests/legal-news-ui.cjs'):source.index('      - name: Upload browser verification')]
    commands = [line.strip().split(' ||')[0] for line in block.splitlines() if line.strip().startswith('node tests/') and 'responsive-complete-ui' not in line]
    commands += ['node tests/customer-workspace-ui.cjs']
else:
    raise SystemExit('Choose unit or browser')

out = pathlib.Path('qa-out/client-evolution-logs'); out.mkdir(parents=True, exist_ok=True)
failures = []
for index, command in enumerate(dict.fromkeys(commands)):
    args = [expanded for arg in shlex.split(command) for expanded in (sorted(glob.glob(arg)) if glob.has_magic(arg) else [arg])]
    result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
    log_name = re.sub(r'[^A-Za-z0-9_.-]', '_', pathlib.Path(shlex.split(command)[-1]).name)
    (out / (str(index).zfill(2) + '-' + log_name + '.log')).write_text(result.stdout)
    print(('PASS ' if result.returncode == 0 else 'FAIL ') + command, flush=True)
    if result.returncode:
        failures.append(command)
        print(result.stdout[-5000:], flush=True)
if failures:
    raise SystemExit('Failed: ' + ', '.join(failures))
print('All', mode, 'checks passed:', len(commands))
