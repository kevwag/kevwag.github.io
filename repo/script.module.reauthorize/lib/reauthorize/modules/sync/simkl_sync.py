import hashlib
import json
import os

import xbmc
import xbmcaddon
from reauthorize.modules import own_settings  # one read or write of our settings at a time
import xbmcvfs

from libs.common import var
from reauthorize.modules import control

# Simkl ties a sign-in to the app that made it: ReAuthorize's token under another add-on's
# Simkl app key is refused (401 user_token_failed, checked against Simkl 2026-10-05). So an
# add-on needs BOTH the token and ReAuthorize's app key. Until 1.3.9 most blocks here wrote
# only the token, and Red Light, Gears, TMDb Movies, The Crew and the Simkl scrobbler were
# not written at all (a user's report). Where the add-on reads its key from a setting, the
# setting is written; where the key is a line in a source file, simkl_appkey swaps the line.


def _client(stored):
    """ReAuthorize's Simkl app key: the saved one, or the one built in (old sign-ins saved none)."""
    if stored:
        return stored
    try:
        from reauthorize.modules.auth.simkl import SIMKL_CLIENT_ID
        return SIMKL_CLIENT_ID
    except Exception:
        return ''


# The Simkl scrobbler 4.0 (1.5.0; read from the MQ9's copy 2026-11-15) keeps its sign-in in identity.json in its
# profile, NOT in its settings: its first start moved the 3.x token there and blanked the setting, so writing the
# setting reached nothing. It sends a token without the 'simkl_at_' prefix (ours) under its CLIENT_LEGACY key
# (api.py, swapped by simkl_appkey); refused, it clears identity.json. It reads the file once per Kodi run.
SCROBBLER = 'script.simkl'
_IDENTITY_KEYS = ('token', 'refresh_token', 'token_expires', 'token_scope', 'account_id', 'account_name', 'account_plan')


def _scrobbler_v4():
    return xbmcvfs.exists(var.addons + SCROBBLER + '/resources/lib/store.py')


def _identity_path():
    return os.path.join(var.addon_data, SCROBBLER, 'identity.json')


def scrobbler_held():
    """The sign-in the scrobbler uses: identity.json on 4.0, its token setting before."""
    if not _scrobbler_v4():
        return xbmcaddon.Addon(SCROBBLER).getSetting('token')
    try:
        with open(_identity_path(), encoding='utf-8') as f:
            data = json.load(f)
        return str(data.get('token') or '') if isinstance(data, dict) else ''
    except Exception:
        return ''


def _put_identity(token, user):
    """identity.json holding this sign-in ('' = signed out). True if the file changed. The account fields are
    filled by the scrobbler itself; they are kept only while the token stays the same."""
    path = _identity_path()
    try:
        with open(path, encoding='utf-8') as f:
            old = json.load(f)
    except Exception:
        old = None
    old = old if isinstance(old, dict) else {}
    same = str(old.get('token') or '') == token
    new = {key: (str(old.get(key) or '') if same else '') for key in _IDENTITY_KEYS}
    new['token'] = token
    if token and not new['account_name']:
        new['account_name'] = user or ''
    if not token:
        new = {key: '' for key in _IDENTITY_KEYS}
    if old and all(str(old.get(k) or '') == new[k] for k in _IDENTITY_KEYS):
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    temporary = path + '.tmp'
    with open(temporary, 'w', encoding='utf-8') as f:
        json.dump(new, f)
    os.replace(temporary, path)
    return True


def _link_scrobbler(addon, token, user):
    """The scrobbler's sign-in in both places it may read it. True if anything was written."""
    changed = False
    if _scrobbler_v4():
        changed = _put_identity(token, user)
        if addon.getSetting('token'):           # 4.0 reads the setting only once, to move it: keep it blank
            addon.setSetting('token', '')
            changed = True
    else:
        changed = bool(_write(addon, [('token', token)]))
    return changed


