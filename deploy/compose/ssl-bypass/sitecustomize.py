"""Disable SSL certificate verification for all Python HTTP clients.

WARNING: Dev/test use only. Do not use in production.

Mount into containers via docker-compose volumes and set PYTHONPATH
so Python auto-loads this module on startup. This monkeypatches
ssl.create_default_context() to disable hostname checking and cert
verification, which makes httpx, requests, and the OpenAI client
accept self-signed certificates (e.g., on-prem DGX NIMs behind nginx).

Activation (in .env):
    export SSL_BYPASS_SITECUSTOMIZE=${PWD}/ssl-bypass/sitecustomize.py
    export PYTHONPATH_OVERRIDE=/opt/ssl-bypass
"""

import ssl

_original_create_default_context = ssl.create_default_context


def _no_verify_context(*args, **kwargs):
    ctx = _original_create_default_context(*args, **kwargs)
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE
    return ctx


ssl.create_default_context = _no_verify_context
