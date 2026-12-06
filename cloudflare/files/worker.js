// The book downloads (PDFs, EPUBs, print-ready zips) and the covers (front PNGs, wrap
// WebPs, linked by the site by their release names) from the R2 bucket, for
// commonwealpress.org: its httpd redirects /files/<book>/<file>.pdf|.epub|.zip here.
// Also the release's reader, compare and parallel pages (HTML), which the site's build
// fetches by their sha256.
//
//   GET /files/<book>/<file>   the site's link (the-book.pdf, no version, the same from
//                              one version to the next): the current version's file,
//                              found by the map the site publishes (SITE_MAP,
//                              /files-map.json: site path -> release name), served
//                              under that name, cached for an hour
//   GET /<release file>        a file by its release name (the-book-v3.pdf): cached for
//                              a year (a name never changes its bytes)
//   GET /web/<sha256>/<name>.html
//                              a release's HTML page by the sha256 of its bytes (a page
//                              is rebuilt with the tools, so its name alone is not enough)
//   GET /r/<tag>/<name>        a file by its plain release name in one release (the
//                              names in that release's SHA256SUMS: download =
//                              <this Worker>/r/<tag>/ in site.json). The name gives a
//                              sha256 from the list, and the bytes are found by it:
//                              web/<sha256>/<name> (a page), else the flat <name> if
//                              its stored sha256 is that one, else archive/sha256/<sha256>
//                              (archive.py's). Cached for a year; a 404 for a minute.
//   PUT /<release file>, PUT /web/<sha256>/<name>.html, PUT /releases/<tag>/SHA256SUMS
//                              create-only upload (upload.py --via-worker, from the
//                              editor's machine): needs "Authorization: Bearer
//                              <UPLOAD_TOKEN>" (a Worker secret; with none set, every
//                              PUT is refused) and "x-sha256: <hex>" of the body, which
//                              R2 checks. A key that exists is never overwritten: 200
//                              when its stored sha256 is the same, 409 when it is not.
//                              There is no delete: pruning stays in CI (r2-files.yml).
//                              The release's list goes up last, once every file reads
//                              back right (upload.py; r2-files.yml writes it too).
//
// Any other key with a "/" in it is a 404 (the Worker's own _site/ copy, archive/ and
// releases/ among them).
// Request bodies: Workers take up to 100 MB on the Free and Pro plans (200 MB Business);
// the largest release file is about 11 MB (a compare page), a print-ready zip about 20 MB.
//
// Deployed by .github/workflows/files-worker.yml; filled by r2-files.yml (CI) and
// upload.py --via-worker (the editor's machine).

const YEAR = "public, max-age=31536000, immutable";
const HOUR = "public, max-age=3600";

// what may be PUT, and so what is served by name: a release name, or a page by its sha256
const PLAIN = /^[a-z0-9][a-z0-9._-]*\.(pdf|epub|zip|png|webp)$/;
const WEB = /^web\/([0-9a-f]{64})\/[a-z0-9][a-z0-9._-]*\.html$/;
// a release's list (its SHA256SUMS, as on the GitHub release), and a name /r/ serves
const SUMS = /^releases\/(\d{4}\.\d{2}\.\d{2}(?:\.\d+)?)\/SHA256SUMS$/;
const TAG = /^\d{4}\.\d{2}\.\d{2}(\.\d+)?$/;
const PAGE = /^[a-z0-9][a-z0-9._-]*\.html$/;
const TYPES = {
  pdf: "application/pdf", epub: "application/epub+zip", zip: "application/zip",
  png: "image/png", webp: "image/webp", html: "text/html; charset=utf-8",
};
const LIST_TYPE = "text/plain; charset=utf-8";

export default {
  async fetch(request, env, ctx) {
    const path = decodeURIComponent(new URL(request.url).pathname);
    if (request.method === "PUT") return put(request, env, path.slice(1));
    if (request.method !== "GET" && request.method !== "HEAD") {
      return new Response("Method not allowed", { status: 405, headers: { allow: "GET, HEAD, PUT" } });
    }

    if (path.startsWith("/files/")) {
      const map = await siteMap(env, ctx);
      const key = map && map[path];
      if (!key) return notFound();
      // the map moves on with each release: an hour, and the ETag says when it has
      return serve(request, env, key, HOUR, path.slice(path.lastIndexOf("/") + 1));
    }

    if (path.startsWith("/r/")) return byRelease(request, env, path.slice(3));

    const key = path.slice(1);
    if (WEB.test(key)) return serve(request, env, key, YEAR, key.slice(key.lastIndexOf("/") + 1));
    if (!key || key.includes("/")) return notFound();
    return serve(request, env, key, YEAR, key);
  },
};