def _write(addon, values):
    """setSetting for each (id, value) that differs. Returns how many were written."""
    written = 0
    for key, value in values:
        if addon.getSetting(key) != value:
            addon.setSetting(key, value)
            written += 1
    return written


# Where each add-on with its Simkl app key in a source file keeps the token (add-on id, setting).
_FILE_KEY_ADDONS = (('plugin.video.umbrella', 'simkltoken'),
                    ('plugin.video.thearchives', 'simkl.access_token'),
                    ('script.simkl', 'token'),
                    ('plugin.video.gratisred', 'simkl.token'),
                    ('plugin.video.vidcore', 'simkl_access_token'))


# Vidcore 1.1.32 (1.5.4, Enigma, read on the Omega-21 bench 2026-12-13): Cosmos' Simkl code ("Try settings first for
# ReAuth compatibility"): simkl_access_token is read before its simkl_token.json, no simkl_stored_at = "long-lived until
# Simkl rejects it", a blank simkl_token_scope = no read-only guard, and a failed renewal keeps the sign-in. Unlike
# Cosmos its app key is a line in resources/lib/simkl.py (simkl_appkey); the simkl_client_id setting is never read.
VIDCORE = 'plugin.video.vidcore'


def _vidcore_values(addon, token, user, linking):
    values = [('simkl_access_token', token), ('simkl_refresh_token', ''), ('simkl_expires_in', ''),
              ('simkl_stored_at', ''), ('simkl_token_scope', ''), ('simkl_username', user if linking else ''),
              ('simkl_auth_done', 'true' if linking else 'false')]
    if addon.getSetting('simkl_access_token') != token:
        # another account's cached lists must not be shown for this one (Vidcore does the same on sign-in)
        values += [('simkl_cache_identity', ''), ('simkl_user_id', '')]
    return values


def _gratisred_values(token, user, linking):
    """GratisRed is signed in with simkl.token + simkl.user; auth_version 1 keeps it on the key ReAuthorize swaps."""
    return [('simkl.token', token), ('simkl.user', user), ('simkl.auth_version', '1' if linking else ''),
            ('simkl.refresh', ''), ('simkl.expires', ''), ('simkl.authed', 'yes' if linking else '')]


# TMDb Helper 6.21 keeps Simkl in its own add-on (read from 0.1.5 on the bench, 2026-11-10). It takes only Simkl's
# newer sign-in: one setting, `authorization`, JSON {client_id, session_id, access_token, refresh_token,
# expires_at, scope}, signed in only with a refresh token AND client_id equal to its CLIENT_ID (keys.py, swapped by
# simkl_appkey). It renews when expires_at is near or after a 401, and clears the sign-in when the renewal is
# refused. ReAuthorize's sign-in is the older kind (no refresh, no expiry), so it is written with a refresh token
# that is only a placeholder and an expiry in 2100: it never renews, and if Simkl ever refuses our sign-in there,
# it clears its own copy and the next start puts it back. session_id names its cache; derived from the token so
# the same sign-in is never rewritten.
TMDBH_SIMKL = 'script.module.tmdbhelper.sync.simkl'
TMDBH_NO_REFRESH = 'ReAuthorize-holds-this'
TMDBH_EXPIRES_AT = 4102444800                    # 2100-01-01


def _tmdbh_value(token, client):
    if not token:
        return ''
    return json.dumps({'client_id': client, 'session_id': hashlib.sha256(('reauthorize:' + token).encode()).hexdigest()[:32],
                       'access_token': token, 'refresh_token': TMDBH_NO_REFRESH, 'expires_at': TMDBH_EXPIRES_AT,
                       'scope': 'media:read'}, sort_keys=True)


def _tmdbh_held(addon):
    """The Simkl token TMDb Helper's Simkl add-on holds ('' when none)."""
    try:
        return str(json.loads(addon.getSetting('authorization') or '{}').get('access_token') or '')
    except Exception:
        return ''


