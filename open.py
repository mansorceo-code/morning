# Unlocks tools.bin into /tmp/tools with the key in MORNING_KEY
import io,os,subprocess,sys,tarfile
try: from cryptography.hazmat.primitives.ciphers.aead import AESGCM
except ImportError: subprocess.run([sys.executable,'-m','pip','install','--break-system-packages','-q','cryptography'],check=True); from cryptography.hazmat.primitives.ciphers.aead import AESGCM
b=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'tools.bin'),'rb').read()
t=AESGCM(bytes.fromhex(os.environ['MORNING_KEY'])).decrypt(b[:12],b[12:],None)
tarfile.open(fileobj=io.BytesIO(t)).extractall('/tmp/tools',filter='data'); print('tools ready')