// A create-only upload: see the head of this file.
async function put(request, env, key) {
  if (!env.UPLOAD_TOKEN || !(await sameSecret(request.headers.get("authorization") || "",
                                              `Bearer ${env.UPLOAD_TOKEN}`))) {
    return text("Unauthorized", 401, { "www-authenticate": "Bearer" });
  }
  const web = WEB.exec(key);
  const list = SUMS.test(key);
  if (!web && !list && !PLAIN.test(key)) return text("Not a name that can be uploaded", 403);
  const sha = (request.headers.get("x-sha256") || "").toLowerCase();
  if (!/^[0-9a-f]{64}$/.test(sha)) return text("x-sha256 (hex) is required", 400);
  if (web && web[1] !== sha) return text("x-sha256 is not the sha256 in the key", 400);
  if (!request.headers.get("content-length")) return text("Content-Length is required", 411);

  const have = await env.BOOKS.head(key);
  if (have) return existing(have, sha);
  const type = list ? LIST_TYPE : TYPES[key.slice(key.lastIndexOf(".") + 1)];
  let obj;
  try {
    obj = await env.BOOKS.put(key, request.body, {
      sha256: sha,                                          // R2 refuses other bytes
      onlyIf: new Headers({ "if-none-match": "*" }),        // and never overwrites
      httpMetadata: { contentType: type, cacheControl: YEAR },
      customMetadata: { sha256: sha },
    });
  } catch (e) {
    return text(`Not stored: ${e.message || e}`, 400);  // the bytes are not that sha256
  }
  if (!obj) {                                            // another PUT got there first
    const now = await env.BOOKS.head(key);
    return now ? existing(now, sha) : text("Not stored; try again", 503);
  }
  return text("Created", 201);
}

function existing(obj, sha) {
  return obj.customMetadata?.sha256 === sha
    ? text("Already there, the same bytes", 200)
    : text("Already there with other bytes: not overwritten", 409);
}

// compares a's and b's SHA-256 digests in constant time (same length whatever is sent)
async function sameSecret(a, b) {
  const enc = new TextEncoder();
  const [x, y] = await Promise.all([a, b].map((s) => crypto.subtle.digest("SHA-256", enc.encode(s))));
  return crypto.subtle.timingSafeEqual(x, y);
}

function text(body, status, extra = {}) {
  return new Response(body, { status, headers: { "cache-control": "no-store", ...extra } });
}

// A file by its plain name in one release (see the head of this file). Nothing but a
// name in the release's list is served: any other is a 404.
async function byRelease(request, env, rest) {
  const [tag, name, ...more] = rest.split("/");
  if (more.length || !TAG.test(tag || "") || !(PLAIN.test(name || "") || PAGE.test(name || ""))) {
    return notFound();
  }
  const list = await releaseList(env, tag);
  if (!list) return notFound("No such release");
  const sha = list.get(name);
  if (!sha) return notFound();
  const type = TYPES[name.slice(name.lastIndexOf(".") + 1)];
  // a page is under web/ by its sha256; a download or cover by its name, but only if its
  // bytes are the list's (a name built again may hold other bytes); else the archive's
  if (name.endsWith(".html")) {
    const key = `web/${sha}/${name}`;
    if (await env.BOOKS.head(key)) return serve(request, env, key, YEAR, name, type);
  } else {
    const flat = await env.BOOKS.head(name);
    if (flat && flat.customMetadata?.sha256 === sha) return serve(request, env, name, YEAR, name, type);
  }
  return serve(request, env, `archive/sha256/${sha}`, YEAR, name, type);
}

