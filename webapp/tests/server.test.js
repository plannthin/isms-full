import test from 'node:test';
import assert from 'node:assert/strict';
import { contentTypeFor, resolveStaticPath } from '../server.js';

test('roden resolver til index.html', () => {
  assert.match(resolveStaticPath('/'), /webapp\/index\.html$/);
});

test('statiske filer resolver inden for webapp-mappen', () => {
  assert.match(resolveStaticPath('/data/controls.json?version=1'), /webapp\/data\/controls\.json$/);
});

test('sti traversal afvises', () => {
  assert.throws(() => resolveStaticPath('/../etc/passwd'), /Forbidden/);
  assert.throws(() => resolveStaticPath('/%2e%2e/%2e%2e/etc/passwd'), /Forbidden/);
});

test('indholdstyper mapped korrekt', () => {
  assert.equal(contentTypeFor('index.html'), 'text/html; charset=utf-8');
  assert.equal(contentTypeFor('app.js'), 'text/javascript; charset=utf-8');
  assert.equal(contentTypeFor('data.json'), 'application/json; charset=utf-8');
  assert.equal(contentTypeFor('unknown.bin'), 'application/octet-stream');
});
