# -*- coding: utf-8 -*-
"""
    ReAuthorize - WeTrakr sign-in to the add-ons (1.4.7)

    ReAuthorize is the only one that renews (auth/wetrakr.py says why), so an add-on gets the ACCESS
    token only. Read on the bench, 2026-10-30:

    Red Light 2.9.5    settings.db: wetrakr.token + wetrakr.user = signed in, wetrakr.refresh,
                       wetrakr.expires ('0' = no renewal by the clock). With refresh '0' it never renews,
                       and a refused call is logged and clears nothing. Its calls send its own sealed app
                       key with our token; WeTrakr accepting that has to be seen on a real box.
                       Lists work once signed in; scrobbling only while WeTrakr is its Watched Status
                       Provider (watched_indicators 5), which stays the user's choice. A sign-out puts
                       that back to Red Light, as Red Light's own Revoke does.

    GratisRed 2.1.8    (1.5.2) settings: wetrakr.token + wetrakr.user = signed in, wetrakr.refresh,
                       wetrakr.expires. With both of those blank it never renews by the clock. A refused
                       call (401/403) with no refresh token sets a home-window mark, shows its own alert
                       and stops calling WeTrakr until Kodi restarts; it clears no setting. So a new token
                       from here takes that mark away. Its own app key is a constant in its code. Older
                       GratisReds have no wetrakr.py and are skipped. Watched Indicators (4 = WeTrakr)
                       stay the user's choice; a sign-out puts them back, as its own Revoke does.

    An add-on holding a refresh token signed in for itself: renewals and a sign-out leave it alone,
    the sign-in button and "Sync Add-ons" replace it, a wipe clears it. The Archives and the scrobbler
    use another kind of token and are not fed.
"""

import os
import sqlite3

import xbmc
import xbmcaddon
import xbmcgui
import xbmcvfs

from reauthorize.modules import control
from reauthorize.modules.control import accountmgr
from reauthorize.modules.db import redlight_db
from reauthorize.modules.sync.punchplay_sync import _redlight_rows

LOG_TAG = '[ReAuthorize WeTrakr]'
REDLIGHT = 'plugin.video.redlight'
GRATISRED = 'plugin.video.gratisred'
_PROVIDER_WETRAKR = '5'
_GRATIS_INDICATORS = '4'
_GRATIS_DEAD = 'gratisred.wetrakr_dead_grant'


def _log(message):
    xbmc.log('%s %s' % (LOG_TAG, message), xbmc.LOGINFO)


def _held():
    """(access token, refresh token) Red Light holds now; '' for none."""
    rows = _redlight_rows('wetrakr.token', 'wetrakr.refresh')
    return rows.get('wetrakr.token', ''), rows.get('wetrakr.refresh', '')


def _gratis_ready():
    return (os.path.isfile(xbmcvfs.translatePath('special://home/addons/%s/resources/lib/modules/wetrakr.py' % GRATISRED)) and
            xbmcvfs.exists('special://profile/addon_data/%s/settings.xml' % GRATISRED))


def _gratis_held():
    addon = xbmcaddon.Addon(GRATISRED)
    return addon.getSetting('wetrakr.token'), addon.getSetting('wetrakr.refresh')


def _gratis_write(token, user):
    addon = xbmcaddon.Addon(GRATISRED)
    for sid, value in (('wetrakr.refresh', ''), ('wetrakr.expires', ''), ('wetrakr.user', user), ('wetrakr.token', token)):
        addon.setSetting(sid, value)
    xbmcgui.Window(10000).clearProperty(_GRATIS_DEAD)


def _push_gratis(token, user, force):
    try:
        if not _gratis_ready():
            return 0
        held, own_refresh = _gratis_held()
        if held == token or (own_refresh and not force):
            return 0
        _gratis_write(token, user)
        _log('sign-in sent to %s' % GRATISRED)
        return 1
    except Exception as e:
        _log('could not send the sign-in to %s: %s' % (GRATISRED, e))
        return 0


