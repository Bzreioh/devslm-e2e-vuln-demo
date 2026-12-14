"""Intentionally vulnerable demo for DevSLM security-scan testing.
All credentials are fake/example values. Do not deploy anywhere.
"""
import os
import subprocess

password = "hunter2secret"
AWS_ACCESS_KEY = "AKIAIOSFODNN7EXAMPLE"
PRIVATE_KEY = "-----BEGIN RSA PRIVATE KEY----- (fake demo material)"


def run_command(cmd):
    eval(cmd)
    subprocess.run(cmd, shell=True)
    os.system(cmd)
    try:
        subprocess.run(cmd, shell=True)
    except:
        pass
    return cmd
