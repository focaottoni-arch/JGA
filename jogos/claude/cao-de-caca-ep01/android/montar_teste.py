"""Monta o APK de teste: compila Principal.java (javac + dalvik-exchange, sem o SDK completo), reaproveita os recursos do APK oficial
(res/ não mudou), troca os assets, ajusta o manifesto binário e assina no esquema v2."""
import struct,zipfile,hashlib,os,sys
from cryptography.hazmat.primitives import serialization as S,hashes
from cryptography.hazmat.primitives.asymmetric import rsa,padding
from cryptography import x509
from cryptography.x509.oid import NameOID
import datetime
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))+'/'
u32=lambda n:struct.pack('<I',n); lp=lambda b:u32(len(b))+b
def partes(d):
    e=d.rfind(b'PK\5\6'); cd=struct.unpack_from('<I',d,e+16)[0]
    if d[cd-16:cd]==b'APK Sig Block 42':
        n=struct.unpack_from('<Q',d,cd-24)[0]; ini=cd-n-8
    else: ini=cd
    return d[:ini],d[ini:cd],d[cd:e],d[e:e+16]+u32(ini)+d[e+20:]
def digest(a,c,e):
    hs=[hashlib.sha256(b'\xa5'+u32(len(k))+k).digest() for s in(a,c,e) for i in range(0,len(s),1<<20) for k in[s[i:i+(1<<20)]]]
    return hashlib.sha256(b'\x5a'+u32(len(hs))+b''.join(hs)).digest()
def bloco(d):
    b=partes(d)[1]; p=8; o={}
    while p<len(b)-24:
        n,i=struct.unpack_from('<QI',b,p); o[i]=b[p+12:p+8+n]; p+=8+n
    return o
def ler(b):
    o=[]; p=0
    while p<len(b): n=struct.unpack_from('<I',b,p)[0]; o.append(b[p+4:p+4+n]); p+=4+n
    return o
def verifica(arq):
    d=open(arq,'rb').read(); a,_,c,e=partes(d); v2=bloco(d)[0x7109871a]
    sd,sigs,pub=ler(ler(ler(v2)[0])[0]); dg,certs=ler(sd)[:2]
    ok=False
    for x in ler(dg):
        alg=struct.unpack_from('<I',x)[0]
        if alg in(0x101,0x103): ok=x[8:]==digest(a,c,e)
    k=S.load_der_public_key(pub); s=ler(sigs)[0]; alg=struct.unpack_from('<I',s)[0]
    if alg==0x103: k.verify(s[8:],sd,padding.PKCS1v15(),hashes.SHA256())
    cert=ler(certs)[0]
    return dict(digest=ok,alg=hex(alg),cert=hashlib.sha256(cert).hexdigest()[:16],chave=x509.load_der_x509_certificate(cert).public_key().public_bytes(S.Encoding.DER,S.PublicFormat.SubjectPublicKeyInfo)==pub)
