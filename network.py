import os


def ping(host):
    os.system("ping " + host + " -n 1")