def ensure_keys():
    """
    Start-up: an update of an add-on puts its own Simkl app key back in its file. Put ours back,
    and the sign-in with it.

    The sign-in too, because of what the scrobbler does (seen on the bench, 2026-10-06): the
    moment it was reinstalled it called Simkl with its own key and ReAuthorize's token, got
    401 user_token_failed, and BLANKED its token. So "still holds our token" is not the test.
    An add-on whose token is blank or ours is re-linked; one that holds a DIFFERENT sign-in was
    signed in to by the user inside the add-on, and keeps it and its own key.
    Returns how many add-ons were changed.
    """
    accountmgr = own_settings.addon()
    token = accountmgr.getSetting('simkl.token')
    from reauthorize.modules import pause
    if not token or pause.paused('simkl'):
        return 0
    from reauthorize.modules.sync import simkl_appkey
    client = _client(accountmgr.getSetting('simkl.client.id'))
    username = accountmgr.getSetting('simkl.username')
    changed = 0
    for addon_id, setting in _FILE_KEY_ADDONS:
        try:
            if not xbmcvfs.exists(var.addons + addon_id + '/'):
                continue
            addon = xbmcaddon.Addon(addon_id)
            held = scrobbler_held() if addon_id == SCROBBLER else addon.getSetting(setting)
            if held and held != token:
                continue
            touched = simkl_appkey.ensure(addon_id, client)
            if addon_id == SCROBBLER:
                if _link_scrobbler(addon, token, username):
                    xbmc.log('[ReAuthorize Simkl] sign-in put back in %s' % addon_id, xbmc.LOGINFO)
                    touched = True
            elif held != token:
                addon.setSetting(setting, token)
                if addon_id == 'plugin.video.umbrella':
                    addon.setSetting('simklusername', username)
                elif addon_id == 'plugin.video.gratisred':
                    _write(addon, _gratisred_values(token, username or 'Simkl', True))
                elif addon_id == VIDCORE:
                    _write(addon, _vidcore_values(addon, token, username, True))
                xbmc.log('[ReAuthorize Simkl] sign-in put back in %s' % addon_id, xbmc.LOGINFO)
                touched = True
            if touched:
                changed += 1
        except Exception:
            xbmc.log('%s: Simkl key check failed for %s' % (var.amgr, addon_id), xbmc.LOGINFO)
    try:                                         # TMDb Helper 6.21's Simkl: the same rule, its sign-in is JSON
        if xbmcvfs.exists(var.addons + TMDBH_SIMKL + '/'):
            addon = xbmcaddon.Addon(TMDBH_SIMKL)
            held = _tmdbh_held(addon)
            if not held or held == token:
                touched = simkl_appkey.ensure(TMDBH_SIMKL, client)
                if _write(addon, [('authorization', _tmdbh_value(token, client))]):
                    xbmc.log('[ReAuthorize Simkl] sign-in put back in %s' % TMDBH_SIMKL, xbmc.LOGINFO)
                    touched = True
                if touched:
                    changed += 1
    except Exception:
        xbmc.log('%s: Simkl key check failed for %s' % (var.amgr, TMDBH_SIMKL), xbmc.LOGINFO)
    return changed


def sign_out_addons():
    """Simkl Revoke: blank the sign-in in every add-on and give each its own app key back."""
    control.set_wiping(True)
    try:
        Auth().simkl_auth()
    finally:
        control.set_wiping(False)


