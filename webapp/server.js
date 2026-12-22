import http from 'node:http';
import { readFile } from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.dirname(fileURLToPath(import.meta.url));
const contentTypes = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.js': 'text/javascript; charset=utf-8',
  '.json': 'application/json; charset=utf-8',
  '.svg': 'image/svg+xml',
};

export function resolveStaticPath(requestPath) {
  const decoded = decodeURIComponent((requestPath || '/').split('?')[0]);
  const relative = decoded === '/' ? 'index.html' : decoded.replace(/^\/+/, '');
  const resolved = path.resolve(root, relative);
  if (resolved !== root && !resolved.startsWith(`${root}${path.sep}`)) {
    throw new Error('Forbidden');
  }
  return resolved;
}

export function contentTypeFor(filePath) {
  return contentTypes[path.extname(filePath)] || 'application/octet-stream';
}

export function createAppServer() {
  return http.createServer(async (request, response) => {
    try {
      const filePath = resolveStaticPath(request.url);
      const data = await readFile(filePath);
      response.writeHead(200, {
        'Content-Type': contentTypeFor(filePath),
        'Cache-Control': 'no-store',
      });
      response.end(data);
    } catch (error) {
      const forbidden = error.message === 'Forbidden';
      response.writeHead(forbidden ? 403 : 404, { 'Content-Type': 'text/plain; charset=utf-8' });
      response.end(forbidden ? 'Forbidden' : 'Not found');
    }
  });
}

if (process.argv[1] === fileURLToPath(import.meta.url)) {
  const port = Number(process.env.PORT || 8080);
  const server = createAppServer();
  server.listen(port, '127.0.0.1', () => {
    console.log(`ISMS webapp kører på http://127.0.0.1:${port}`);
  });
}
