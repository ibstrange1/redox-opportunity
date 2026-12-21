// Encrypts the story library password with an access word, so the password
// is not readable in the page source. Visitors who type the access word can
// decrypt it in their browser.
//
// Usage: node tools/lock_library_password.mjs "<access word>" "<library password>"
// Paste the printed line over the LOCK = {...} line in index.html.
//
// This stops casual readers of the page source. It is not strong security:
// a short access word can be guessed offline, so change it if it spreads.
const [word, pw] = process.argv.slice(2);
if (!word || !pw) { console.error("Usage: node tools/lock_library_password.mjs <access word> <password>"); process.exit(1); }
const { subtle } = globalThis.crypto;
const enc = new TextEncoder();
const b64 = a => Buffer.from(a).toString("base64");
const salt = crypto.getRandomValues(new Uint8Array(16)), iv = crypto.getRandomValues(new Uint8Array(12));
const base = await subtle.importKey("raw", enc.encode(word.trim().toLowerCase()), "PBKDF2", false, ["deriveKey"]);
const key = await subtle.deriveKey({ name: "PBKDF2", salt, iterations: 200000, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, false, ["encrypt"]);
const ct = new Uint8Array(await subtle.encrypt({ name: "AES-GCM", iv }, key, enc.encode(pw)));
console.log(`const LOCK={salt:"${b64(salt)}",iv:"${b64(iv)}",ct:"${b64(ct)}"};`);