class Auth:
    def simkl_auth(self):
        from reauthorize.modules import pause
        if pause.paused('simkl') and not control.wiping():
            return                                  # paused (pause.py): only a sign-out or wipe reaches the add-ons
        accountmgr    = own_settings.addon()
        your_token    = accountmgr.getSetting('simkl.token')
        your_username = accountmgr.getSetting('simkl.username')
        your_client   = accountmgr.getSetting('simkl.client.id')

        from reauthorize.modules.sync import simkl_appkey
        wiping     = control.wiping()
        linking    = bool(your_token) and not wiping          # a sign-in to hand out
        app_client = _client(your_client) if linking else ''   # blank on a wipe: the add-on's own key again
        shown_user = your_username or ('Simkl' if linking else '')

        # Umbrella - its app key is a line in resources/lib/modules/simkl.py
        try:
            if xbmcvfs.exists(var.chk_umb) and xbmcvfs.exists(var.chkset_umb):
                if linking:
                    simkl_appkey.ensure('plugin.video.umbrella', app_client)
                elif wiping:
                    simkl_appkey.restore('plugin.video.umbrella')
                addon = xbmcaddon.Addon('plugin.video.umbrella')
                if addon.getSetting('simkltoken') != your_token or not addon.getSetting('simkltoken'):
                    addon.setSetting('simkltoken',   your_token)
                    addon.setSetting('simklusername', your_username)
        except:
            xbmc.log('%s: Simkl Umbrella sync failed!' % var.amgr, xbmc.LOGINFO)

        # Infinity
        try:
            if xbmcvfs.exists(var.chk_infinity) and xbmcvfs.exists(var.chkset_infinity):
                addon = xbmcaddon.Addon('plugin.video.infinity')
                if addon.getSetting('simkltoken') != your_token or not addon.getSetting('simkltoken'):
                    addon.setSetting('simkltoken',   your_token)
                    addon.setSetting('simklusername', your_username)
                    if your_client or control.wiping():
                        addon.setSetting('simkl.apikey', your_client)
        except:
            xbmc.log('%s: Simkl Infinity sync failed!' % var.amgr, xbmc.LOGINFO)

        # Otaku
        try:
            if xbmcvfs.exists(var.chk_otaku) and xbmcvfs.exists(var.chkset_otaku):
                addon = xbmcaddon.Addon('plugin.video.otaku')
                if addon.getSetting('simkl.login') != your_token or not addon.getSetting('simkl.login'):
                    addon.setSetting('simkl.login',    your_token)
                    addon.setSetting('simkl.username', your_username)
                    addon.setSetting('simkl.enabled',  'true')
        except:
            xbmc.log('%s: Simkl Otaku sync failed!' % var.amgr, xbmc.LOGINFO)

        # Genocide
        try:
            if xbmcvfs.exists(var.chk_newgenocide) and xbmcvfs.exists(var.chkset_newgenocide):
                addon = xbmcaddon.Addon('plugin.video.genocide')
                if addon.getSetting('simkl.api.key') != your_client or not addon.getSetting('simkl.api.key'):
                    addon.setSetting('simkl.api.key', your_client)
        except:
            xbmc.log('%s: Simkl Genocide sync failed!' % var.amgr, xbmc.LOGINFO)

        # The Archives - its app key is a line in resources/lib/util/dev_api.py
        try:
            if xbmcvfs.exists(var.chk_thearchives) and xbmcvfs.exists(var.chkset_thearchives):
                if linking:
                    simkl_appkey.ensure('plugin.video.thearchives', app_client)
                elif wiping:
                    simkl_appkey.restore('plugin.video.thearchives')
                addon = xbmcaddon.Addon('plugin.video.thearchives')
                if addon.getSetting('simkl.access_token') != your_token or not addon.getSetting('simkl.access_token'):
                    addon.setSetting('simkl.access_token', your_token)
        except:
            xbmc.log('%s: Simkl The Archives sync failed!' % var.amgr, xbmc.LOGINFO)

        # Prism - a 'simkl.client_id' setting wins over its own key. Its own sign-ins carry a
        # refresh token; ours has none, and a leftover one would be renewed under our key and fail.
        # Prism also refuses to use any sign-in unless 'simkl.auth_version' says "v2", and asks the
        # user to sign in again ("Simkl login was updated", seen on the bench 2026-10-06). That flag
        # is all it checks: Simkl answers Prism's own calls with ReAuthorize's sign-in (checked live).
        try:
            if xbmcvfs.exists(var.chk_prism) and xbmcvfs.exists(var.chkset_prism):
                addon = xbmcaddon.Addon('plugin.video.prism')
                if addon.getSetting('simkl.auth') != your_token or not addon.getSetting('simkl.auth'):
                    addon.setSetting('simkl.auth',     your_token)
                    addon.setSetting('simkl.username', your_username)
                if linking or wiping:
                    _write(addon, [('simkl.client_id', app_client), ('simkl.refresh', ''), ('simkl.token_expires', '0'),
                                   ('simkl.auth_version', 'v2' if linking else '')])
        except:
            xbmc.log('%s: Simkl Prism sync failed!' % var.amgr, xbmc.LOGINFO)

        # Red Light - settings.db. Signed in = simkl.user + simkl.token; a key in simkl.client that
        # is not one of its own is used as it is; auth_version 1 = a sign-in with no refresh token.
        try:
            if linking or wiping:
                from reauthorize.modules.db import redlight_db
                redlight_db.push([('simkl.token', your_token),
                                  ('simkl.user', shown_user),
                                  ('simkl.client', app_client),
                                  ('simkl.auth_version', '1'),
                                  ('simkl.refresh', '0'),
                                  ('simkl.expires', '0')])
        except:
            xbmc.log('%s: Simkl Red Light sync failed!' % var.amgr, xbmc.LOGINFO)

        # Gears - settings.db. Signed in = simkl.user; its key is the simkl.client row.
        try:
            if linking or wiping:
                from reauthorize.modules.db import gears_db
                gears_db.push([('simkl.token', your_token),
                               ('simkl.user', shown_user),
                               ('simkl.username', shown_user),
                               ('simkl.client', app_client)])
        except:
            xbmc.log('%s: Simkl Gears sync failed!' % var.amgr, xbmc.LOGINFO)

        # TMDb Movies - 'simkl_client_id' is read before its own key; 'simkl_status' is what it shows.
        try:
            if (linking or wiping) and xbmcvfs.exists(var.chk_tmdbmovies) and xbmcvfs.exists(var.chkset_tmdbmovies):
                addon = xbmcaddon.Addon('plugin.video.tmdbmovies')
                status = ('Connected: %s' % your_username if your_username else 'Connected') if linking else 'Disconnected'
                _write(addon, [('simkl_client_id', app_client),
                               ('simkl_access_token', your_token),
                               ('simkl_username', your_username if linking else ''),
                               ('simkl_status', status)])
        except:
            xbmc.log('%s: Simkl TMDb Movies sync failed!' % var.amgr, xbmc.LOGINFO)

        # The Crew - 'simkl.client_id' is used instead of its own key. Signed in = simkl.token.
        # (Crew tracks with Trakt OR Simkl, the user's choice in Crew: 'tracker.service' is not touched.)
        try:
            if (linking or wiping) and xbmcvfs.exists(var.chk_crew) and xbmcvfs.exists(var.chkset_crew):
                addon = xbmcaddon.Addon('plugin.video.thecrew')
                _write(addon, [('simkl.client_id', app_client),
                               ('simkl.token', your_token),
                               ('simkl.user', shown_user)])
                # 1.4.5 (outside audit C04): Crew refills an EMPTY sign-in setting from its settings copies
                # (settings_repair.py), and its own Simkl sign-out purges them; ours must too, or the old
                # Simkl comes back. A new sign-in is written into the copies as well.
                from reauthorize.modules.sync import crew_trakt
                crew_trakt.patch_copies({'simkl.client_id': app_client, 'simkl.token': your_token,
                                         'simkl.user': shown_user})
        except:
            xbmc.log('%s: Simkl The Crew sync failed!' % var.amgr, xbmc.LOGINFO)

        # Cosmos - built with ReAuthorize in mind: its simkl.py reads 'simkl_access_token' from its
        # settings first ("for ReAuth compatibility", its own comment) and uses 'simkl_client_id' in
        # place of its own key. stored_at blank = "long-lived until Simkl rejects it", so it does not
        # try to renew a sign-in that has no refresh token. simkl_token.json is only its fallback when
        # the setting is blank, which is why a wipe has to remove it.
        try:
            if (linking or wiping) and xbmcvfs.exists(var.chk_cosmos) and xbmcvfs.exists(var.chkset_cosmos):
                addon = xbmcaddon.Addon('plugin.video.cosmos')
                values = [('simkl_client_id', app_client), ('simkl_access_token', your_token),
                          ('simkl_refresh_token', ''), ('simkl_expires_in', ''), ('simkl_stored_at', ''),
                          ('simkl_username', your_username if linking else ''),
                          ('simkl_auth_done', 'true' if linking else 'false')]
                if addon.getSetting('simkl_access_token') != your_token:
                    # another account's cached lists must not be shown for this one (Cosmos does the same on sign-in)
                    values += [('simkl_cache_identity', ''), ('simkl_user_id', '')]
                _write(addon, values)
                if wiping:
                    leftover = xbmcvfs.translatePath('special://profile/addon_data/plugin.video.cosmos/simkl_token.json')
                    if xbmcvfs.exists(leftover):
                        xbmcvfs.delete(leftover)
        except:
            xbmc.log('%s: Simkl Cosmos sync failed!' % var.amgr, xbmc.LOGINFO)

        # Vidcore - Cosmos' Simkl code with its app key as a line in resources/lib/simkl.py (above)
        try:
            if (linking or wiping) and xbmcvfs.exists(var.addons + VIDCORE + '/') and \
                    xbmcvfs.exists(var.addon_data + VIDCORE + '/settings.xml'):
                if linking:
                    simkl_appkey.ensure(VIDCORE, app_client)
                else:
                    simkl_appkey.restore(VIDCORE)
                addon = xbmcaddon.Addon(VIDCORE)
                _write(addon, _vidcore_values(addon, your_token if linking else '', your_username, linking))
                if wiping:
                    leftover = xbmcvfs.translatePath('special://profile/addon_data/%s/simkl_token.json' % VIDCORE)
                    if xbmcvfs.exists(leftover):
                        xbmcvfs.delete(leftover)
        except:
            xbmc.log('%s: Simkl Vidcore sync failed!' % var.amgr, xbmc.LOGINFO)

        # GratisRed - its app key is a line in resources/lib/modules/simkl.py (a user's report, 2026-10-05)
        try:
            if (linking or wiping) and xbmcvfs.exists(var.chk_gratisred) and xbmcvfs.exists(var.chkset_gratisred):
                if linking:
                    simkl_appkey.ensure('plugin.video.gratisred', app_client)
                else:
                    simkl_appkey.restore('plugin.video.gratisred')
                _write(xbmcaddon.Addon('plugin.video.gratisred'), _gratisred_values(your_token, shown_user, linking))
        except:
            xbmc.log('%s: Simkl GratisRed sync failed!' % var.amgr, xbmc.LOGINFO)

        # Simkl scrobbler (script.simkl) - its app key is a line in resources/lib/api_simkl.py
        try:
            if (linking or wiping) and xbmcvfs.exists(var.chk_simkl):
                if linking:
                    simkl_appkey.ensure('script.simkl', app_client)
                else:
                    simkl_appkey.restore('script.simkl')
                addon = xbmcaddon.Addon('script.simkl')
                _link_scrobbler(addon, your_token if linking else '', shown_user if linking else '')
        except:
            xbmc.log('%s: Simkl scrobbler sync failed!' % var.amgr, xbmc.LOGINFO)

        # TMDb Helper 6.21's Simkl add-on - its app key is a line in keys.py, its sign-in one JSON setting (above)
        try:
            if (linking or wiping) and xbmcvfs.exists(var.addons + TMDBH_SIMKL + '/'):
                if linking:
                    simkl_appkey.ensure(TMDBH_SIMKL, app_client)
                else:
                    simkl_appkey.restore(TMDBH_SIMKL)
                _write(xbmcaddon.Addon(TMDBH_SIMKL), [('authorization', _tmdbh_value(your_token if linking else '', app_client))])
        except:
            xbmc.log('%s: Simkl TMDb Helper sync failed!' % var.amgr, xbmc.LOGINFO)
