import { execFileSync } from 'node:child_process';
import { fileURLToPath } from 'node:url';

const cwd = fileURLToPath(new URL('../studies/kerr-subextremal-units/', import.meta.url));
for (const script of ['verify.py', 'crosscheck.py', 'mutants.py']) {
  const output = execFileSync('python3', ['-I', '-B', '-W', 'error', script], {
    cwd, encoding: 'utf8', stdio: ['ignore', 'pipe', 'inherit'],
  });
  const record = JSON.parse(output);
  console.log(script, record.checks ?? record.crosschecks ?? record.mutants_killed);
}
