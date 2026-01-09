import os, base64, secrets, marshal, zlib, subprocess, sys, random, time, math, string
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

# Directory setup
OUT_DIR = "/sdcard/Enc2"

def generate_massive_junk():
    """RAM-friendly High Density Junk: 20MB+ size without MemoryError"""
    # 4000 lines * ~5KB per line = ~20MB
    # Ye compiler ke liye aasaan hai lekin hacker ke liye headache
    junk_lines = []
    for i in range(4000):
        # 5000 characters ki ek bhari-bharkam string
        big_data = secrets.token_hex(2500) 
        junk_lines.append(f"    v_{i} = '{big_data}'")
    return "\n".join(junk_lines)

def machine_transform(data: bytes):
    """New Layer: Machine Format (Base85 + ROT13)"""
    compressed = zlib.compress(data)
    b85 = base64.b85encode(compressed).decode()
    return b85.translate(str.maketrans(string.ascii_letters, string.ascii_letters[13:] + string.ascii_letters[:13]))

def aes_encrypt(data: bytes):
    """ORIGINAL AE3 LOGIC: 100% SAME"""
    key = AESGCM.generate_key(bit_length=256)
    aes = AESGCM(key)
    nonce = secrets.token_bytes(12)
    encrypted = aes.encrypt(nonce, data, None)
    return key, nonce + encrypted

def obfuscate_key(key: bytes):
    """ORIGINAL AE3 LOGIC: 100% SAME"""
    parts = [key[i:i+8] for i in range(0, len(key), 8)]
    secret = secrets.randbelow(150) + 50
    obf = []
    for idx, p in enumerate(parts):
        x = bytes([(b ^ (secret + idx)) & 0xFF for b in p])
        b64 = base64.b64encode(x).decode().replace('=', '')
        obf.append((idx, b64))
    random.shuffle(obf)
    return obf, secret

def build(input_py):
    os.makedirs(OUT_DIR, exist_ok=True)
    module_name = os.path.splitext(os.path.basename(input_py))[0]

    with open(input_py, "rb") as f:
        original = f.read()

    # Step 1: New Unreadable Layer
    scrambled_data = machine_transform(original).encode()
    
    # Step 2: AES + Marshal + Zlib (Original Logic)
    key, encrypted = aes_encrypt(scrambled_data)
    obf_parts, secret_val = obfuscate_key(key)
    payload = base64.b64encode(zlib.compress(marshal.dumps(encrypted))).decode()

    print("⚡ Generating High-Density Junk (20MB+)...")
    bloat_code = generate_massive_junk()

    # --- FULL HARDENED CYTHON PAYLOAD ---
    pyx_code = f'''
# cython: language_level=3
import base64, marshal, zlib, sys, time, math, random, string
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

_DATA_VAR = "{payload}"
_PARTS_VAR = {obf_parts}
_S_VAL = {secret_val}

def _SIZE_BLOATER():
{bloat_code}
    return True

def _CHECK_ENV():
    # Original Anti-Debug Logic
    if hasattr(sys, 'gettrace') and sys.gettrace() is not None: sys.exit(0)
    if any(m in sys.modules for m in ['frida', 'debugpy', 'pydevd']): sys.exit(0)

def _TIMER_TRAP():
    # Original Timer Logic
    t_start = time.time()
    _check = [math.sqrt(i) for i in range(1000)]
    if (time.time() - t_start) > 0.05: sys.exit(0)

def _GET_K():
    _CHECK_ENV()
    res = [None] * len(_PARTS_VAR)
    for i, p in _PARTS_VAR:
        pad = p + "=" * ((4 - len(p) % 4) % 4)
        raw = base64.b64decode(pad)
        res[i] = bytes([(b ^ (_S_VAL + i)) & 0xFF for b in raw])
    return b"".join(res)

def run():
    _SIZE_BLOATER()
    _CHECK_ENV()
    _TIMER_TRAP()
    try:
        # Original Decryption Flow
        _p = marshal.loads(zlib.decompress(base64.b64decode(_DATA_VAR)))
        _k = _GET_K()
        _dec = AESGCM(_k).decrypt(_p[:12], _p[12:], None).decode()
        
        # New Unwrapping Layer
        _rot = _dec.translate(str.maketrans(string.ascii_letters[13:] + string.ascii_letters[:13], string.ascii_letters))
        _final = zlib.decompress(base64.b85decode(_rot))
        
        exec(_final, {{"__name__": "__main__", "__file__": "{module_name}"}})
    except:
        pass
'''

    pyx_path = os.path.join(OUT_DIR, f"{module_name}.pyx")
    with open(pyx_path, "w") as f:
        f.write(pyx_code)

    # Setup.py generation
    setup_code = "from setuptools import setup\nfrom Cython.Build import cythonize\nsetup(ext_modules=cythonize('" + module_name + ".pyx'))"
    with open(os.path.join(OUT_DIR, "setup.py"), "w") as f:
        f.write(setup_code)

    try:
        print("🔨 Compiling 20MB+ Binary (RAM-Safe Mode)...")
        subprocess.check_call([sys.executable, "setup.py", "build_ext", "--inplace"], cwd=OUT_DIR)
        
        # Cleanup
        for ext in [".pyx", ".c", ".o", "setup.py"]:
            for file in os.listdir(OUT_DIR):
                if file.endswith(ext): os.remove(os.path.join(OUT_DIR, file))
        
        print(f"\n✅ SUCCESS! Extreme Module Ready in {OUT_DIR}")
    except Exception as e:
        print(f"❌ Error during compilation: {e}")

if __name__ == "__main__":
    src = input("📥 Enter .py file path: ").strip()
    if os.path.isfile(src): build(src)