def _push_redlight(token, user, force):
    if not redlight_db.available():
        return 0
    try:
        held, own_refresh = _held()
        if held == token or (own_refresh and not force):
            return 0
        if not redlight_db.push([('wetrakr.token', token), ('wetrakr.refresh', '0'), ('wetrakr.expires', '0'),
                                 ('wetrakr.user', user)]):
            return 0                # a Red Light too old to have these rows
        _log('sign-in sent to %s' % REDLIGHT)
        return 1
    except Exception as e:
        _log('could not send the sign-in to %s: %s' % (REDLIGHT, e))
        return 0


def push(force=False):
    """Give the add-ons ReAuthorize's access token; their own sign-in is replaced only with force. How many written."""
    from reauthorize.modules import pause
    token = accountmgr.getSetting('wetrakr.token')
    if not token or pause.paused('wetrakr'):
        return 0
    user = accountmgr.getSetting('wetrakr.username') or 'WeTrakr User'
    return _push_redlight(token, user, force) + _push_gratis(token, user, force)


def ensure():
    """Between renewals: put the sign-in back where an update, a build or the add-on itself removed it."""
    return push()


def holding():
    """The add-ons that hold ReAuthorize's current token (for the Sync button and the tests)."""
    token = accountmgr.getSetting('wetrakr.token')
    found = []
    try:
        if token and redlight_db.available() and _held()[0] == token:
            found.append(REDLIGHT)
    except Exception:
        pass
    try:
        if token and _gratis_ready() and _gratis_held()[0] == token:
            found.append(GRATISRED)
    except Exception:
        pass
    return found


def _provider_back():
    # What Red Light's own Revoke does when WeTrakr was its watched-status provider.
    from libs.common import var
    if _redlight_rows('watched_indicators').get('watched_indicators') != _PROVIDER_WETRAKR:
        return
    conn = sqlite3.connect(var.redlight_settings_db, timeout=10)
    try:
        with conn:
            conn.execute("UPDATE settings SET setting_value = '0' WHERE setting_id = 'watched_indicators'")
            conn.execute("UPDATE settings SET setting_value = 'Red Light' WHERE setting_id = 'watched_indicators_name'")
    finally:
        conn.close()


def _wipe_redlight(token):
    if not redlight_db.available():
        return 0
    try:
        held, own_refresh = _held()
        if (not held and not own_refresh) or (token is not None and held != token and own_refresh):
            return 0
        _provider_back()
        before = control.wiping()
        control.set_wiping(True)                  # redlight_db puts rows back to Red Light's defaults
        try:
            redlight_db.push([('wetrakr.token', ''), ('wetrakr.refresh', ''), ('wetrakr.expires', ''), ('wetrakr.user', '')])
        finally:
            control.set_wiping(before)
        _log('sign-in removed from %s' % REDLIGHT)
        return 1
    except Exception as e:
        _log('could not clear %s: %s' % (REDLIGHT, e))
        return 0


def _wipe_gratis(token):
    try:
        if not _gratis_ready():
            return 0
        held, own_refresh = _gratis_held()
        if (not held and not own_refresh) or (token is not None and held != token and own_refresh):
            return 0
        _gratis_write('', '')
        addon = xbmcaddon.Addon(GRATISRED)
        if addon.getSetting('indicators.alt') == _GRATIS_INDICATORS:
            for sid, value in (('indicators.alt', '0'), ('bookmarks.source', '0'), ('indicators.alt.name', 'Gratis Red')):
                addon.setSetting(sid, value)
        _log('sign-in removed from %s' % GRATISRED)
        return 1
    except Exception as e:
        _log('could not clear %s: %s' % (GRATISRED, e))
        return 0


def wipe(token=None):
    """
    No token (a wipe): clear the add-ons' WeTrakr sign-in. A token (a sign-out): only where that token is
    held, or a token with no refresh token (one ReAuthorize sent earlier). How many add-ons were cleared.
    """
    return _wipe_redlight(token) + _wipe_gratis(token)
