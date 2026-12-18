# -*- coding: utf-8 -*-
"""
    ReAuthorize - every message to the backup server carries a signature (1.5.2)

    The signature is made from this release's number and key and from the message itself (the device, its key, the
    action and the backup sent), so it cannot be moved to another message. api.php checks it (auth_meta 'sign_keys').
    A new release gets a new pair: tools/new_signing_key.py.

    From 1.5.3 the key is also tied to the id of the add-on that is running, read from Kodi each time. The backup
    server is for the official ReAuthorize only: a copy published under another add-on id signs with a key the
    server does not hold, and its backups are refused.
"""

import hashlib
import hmac

_N = '3'
_A = 'effdb51355a969f3184a526b12c968eb945e7255a02d07d2ec1c3bbc2e75267c'
_B = '3fa733610fac03265cddc388dc0568656f94b51329bad3badf395e0078168c81'


def _addon_id():
    try:
        import xbmcaddon
        return xbmcaddon.Addon().getAddonInfo('id') or ''
    except Exception:
        return ''


def _k():
    base = bytes(x ^ y for x, y in zip(bytes.fromhex(_B), bytes.fromhex(_A)))[::-1]
    return hmac.new(base, _addon_id().encode('utf-8'), hashlib.sha256).digest()


def sign(payload):
    """{'sn': release number, 'sig': signature} for a message, to be added to it."""
    body = hashlib.sha256(str(payload.get('vault_data') or '').encode('utf-8')).hexdigest()
    text = '|'.join((_N, payload.get('device_id') or '', payload.get('device_key') or '',
                     payload.get('action') or '', body))
    return {'sn': _N, 'sig': hmac.new(_k(), text.encode('utf-8'), hashlib.sha256).hexdigest()}