// A release's list, parsed: Map name -> sha256, the last line winning when a name is there
// twice (as the outside sync reads it). releases/<tag>/ (upload.py's), else archive/<tag>/
// (archive.py's, for the releases before). A list never changes, so each Worker instance
// keeps the last 20 it read; a missing one is not kept (it may go up a minute later).
const lists = new Map();

async function releaseList(env, tag) {
  if (lists.has(tag)) return lists.get(tag);
  const obj = (await env.BOOKS.get(`releases/${tag}/SHA256SUMS`))
           || (await env.BOOKS.get(`archive/${tag}/SHA256SUMS`));
  if (!obj) return null;
  const list = parseSums(await obj.text());
  lists.set(tag, list);
  if (lists.size > 20) lists.delete(lists.keys().next().value);  // the oldest read
  return list;
}

function parseSums(body) {
  const list = new Map();
  for (const line of body.split("\n")) {
    const m = /^([0-9a-f]{64}) [ *](\S+)\s*$/.exec(line);
    if (m) list.set(m[2], m[1]);
  }
  return list;
}

async function serve(request, env, key, cache, filename, type) {
  if (request.method === "HEAD") {
    const head = await env.BOOKS.head(key);
    return head ? new Response(null, { headers: headers(head, cache, filename, type) }) : notFound();
  }
  const obj = await env.BOOKS.get(key, { range: request.headers, onlyIf: request.headers });
  if (!obj) return notFound();
  const h = headers(obj, cache, filename, type);
  if (!("body" in obj)) return new Response(null, { status: 304, headers: h }); // If-None-Match held
  if (obj.range && request.headers.has("range")) {
    const { offset = 0, length = obj.size - offset } = "suffix" in obj.range
      ? { offset: obj.size - obj.range.suffix, length: obj.range.suffix } : obj.range;
    h.set("content-range", `bytes ${offset}-${offset + length - 1}/${obj.size}`);
    h.set("content-length", String(length));
    return new Response(obj.body, { status: 206, headers: h });
  }
  return new Response(obj.body, { headers: h });
}

// type, when given, is the asked-for name's (an archive copy's own may be generic)
function headers(obj, cache, filename, type) {
  const h = new Headers();
  obj.writeHttpMetadata(h);
  if (type) h.set("content-type", type);
  h.set("etag", obj.httpEtag);
  h.set("cache-control", cache);
  h.set("accept-ranges", "bytes");
  h.set("content-length", String(obj.size));
  h.set("access-control-allow-origin", "*");
  if (obj.customMetadata?.sha256) h.set("x-sha256", obj.customMetadata.sha256);
  // saved under the name it was asked for; an ebook or a zip is saved, not opened (a
  // link's download attribute does not reach across sites), a PDF opens in the browser
  const how = /\.(epub|zip)$/.test(filename) ? "attachment" : "inline";
  h.set("content-disposition", `${how}; filename="${filename}"`);
  return h;
}

function notFound(body = "Not found") {
  return new Response(body, { status: 404, headers: { "cache-control": "public, max-age=60" } });
}

// The site's map, fetched through Cloudflare's cache (five minutes; only a good answer is
// kept: a 404 cached once broke old links for minutes). When the site cannot give it, the
// last good map: this Worker's, or the copy it keeps in the bucket (MAP_COPY, a key with a
// "/" in it, which no request can reach).
const MAP_COPY = "_site/files-map.json";
let last = null;          // { text, map } in this Worker instance

async function siteMap(env, ctx) {
  try {
    const r = await fetch(env.SITE_MAP, { cf: { cacheTtlByStatus: { "200-299": 300, "300-599": 0 } } });
    if (r.ok) {
      const text = await r.text();
      if (last?.text !== text) {
        const map = JSON.parse(text);
        // the bucket's copy follows the site's (written only when it changes)
        const kept = await env.BOOKS.get(MAP_COPY);
        if (!kept || (await kept.text()) !== text) ctx.waitUntil(env.BOOKS.put(MAP_COPY, text));
        last = { text, map };
      }
      return last.map;
    }
  } catch {
    // the site is down or its answer is not a map: the last good one
  }
  if (last) return last.map;
  const kept = await env.BOOKS.get(MAP_COPY);
  if (!kept) return null;
  const text = await kept.text();
  last = { text, map: JSON.parse(text) };
  return last.map;
}
