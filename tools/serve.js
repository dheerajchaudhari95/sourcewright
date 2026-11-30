const http = require('http');
const fs = require('fs');
const path = require('path');

const WEB_DIR = path.resolve(__dirname, '..', 'web');
const DEFAULT_PORT = parseInt(process.env.PORT, 10) || 8000;

const MIME_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
  '.woff2': 'font/woff2',
  '.png': 'image/png',
  '.jpg': 'image/jpeg',
  '.txt': 'text/plain; charset=utf-8',
  '.xml': 'application/xml; charset=utf-8'
};

function sendFile(res, filePath, statusCode = 200) {
  const ext = path.extname(filePath).toLowerCase();
  const contentType = MIME_TYPES[ext] || 'application/octet-stream';
  const headers = {
    'Content-Type': contentType,
    'Cache-Control': 'no-cache, no-store, must-revalidate',
    'Pragma': 'no-cache',
    'Expires': '0'
  };
  fs.readFile(filePath, (err, data) => {
    if (err) {
      res.writeHead(500, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Internal Server Error');
      return;
    }
    res.writeHead(statusCode, headers);
    res.end(data);
  });
}

function createServer() {
  return http.createServer((req, res) => {
    const rawUrl = (req.url || '/').split('?')[0];
    let decodedPath;
    try {
      decodedPath = decodeURIComponent(rawUrl);
    } catch {
      res.writeHead(400, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Bad Request');
      return;
    }

    // Normalize and block path traversal
    const safeRel = path.normalize(decodedPath).replace(/^(\.\.[/\\])+/, '').replace(/^[/\\]+/, '');
    let targetPath = path.resolve(WEB_DIR, safeRel || 'index.html');

    if (!targetPath.startsWith(WEB_DIR + path.sep) && targetPath !== WEB_DIR) {
      res.writeHead(403, { 'Content-Type': 'text/plain; charset=utf-8' });
      res.end('Forbidden');
      return;
    }

    if (fs.existsSync(targetPath) && fs.statSync(targetPath).isDirectory()) {
      targetPath = path.join(targetPath, 'index.html');
    }

    // Serve /x as x.html when x.html exists
    if (!fs.existsSync(targetPath) && !path.extname(targetPath)) {
      const htmlCandidate = targetPath + '.html';
      if (fs.existsSync(htmlCandidate) && fs.statSync(htmlCandidate).isFile()) {
        targetPath = htmlCandidate;
      }
    }

    if (fs.existsSync(targetPath) && fs.statSync(targetPath).isFile()) {
      sendFile(res, targetPath, 200);
      return;
    }

    const notFoundPath = path.join(WEB_DIR, '404.html');
    if (fs.existsSync(notFoundPath)) {
      sendFile(res, notFoundPath, 404);
    } else {
      res.writeHead(404, {
        'Content-Type': 'text/plain; charset=utf-8',
        'Cache-Control': 'no-cache, no-store, must-revalidate'
      });
      res.end('Not Found');
    }
  });
}

function startServer(port = DEFAULT_PORT) {
  return new Promise((resolve, reject) => {
    const server = createServer();
    server.on('error', reject);
    server.listen(port, '127.0.0.1', () => resolve(server));
  });
}

if (require.main === module) {
  startServer(DEFAULT_PORT)
    .then(() => {
      console.log(`Serving ${WEB_DIR} at http://localhost:${DEFAULT_PORT} (Cache-Control: no-cache)`);
    })
    .catch((err) => {
      console.error('Failed to start server:', err);
      process.exit(1);
    });
}

module.exports = { startServer, createServer };
