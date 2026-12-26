// The profile holds a non-exportable key separately from chrome.storage.local.
// All operations run under the same localOperation lock, including clear-all.
const database = "leetcoach-local-key";
const prefix = "lc1:";
const encoder = new TextEncoder();

function completed(request: IDBRequest) {
  return new Promise<void>((resolve, reject) => {
    request.onsuccess = () => resolve();
    request.onerror = () => reject(request.error);
  });
}

async function localKey(create: boolean): Promise<CryptoKey> {
  const open = indexedDB.open(database, 1);
  open.onupgradeneeded = () => open.result.createObjectStore("keys");
  await completed(open);
  const db = open.result;
  try {
    const read = db.transaction("keys").objectStore("keys").get("local");
    await completed(read);
    if (read.result) return read.result;
    if (!create) throw new Error("Missing local key");
    const key = await crypto.subtle.generateKey({ name: "AES-GCM", length: 256 }, false, ["encrypt", "decrypt"]);
    const tx = db.transaction("keys", "readwrite");
    tx.objectStore("keys").add(key, "local");
    await new Promise<void>((resolve, reject) => {
      tx.oncomplete = () => resolve();
      tx.onabort = () => reject(tx.error);
    });
    return key;
  } finally {
    db.close();
  }
}

function encode(bytes: Uint8Array) {
  let text = "";
  for (let i = 0; i < bytes.length; i += 32768)
    text += String.fromCharCode(...bytes.subarray(i, i + 32768));
  return btoa(text);
}

export async function readLocal(storage: chrome.storage.StorageArea, name: string) {
  const raw = (await storage.get(name))[name];
  if (typeof raw !== "string") return { value: raw, legacy: raw !== undefined };
  if (!raw.startsWith(prefix)) throw new Error("Unknown local format");
  const bytes = Uint8Array.from(atob(raw.slice(prefix.length)), ch => ch.charCodeAt(0));
  const plaintext = await crypto.subtle.decrypt({
    name: "AES-GCM", iv: bytes.subarray(0, 12), additionalData: encoder.encode(name)
  }, await localKey(false), bytes.subarray(12));
  return { value: JSON.parse(new TextDecoder().decode(plaintext)), legacy: false };
}

export async function writeLocal(storage: chrome.storage.StorageArea, name: string, value: unknown) {
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const ciphertext = await crypto.subtle.encrypt({
    name: "AES-GCM", iv, additionalData: encoder.encode(name)
  }, await localKey(true), encoder.encode(JSON.stringify(value)));
  await storage.set({ [name]: prefix + encode(iv) + encode(new Uint8Array(ciphertext)) });
}

export async function removeLocalKey() {
  const deletion = indexedDB.deleteDatabase(database);
  await new Promise<void>((resolve, reject) => {
    deletion.onsuccess = () => resolve();
    deletion.onblocked = () => reject(new Error("Key storage busy"));
    deletion.onerror = () => reject(deletion.error);
  });
}
