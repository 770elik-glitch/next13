// Media files only: adds HTTP Range support, which Safari/iPhone needs for video and audio.
export default {
  async fetch(req, env) {
    const range = req.headers.get("Range");
    const h = new Headers(req.headers);
    h.delete("Range");
    const res = await env.ASSETS.fetch(new Request(req.url, { method: req.method, headers: h }));
    const out = new Headers(res.headers);
    if (res.status === 200) out.set("Accept-Ranges", "bytes");
    const m = /^bytes=(\d*)-(\d*)$/.exec(range || "");
    if (res.status !== 200 || req.method !== "GET" || !m || (!m[1] && !m[2])) return new Response(res.body, { status: res.status, headers: out });
    const buf = await res.arrayBuffer(), n = buf.byteLength;
    let a = m[1] ? +m[1] : Math.max(0, n - +m[2]);
    let b = m[1] && m[2] ? Math.min(+m[2], n - 1) : n - 1;
    if (a >= n || a > b) return new Response(null, { status: 416, headers: { "Content-Range": `bytes */${n}` } });
    out.set("Content-Range", `bytes ${a}-${b}/${n}`);
    out.set("Content-Length", String(b - a + 1));
    return new Response(buf.slice(a, b + 1), { status: 206, headers: out });
  },
};
