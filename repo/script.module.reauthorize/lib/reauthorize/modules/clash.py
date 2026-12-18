# -*- coding: utf-8 -*-
"""
    ReAuthorize - another sign-in manager on the same box (1.5.3)

    Diggz Account Manager (script.module.authorizediggz) is built from ReAuthorize 1.4.5 and sends sign-ins to the
    same add-ons under its own name, store and device ids. With both switched on, each overwrites what the other
    sent. Nothing here touches the other add-on or recommends either one: the user is told once and chooses.
    Shown like the leak message (owner.leak_notice): its own thread, after the start-up rush, again after Back
    until OK is pressed. When the clash ends the record is cleared, so it is shown again if it ever comes back.
"""

import threading

import xbmc

from reauthorize.modules import own_settings, owner

LOG_TAG = '[ReAuthorize Clash]'
SEEN = 'clash.seen'

OTHERS = (
    ('script.module.authorizediggz', 'Diggz Account Manager'),
)

_popup = None


def present():
    """The other sign-in managers installed and switched on, as (id, name)."""
    found = []
    for addon_id, name in OTHERS:
        try:
            if xbmc.getCondVisibility('System.AddonIsEnabled(%s)' % addon_id):
                found.append((addon_id, name))
        except Exception:
            pass
    return found


def text(names):
    return ('Two sign-in managers are installed[CR][CR]'
            'ReAuthorize and %s both send sign-ins to your add-ons and will overwrite each other. '
            'Keep one, and disable the other in Add-ons > My add-ons.' % ' and '.join(names))


def check():
    """Start the notice when a clash is new. Returns True when it was started."""
    global _popup
    found = present()
    ids = ','.join(sorted(addon_id for addon_id, _ in found))
    own = own_settings.addon()
    if not ids:
        if own.getSetting(SEEN):
            own.setSetting(SEEN, '')
        return False
    if own.getSetting(SEEN) == ids or (_popup is not None and _popup.is_alive()):
        return False
    xbmc.log('%s also installed and switched on: %s' % (LOG_TAG, ids), xbmc.LOGINFO)
    message = text([name for _, name in found])

    def show():
        import xbmcgui
        monitor = xbmc.Monitor()
        if not owner._wait_until_settled(monitor):
            return
        while True:
            try:
                if xbmcgui.Dialog().ok('ReAuthorize', message):
                    own_settings.addon().setSetting(SEEN, ids)
                    return
            except Exception as e:
                xbmc.log('%s message failed: %s' % (LOG_TAG, e), xbmc.LOGWARNING)
                return
            if monitor.waitForAbort(1):
                return

    _popup = threading.Thread(target=show, name='ReAuthorizeClashNotice')
    _popup.daemon = True
    _popup.start()
    return True