def manifesto(d,troca,code):
    h,=struct.unpack_from('<H',d,10); sz,n,st,fl,ss,sts=struct.unpack_from('<6I',d,12); base=8
    s=[]
    for i in range(n):
        o=base+ss+struct.unpack_from('<I',d,base+h+4*i)[0]; l,=struct.unpack_from('<H',d,o); s.append(d[o+2:o+2+2*l].decode('utf-16le'))
    for k,v in troca.items(): assert s.count(k)==1,k; s[s.index(k)]=v
    off=[];b=b''
    for x in s: off.append(len(b)); e=x.encode('utf-16le'); b+=struct.pack('<H',len(e)//2)+e+b'\0\0'
    b+=b'\0'*(-len(b)%4)
    pool=struct.pack('<HHI5I',1,28,28+4*n+len(b),n,0,fl,28+4*n,0)+b''.join(map(u32,off))+b
    resto=bytearray(d[base+sz:]); mapa=d[base+sz:]
    # versionCode: primeiro atributo inteiro cujo nome é a string 0
    p=0;feito=0
    while p<len(resto):
        t,hh,l=struct.unpack_from('<HHI',resto,p)
        if t==0x102:
            ast,asz,ac=struct.unpack_from('<HHH',resto,p+24)
            for i in range(ac):
                q=p+16+ast+i*asz
                if struct.unpack_from('<I',resto,q+4)[0]==0: struct.pack_into('<I',resto,q+16,code); feito+=1
        p+=l
    assert feito==1
    return struct.pack('<HHI',3,8,8+len(pool)+len(resto))+pool+bytes(resto)
def compila():
    # Mesmos passos do montar.sh. No Ubuntu: apt install default-jdk-headless dalvik-exchange libandroid-23-java
    import subprocess,tempfile
    jar=os.environ.get('ANDROID_JAR','/usr/lib/android-sdk/platforms/android-23/android.jar')
    with tempfile.TemporaryDirectory() as t:
        os.makedirs(t+'/molde/android/webkit'); os.makedirs(t+'/moldec'); os.makedirs(t+'/cls')
        m=t+'/molde/android/webkit/RenderProcessGoneDetail.java'; open(m,'w').write('package android.webkit; public abstract class RenderProcessGoneDetail { }')
        j=['javac','-nowarn','-source','8','-target','8','-encoding','UTF-8','-bootclasspath']
        subprocess.run(j+[jar,'-d',t+'/moldec',m],check=True,stderr=subprocess.PIPE)
        r=subprocess.run(j+[jar+':'+t+'/moldec','-d',t+'/cls',R+'android/src/jogo/surpresa/Principal.java'],stderr=subprocess.PIPE,text=True)
        if r.returncode: sys.exit(r.stderr)
        subprocess.run(['dalvik-exchange','--dex','--min-sdk-version=24','--output='+t+'/classes.dex',t+'/cls'],check=True)
        return open(t+'/classes.dex','rb').read()
def monta(sai,pacote,nome,versao,code,chave):
    z=zipfile.ZipFile(R+'cao-de-caca.apk'); itens=[('AndroidManifest.xml',manifesto(z.read('AndroidManifest.xml'),{'jogo.caodecaca':pacote,'3.4.5':versao,'Cão de Caça':nome},code))]
    for n in z.namelist():
        if n.startswith('res/') or n=='resources.arsc': itens.append((n,z.read(n)))
    itens.append(('classes.dex',compila()))
    for raiz in['index.html','motor','fonte']+sorted(x for x in os.listdir(R) if x.startswith('temporada-')):
        for dp,dn,fs in ([('',[],[raiz])] if raiz=='index.html' else os.walk(R+raiz)):
            for f in sorted(fs):
                if f.endswith('.md'):continue
                q=os.path.join(dp,f) if dp else R+f; itens.append(('assets/'+os.path.relpath(q,R),open(q,'rb').read()))
    seco=('.png','.jpg','.arsc','.ogg','.mp3','.wav','.m4a','.webp')
    with open(sai+'.tmp','wb') as fo, zipfile.ZipFile(fo,'w') as o:
        for n,b in itens:
            i=zipfile.ZipInfo(n,(1980,1,1,0,0,0)); i.create_system=0
            i.compress_type=zipfile.ZIP_STORED if n.endswith(seco) else zipfile.ZIP_DEFLATED
            if i.compress_type==0:
                f=-(fo.tell()+30+len(n.encode()))%4
                if f: i.extra=b'\0'*f
            o.writestr(i,b,compresslevel=9)
    a,_,c,e=partes(open(sai+'.tmp','rb').read()); os.remove(sai+'.tmp')
    if not os.path.exists(chave):
        k=rsa.generate_private_key(65537,2048); nm=x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,'Cao de Caca Teste')]); t=datetime.datetime(2026,1,1)
        ct=x509.CertificateBuilder().subject_name(nm).issuer_name(nm).public_key(k.public_key()).serial_number(1).not_valid_before(t).not_valid_after(t+datetime.timedelta(36500)).sign(k,hashes.SHA256())
        open(chave,'wb').write(k.private_bytes(S.Encoding.PEM,S.PrivateFormat.PKCS8,S.NoEncryption())+ct.public_bytes(S.Encoding.PEM)); os.chmod(chave,0o600)
    pem=open(chave,'rb').read(); k=S.load_pem_private_key(pem,None); ct=x509.load_pem_x509_certificate(pem).public_bytes(S.Encoding.DER)
    sd=lp(lp(u32(0x103)+lp(digest(a,c,e))))+lp(lp(ct))+lp(b'')
    sig=k.sign(sd,padding.PKCS1v15(),hashes.SHA256()); pub=k.public_key().public_bytes(S.Encoding.DER,S.PublicFormat.SubjectPublicKeyInfo)
    v=lp(lp(lp(sd)+lp(lp(u32(0x103)+lp(sig)))+lp(pub)))
    par=struct.pack('<QI',len(v)+4,0x7109871a)+v; n=len(par)+24
    bl=struct.pack('<Q',n)+par+struct.pack('<Q',n)+b'APK Sig Block 42'
    open(sai,'wb').write(a+bl+c+e[:16]+u32(len(a)+len(bl))+e[20:])
if __name__=='__main__':
    # Uso: CHAVE=/caminho/fora/do/repositorio/teste.pem python3 android/montar_teste.py saida.apk   (precisa de: pip install cryptography)
    # Se a chave não existir, cria uma. Ela NUNCA entra no repositório. A versão e o código vêm do AndroidManifest.xml.
    import re
    m=open(R+'android/AndroidManifest.xml',encoding='utf-8').read()
    chave=os.environ['CHAVE']; s=sys.argv[1] if len(sys.argv)>1 else 'teste.apk'
    monta(s,'jogo.caodecaca.testeep03','Cão de Caça EP03',re.search('versionName="([^"]+)',m)[1],int(re.search('versionCode="([0-9]+)',m)[1]),chave)
    print(verifica(s),os.path.getsize(s))
