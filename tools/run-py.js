const { spawnSync } = require('child_process');
const fs = require('fs');
const path = require('path');

const ROOT_DIR = path.resolve(__dirname, '..');

function findPython() {
  const candidates = [
    path.join(ROOT_DIR, '.venv', 'Scripts', 'python.exe'),
    path.join(ROOT_DIR, '.venv', 'bin', 'python'),
    'python',
    'py'
  ];
  for (const c of candidates) {
    if (c === 'python' || c === 'py' || fs.existsSync(c)) {
      return c;
    }
  }
  return 'python';
}

const py = findPython();
const res = spawnSync(py, process.argv.slice(2), {
  cwd: ROOT_DIR,
  stdio: 'inherit'
});
process.exit(res.status === null ? 1 : res.status);
