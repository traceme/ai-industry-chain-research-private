import { createServer } from 'node:http';
import { createReadStream } from 'node:fs';
import { stat } from 'node:fs/promises';
import { resolve, extname, sep } from 'node:path';
import { fileURLToPath, pathToFileURL } from 'node:url';
import config from '../astro.config.mjs';

const dist = fileURLToPath(new URL('../dist/', import.meta.url));
const types = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript; charset=utf-8', '.css': 'text/css; charset=utf-8', '.json': 'application/json', '.svg': 'image/svg+xml', '.png': 'image/png', '.zip': 'application/zip', '.ico': 'image/x-icon', '.woff2': 'font/woff2', '.wasm': 'application/wasm' };
export async function respond(request, response, root = dist) {
  if (!['GET', 'HEAD'].includes(request.method)) { response.writeHead(405, { Allow: 'GET, HEAD' }); response.end(); return; }
  let url, pathname;
  try { url = new URL(request.url, 'http://localhost'); pathname = decodeURIComponent(url.pathname); }
  catch { response.writeHead(400); response.end(); return; }
  const redirect = config.redirects[pathname.replace(/\/$/, '') + '/'];
  if (redirect) {
    const destination = new URL(typeof redirect === 'string' ? redirect : redirect.destination, url);
    for (const [key, value] of url.searchParams) if (!destination.searchParams.has(key)) destination.searchParams.append(key, value);
    response.writeHead(301, { Location: destination.pathname + destination.search }); response.end(); return;
  }
  const path = resolve(root, '.' + pathname);
  if (!(path === resolve(root) || path.startsWith(resolve(root) + sep)) || pathname.split('/').some((part) => part.startsWith('.'))) {
    response.writeHead(404); response.end(); return;
  }
  try {
    let file = path, info = await stat(file);
    if (info.isDirectory()) {
      if (!pathname.endsWith('/')) { response.writeHead(301, { Location: url.pathname + '/' + url.search }); response.end(); return; }
      file = resolve(file, 'index.html'); info = await stat(file);
    }
    if (!info.isFile()) throw new Error('Not a file');
    response.writeHead(200, { 'Content-Type': types[extname(file)] || 'application/octet-stream', 'Content-Length': info.size, 'Cache-Control': 'no-cache' });
    if (request.method === 'HEAD') response.end();
    else createReadStream(file).on('error', () => response.destroy()).pipe(response);
  } catch { response.writeHead(404); response.end('Not found'); }
}
if (process.argv[1] && import.meta.url === pathToFileURL(resolve(process.argv[1])).href) {
  const option = (name, fallback) => process.argv.includes(name) ? process.argv[process.argv.indexOf(name) + 1] : fallback;
  const host = option('--host', '127.0.0.1'), port = Number(option('--port', '4322'));
  createServer((request, response) => { void respond(request, response); }).listen(port, host, () => console.log(`Static preview: http://${host}:${port}`));
}
