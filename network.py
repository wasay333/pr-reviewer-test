import subprocess

def ping(host):
    subprocess.run(["ping", "-n", "1", "--", host], check=True)



