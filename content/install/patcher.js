// Runs entirely in the browser: stock 1.4 in, SD card zip out.
const STOCK = '84d81b2dbd80ea2e94ec70e35acbba0e3193ccee8b51db14976fd0d9c4e3590c';
const BUILT = 'a28a92e648d94a6ec75709dc99152c8a0e2eeae59304ba26a451352f7ad62429';
const SIZE = 70254592;
const PLUGINS = ['HWCOL', 'RAWMONO', 'FILMSIM', 'FLAT', 'SYSDUMP', 'PARTCOL', 'HWKEY', 'FOCUSBKT',
	'KEYSTONE', 'NEGATIVE', 'RAWEXPO'];
// Blank until a plugin starts. The camera saves a change to a file at once, but
// a new file only when it's switched off, so it has to be on the card already.
const STARTING = ' '.repeat(62) + '\r\n';

const sha256 = async b => [...new Uint8Array(await crypto.subtle.digest('SHA-256', b))]
	.map(x => x.toString(16).padStart(2, '0')).join('');

// .lzma ("LZMA alone"), after the reference decoder in Igor Pavlov's LZMA spec
function unlzma(src) {
	const dv = new DataView(src.buffer, src.byteOffset);
	let d = src[0];
	if (src.length < 18 || d >= 225) throw Error('not lzma');
	const lc = d % 9; d = d / 9 | 0;
	const lp = d % 5, pb = d / 5 | 0;
	const known = dv.getUint32(9, true) !== 0xffffffff;
	const size = known ? dv.getUint32(5, true) : SIZE;
	if (size !== SIZE) throw Error('wrong size');
	const out = new Uint8Array(size);
	let pos = 13 + 1, range = 0xffffffff, code = 0, n = 0;
	for (let i = 0; i < 4; i++) code = (code << 8 | src[pos++]) >>> 0;

	const probs = k => new Uint16Array(k).fill(1024);
	const bit = (p, i) => {
		const v = p[i], bound = (range >>> 11) * v;
		let b;
		if (code < bound) { range = bound; p[i] = v + (2048 - v >> 5); b = 0; }
		else { range -= bound; code -= bound; p[i] = v - (v >> 5); b = 1; }
		if (range < 0x1000000) { range = range << 8 >>> 0; code = (code << 8 | src[pos++]) >>> 0; }
		return b;
	};
	const tree = (p, base, bits) => {
		let m = 1;
		for (let i = 0; i < bits; i++) m = m << 1 | bit(p, base + m);
		return m - (1 << bits);
	};
	const rtree = (p, base, bits) => {
		let m = 1, s = 0;
		for (let i = 0; i < bits; i++) { const b = bit(p, base + m); m = m << 1 | b; s |= b << i; }
		return s;
	};
	const direct = bits => {
		let r = 0;
		while (bits--) {
			range >>>= 1;
			let b = 0;
			if (code >= range) { code -= range; b = 1; }
			if (range < 0x1000000) { range = range << 8 >>> 0; code = (code << 8 | src[pos++]) >>> 0; }
			r = r << 1 | b;
		}
		return r >>> 0;
	};
	const lenCoder = () => ({ c: probs(2), low: probs(128), mid: probs(128), high: probs(256) });
	const len = (l, ps) => !bit(l.c, 0) ? tree(l.low, ps << 3, 3)
		: !bit(l.c, 1) ? 8 + tree(l.mid, ps << 3, 3) : 16 + tree(l.high, 0, 8);

	const lit = probs(0x300 << lc + lp), match = probs(192), rep = probs(12), g0 = probs(12),
		g1 = probs(12), g2 = probs(12), long = probs(192), slot = probs(256), special = probs(128),
		align = probs(16), ml = lenCoder(), rl = lenCoder();
	let st = 0, r0 = 0, r1 = 0, r2 = 0, r3 = 0;
	while (n < size) {
		const ps = n & (1 << pb) - 1;
		if (!bit(match, (st << 4) + ps)) {
			const prev = n ? out[n - 1] : 0;
			const base = 0x300 * (((n & (1 << lp) - 1) << lc) + (prev >> 8 - lc));
			let s = 1;
			if (st >= 7) {
				let mb = out[n - r0 - 1];
				do {
					const m = mb >> 7 & 1; mb <<= 1;
					const b = bit(lit, base + (1 + m << 8) + s);
					s = s << 1 | b;
					if (m !== b) break;
				} while (s < 0x100);
			}
			while (s < 0x100) s = s << 1 | bit(lit, base + s);
			out[n++] = s;
			st = st < 4 ? 0 : st < 10 ? st - 3 : st - 6;
			continue;
		}
		let l;
		if (bit(rep, st)) {
			if (!bit(g0, st)) {
				if (!bit(long, (st << 4) + ps)) {
					st = st < 7 ? 9 : 11;
					out[n] = out[n - r0 - 1]; n++;
					continue;
				}
			} else {
				let dist;
				if (!bit(g1, st)) dist = r1;
				else { if (!bit(g2, st)) dist = r2; else { dist = r3; r3 = r2; } r2 = r1; }
				r1 = r0; r0 = dist;
			}
			l = len(rl, ps);
			st = st < 7 ? 8 : 11;
		} else {
			r3 = r2; r2 = r1; r1 = r0;
			l = len(ml, ps);
			st = st < 7 ? 7 : 10;
			const ls = Math.min(l, 3), sl = tree(slot, ls << 6, 6);
			if (sl < 4) r0 = sl;
			else {
				const k = (sl >> 1) - 1;
				r0 = (2 | sl & 1) << k >>> 0;
				if (sl < 14) r0 += rtree(special, r0 - sl, k);
				else r0 = (r0 + direct(k - 4) * 16 + rtree(align, 0, 4)) >>> 0;
			}
			if (r0 === 0xffffffff) break;
		}
		l += 2;
		if (r0 >= n || n + l > size) throw Error('damaged');
		for (; l; l--, n++) out[n] = out[n - r0 - 1];
	}
	if (n !== size) throw Error('damaged');
	return out;
}

