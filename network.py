import subprocess
import os

def ping(host):
    subprocess.run(["ping", "-n", "1", "--", host], check=True)



def trace(host):
    os.system("tracert " + host)