const CRC = new Uint32Array(256).map((_, i) => {
	for (let k = 0; k < 8; k++) i = i & 1 ? 0xedb88320 ^ i >>> 1 : i >>> 1;
	return i;
});
function crc32(b) {
	let c = 0xffffffff;
	for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ c >>> 8;
	return ~c >>> 0;
}

// stored, no compression: the firmware is scrambled and wouldn't shrink much
function zip(files) {
	const parts = [], dir = [], enc = new TextEncoder();
	let off = 0;
	for (const [name, data] of files) {
		const nm = enc.encode(name), h = new DataView(new ArrayBuffer(30)), c = new DataView(new ArrayBuffer(46));
		const crc = crc32(data);
		h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(12, 0x5d98, true);
		h.setUint32(14, crc, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true);
		h.setUint16(26, nm.length, true);
		c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(14, 0x5d98, true);
		c.setUint32(16, crc, true); c.setUint32(20, data.length, true); c.setUint32(24, data.length, true);
		c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
		parts.push(h.buffer, nm, data); dir.push(c.buffer, nm);
		off += 30 + nm.length + data.length;
	}
	const len = dir.reduce((s, x) => s + x.byteLength, 0), e = new DataView(new ArrayBuffer(22));
	e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true);
	e.setUint32(12, len, true); e.setUint32(16, off, true);
	return new Blob([...parts, ...dir, e.buffer], { type: 'application/zip' });
}

const get = async (base, f) => {
	const r = await fetch(base + f);
	if (!r.ok) throw Error('could not download ' + f);
	return r;
};

async function build(input, base, say) {
	let fw = input;
	if (fw.length !== SIZE) {
		say('Unpacking...');
		try { fw = unlzma(fw); } catch (e) { throw Error("That isn't the E-M10 Mark I 1.4 firmware. Nothing was made."); }
	}
	say('Checking the firmware...');
	if (await sha256(fw) !== STOCK) throw Error("That isn't the stock E-M10 Mark I 1.4 firmware. Nothing was made.");
	const stock = fw.slice();
	say('Adding the loader...');
	const gz = (await get(base, 'adabit56.xor.gz')).body.pipeThrough(new DecompressionStream('gzip')).getReader();
	let at = 0;
	for (let r; !(r = await gz.read()).done;) for (let i = 0; i < r.value.length; i++) fw[at++] ^= r.value[i];
	if (at !== SIZE || await sha256(fw) !== BUILT) throw Error('The finished firmware failed its check. Reload the page and try again.');
	const files = [['DCOLYMP/E1131400.BIN', fw]];
	for (const p of PLUGINS) files.push(['PLUGINS/' + p + '.EMP', new Uint8Array(await (await get(base, p + '.EMP')).arrayBuffer())]);
	files.push(['PLUGINS/STARTING.TXT', new TextEncoder().encode(STARTING)]);
	return { card: zip(files), recovery: zip([['DCOLYMP/E1131400.BIN', stock]]) };
}

if (typeof document !== 'undefined') {
	const $ = id => document.getElementById(id), say = t => { $('patch-status').textContent = t; };
	const link = (id, blob) => { $(id).href = URL.createObjectURL(blob); };
	$('patch-file').addEventListener('change', async e => {
		const f = e.target.files[0];
		if (!f) return;
		$('patch-done').hidden = true;
		say('Reading...');
		await new Promise(r => setTimeout(r, 50));
		try {
			const out = await build(new Uint8Array(await f.arrayBuffer()), 'install/', say);
			link('patch-card', out.card); link('patch-recovery', out.recovery);
			$('patch-done').hidden = false;
			say('Done. The firmware checked out.');
		} catch (err) { say(err.message); }
	});
} else if (typeof module !== 'undefined') module.exports = { build, unlzma };
