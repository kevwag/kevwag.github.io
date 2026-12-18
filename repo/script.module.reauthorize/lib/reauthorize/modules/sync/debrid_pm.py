import xbmc, xbmcaddon
import xbmcvfs
import os

from libs.common import var

char_remov = ["'", ",", ")","("]

#Account Manager Premiumize
# Shared accessor: a cached Addon handle can revert settings written
# through another instance. See control._Settings.
from reauthorize.modules.control import accountmgr
from reauthorize.modules import control
your_pm_username = accountmgr.getSetting("premiumize.username")
your_pm_token = accountmgr.getSetting("premiumize.token")

class Auth:
    def premiumize_auth(self):
    #Seren PM
        try:
            if xbmcvfs.exists(var.chk_seren) and xbmcvfs.exists(var.chkset_seren): #Check that the addon is installed and settings.xml exists

                #Get add-on setting to compare
                chk_auth_seren = xbmcaddon.Addon('plugin.video.seren').getSetting("premiumize.token")
                chk_auth_seren_rd = xbmcaddon.Addon('plugin.video.seren').getSetting("rd.auth")
                chk_auth_seren_ad = xbmcaddon.Addon('plugin.video.seren').getSetting("alldebrid.apikey")
                if not str(your_pm_token) == str(chk_auth_seren) or str(chk_auth_seren) == '': #Compare Account Mananger token to Add-on token. If they match authorization is skipped

                    #Write data to settings.xml
                    addon = xbmcaddon.Addon("plugin.video.seren")
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.token", your_pm_token)

                    premium_stat = ("Premium")
                    addon.setSetting("premiumize.premiumstatus", premium_stat)

                    #Enable authorized debrid services
                    enabled_pm = ("true")
                    addon.setSetting("premiumize.enabled", enabled_pm)

                    if str(chk_auth_seren_rd) != '': #Check if Real-Debrid is authorized
                        enabled_rd = ("true")
                        addon.setSetting("realdebrid.enabled", enabled_rd)
                    else:
                        enabled_rd = ("false")
                        addon.setSetting("realdebrid.enabled", enabled_rd)

                    if str(chk_auth_seren_ad) != '': #Check if Premiumize is authorized
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enabled", enabled_ad)
        except:
            xbmc.log('%s: Seren Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Coalition PM
        try:
            if xbmcvfs.exists(var.chk_coal) and xbmcvfs.exists(var.chkset_coal):
                chk_auth_coal = xbmcaddon.Addon('plugin.video.coalition').getSetting("pm.token")
                chk_auth_coal_rd = xbmcaddon.Addon('plugin.video.coalition').getSetting("rd.token")
                chk_auth_coal_ad = xbmcaddon.Addon('plugin.video.coalition').getSetting("ad.token")
                if not str(your_pm_token) == str(chk_auth_coal) or str(chk_auth_coal) == '':

                    addon = xbmcaddon.Addon("plugin.video.coalition")
                    addon.setSetting("pm.account_id", your_pm_username)
                    addon.setSetting("pm.token", your_pm_token)

                    enabled_pm = ("true")
                    addon.setSetting("pm.enabled", enabled_pm)

                    if str(chk_auth_coal_rd) != '':
                        enabled_rd = ("true")
                        addon.setSetting("rd.enabled", enabled_rd)
                    else:
                        enabled_rd = ("false")
                        addon.setSetting("rd.enabled", enabled_rd)

                    if str(chk_auth_coal_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("ad.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("ad.enabled", enabled_ad)
        except:
            xbmc.log('%s: Coalition Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #POV PM
        try:
            if xbmcvfs.exists(var.chk_pov) and xbmcvfs.exists(var.chkset_pov):
                chk_auth_pov = xbmcaddon.Addon('plugin.video.pov').getSetting("pm.token")
                chk_auth_pov_rd = xbmcaddon.Addon('plugin.video.pov').getSetting("rd.token")
                chk_auth_pov_ad = xbmcaddon.Addon('plugin.video.pov').getSetting("ad.token")
                if not str(your_pm_token) == str(chk_auth_pov) or str(chk_auth_pov) == '':

                    addon = xbmcaddon.Addon("plugin.video.pov")
                    addon.setSetting("pm.account_id", your_pm_username)
                    addon.setSetting("pm.token", your_pm_token)

                    enabled_pm = ("true")
                    addon.setSetting("pm.enabled", enabled_pm)

                    if str(chk_auth_pov_rd) != '':
                        enabled_rd = ("true")
                        addon.setSetting("rd.enabled", enabled_rd)
                    else:
                        enabled_rd = ("false")
                        addon.setSetting("rd.enabled", enabled_rd)

                    if str(chk_auth_pov_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("ad.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("ad.enabled", enabled_ad)
        except:
            xbmc.log('%s: POV Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Umbrella PM
        try:
            if xbmcvfs.exists(var.chk_umb) and xbmcvfs.exists(var.chkset_umb):
                chk_auth_umb = xbmcaddon.Addon('plugin.video.umbrella').getSetting("premiumizetoken")
                chk_auth_umb_rd = xbmcaddon.Addon('plugin.video.umbrella').getSetting("realdebridtoken")
                chk_auth_umb_ad = xbmcaddon.Addon('plugin.video.umbrella').getSetting("alldebridtoken")
                if not str(your_pm_token) == str(chk_auth_umb) or str(chk_auth_umb) == '':

                    addon = xbmcaddon.Addon("plugin.video.umbrella")
                    addon.setSetting("premiumizeusername", your_pm_username)
                    addon.setSetting("premiumizetoken", your_pm_token)

                    enabled_pm = ("true")
                    addon.setSetting("premiumize.enable", enabled_pm)

                    if str(chk_auth_umb_rd) != '':
                        enabled_rd = ("true")
                        addon.setSetting("alldebrid.enable", enabled_rd)
                    else:
                        enabled_rd = ("false")
                        addon.setSetting("realdebrid.enable", enabled_rd)

                    if str(chk_auth_umb_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enable", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enable", enabled_ad)
        except:
            xbmc.log('%s: Umbrella Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Infinity PM
        try:
            if xbmcvfs.exists(var.chk_infinity) and xbmcvfs.exists(var.chkset_infinity):
                chk_auth_infinity = xbmcaddon.Addon('plugin.video.infinity').getSetting("premiumizetoken")
                chk_auth_infinity_rd = xbmcaddon.Addon('plugin.video.infinity').getSetting("realdebridtoken")
                chk_auth_infinity_ad = xbmcaddon.Addon('plugin.video.infinity').getSetting("alldebridtoken")
                if not str(your_pm_token) == str(chk_auth_infinity) or str(chk_auth_infinity) == '':

                    addon = xbmcaddon.Addon("plugin.video.infinity")
                    addon.setSetting("premiumizeusername", your_pm_username)
                    addon.setSetting("premiumizetoken", your_pm_token)

                    enabled_pm = ("true")
                    addon.setSetting("premiumize.enable", enabled_pm)

                    if str(chk_auth_infinity_rd) != '':
                        enabled_rd = ("true")
                        addon.setSetting("alldebrid.enable", enabled_rd)
                    else:
                        enabled_rd = ("false")
                        addon.setSetting("realdebrid.enable", enabled_rd)

                    if str(chk_auth_infinity_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enable", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enable", enabled_ad)
        except:
            xbmc.log('%s: Infinity Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Shadow PM
        try:
            if xbmcvfs.exists(var.chk_shadow) and not xbmcvfs.exists(var.shadow_ud):
                os.mkdir(var.shadow_ud)
                xbmcvfs.copy(os.path.join(var.shadow), os.path.join(var.chkset_shadow))

            if xbmcvfs.exists(var.chk_shadow) and not xbmcvfs.exists(var.chkset_shadow):
                xbmcvfs.copy(os.path.join(var.shadow), os.path.join(var.chkset_shadow))

            if xbmcvfs.exists(var.chk_shadow) and xbmcvfs.exists(var.chkset_shadow):
                chk_auth_shadow = xbmcaddon.Addon('plugin.video.shadow').getSetting("premiumize.token")
                chk_auth_shadow_rd = xbmcaddon.Addon('plugin.video.shadow').getSetting("rd.auth")
                chk_auth_shadow_ad = xbmcaddon.Addon('plugin.video.shadow').getSetting("alldebrid.token")
                if not str(your_pm_token) == str(chk_auth_shadow) or str(chk_auth_shadow) == '':

                    addon = xbmcaddon.Addon("plugin.video.shadow")
                    addon.setSetting("premiumize.token", your_pm_token)

                    pm_use = ("true")
                    addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_shadow_rd) != '':
                        rd_use = ("true")
                        addon.setSetting("debrid_use_rd", rd_use)
                    else:
                        rd_use = ("false")
                        addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_shadow_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Shadow Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Blue Balls PM
        try:
            if xbmcvfs.exists(var.chk_blueballs) and not xbmcvfs.exists(var.blueballs_ud):
                os.mkdir(var.blueballs_ud)
                xbmcvfs.copy(os.path.join(var.blueballs), os.path.join(var.chkset_blueballs))

            if xbmcvfs.exists(var.chk_blueballs) and not xbmcvfs.exists(var.chkset_blueballs):
                xbmcvfs.copy(os.path.join(var.blueballs), os.path.join(var.chkset_blueballs))

            if xbmcvfs.exists(var.chk_blueballs) and xbmcvfs.exists(var.chkset_blueballs):
                chk_auth_blueballs = xbmcaddon.Addon('plugin.video.blueballs').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_blueballs) or str(chk_auth_blueballs) == '':

                    addon = xbmcaddon.Addon("plugin.video.blueballs")
                    addon.setSetting("premiumize.token", your_pm_token)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("1")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Blue Balls Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Twisted PM
        try:
            if xbmcvfs.exists(var.chk_twisted) and not xbmcvfs.exists(var.twisted_ud):
                os.mkdir(var.twisted_ud)
                xbmcvfs.copy(os.path.join(var.twisted), os.path.join(var.chkset_twisted))

            if xbmcvfs.exists(var.chk_twisted) and not xbmcvfs.exists(var.chkset_twisted):
                xbmcvfs.copy(os.path.join(var.twisted), os.path.join(var.chkset_twisted))

            if xbmcvfs.exists(var.chk_twisted) and xbmcvfs.exists(var.chkset_twisted):
                chk_auth_twisted = xbmcaddon.Addon('plugin.video.twisted').getSetting("premiumize.token")
                chk_auth_twisted_rd = xbmcaddon.Addon('plugin.video.twisted').getSetting("rd.auth")
                chk_auth_twisted_ad = xbmcaddon.Addon('plugin.video.twisted').getSetting("alldebrid.token")
                if not str(your_pm_token) == str(chk_auth_twisted) or str(chk_auth_twisted) == '':

                    addon = xbmcaddon.Addon("plugin.video.twisted")
                    addon.setSetting("premiumize.token", your_pm_token)

                    pm_use = ("true")
                    addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_twisted_rd) != '':
                        rd_use = ("true")
                        addon.setSetting("debrid_use_rd", rd_use)
                    else:
                        rd_use = ("false")
                        addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_twisted_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Twisted Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Aliunde K19 PM
        try:
            if xbmcvfs.exists(var.chk_aliunde) and xbmcvfs.exists(var.chkset_aliunde):
                chk_auth_aliunde = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("premiumize.token")
                chk_auth_aliunde_rd = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("rd.auth")
                chk_auth_aliunde_ad = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("alldebrid.token")
                if not str(your_pm_token) == str(chk_auth_aliunde) or str(chk_auth_aliunde) == '':

                    addon = xbmcaddon.Addon("plugin.video.aliundek19")
                    addon.setSetting("premiumize.token", your_pm_token)

                    pm_use = ("true")
                    addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_aliunde_rd) != '':
                        rd_use = ("true")
                        addon.setSetting("debrid_use_rd", rd_use)
                    else:
                        rd_use = ("false")
                        addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_aliunde_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Aliunde K19 Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Ghost PM
        try:
            if xbmcvfs.exists(var.chk_ghost) and not xbmcvfs.exists(var.ghost_ud):
                os.mkdir(var.ghost_ud)
                xbmcvfs.copy(os.path.join(var.ghost), os.path.join(var.chkset_ghost))

            if xbmcvfs.exists(var.chk_ghost) and not xbmcvfs.exists(var.chkset_ghost):
                xbmcvfs.copy(os.path.join(var.ghost), os.path.join(var.chkset_ghost))

            if xbmcvfs.exists(var.chk_ghost) and xbmcvfs.exists(var.chkset_ghost):
                chk_auth_ghost = xbmcaddon.Addon('plugin.video.ghost').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_ghost) or str(chk_auth_ghost) == '':

                    addon = xbmcaddon.Addon("plugin.video.ghost")
                    addon.setSetting("premiumize.token", your_pm_token)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("1")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Ghost Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Base PM
        try:
            if xbmcvfs.exists(var.chk_base) and not xbmcvfs.exists(var.base_ud):
                os.mkdir(var.base_ud)
                xbmcvfs.copy(os.path.join(var.base), os.path.join(var.chkset_base))

            if xbmcvfs.exists(var.chk_base) and not xbmcvfs.exists(var.chkset_base):
                xbmcvfs.copy(os.path.join(var.base), os.path.join(var.chkset_base))

            if xbmcvfs.exists(var.chk_base) and xbmcvfs.exists(var.chkset_base):
                chk_auth_base = xbmcaddon.Addon('plugin.video.base').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_base) or str(chk_auth_base) == '':

                    addon = xbmcaddon.Addon("plugin.video.base")
                    addon.setSetting("premiumize.token", your_pm_token)

                    d_select = ("1")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Base Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Chains PM
        try:
            if xbmcvfs.exists(var.chk_chains) and not xbmcvfs.exists(var.chains_ud):
                os.mkdir(var.chains_ud)
                xbmcvfs.copy(os.path.join(var.chains), os.path.join(var.chkset_chains))

            if xbmcvfs.exists(var.chk_chains) and not xbmcvfs.exists(var.chkset_chains):
                xbmcvfs.copy(os.path.join(var.chains), os.path.join(var.chkset_chains))

            if xbmcvfs.exists(var.chk_chains) and xbmcvfs.exists(var.chkset_chains):
                chk_auth_chains = xbmcaddon.Addon('plugin.video.thechains').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_chains) or str(chk_auth_chains) == '':

                    addon = xbmcaddon.Addon("plugin.video.thechains")
                    addon.setSetting("premiumize.token", your_pm_token)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("1")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Chains Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Patriot PM
        try:
            if xbmcvfs.exists(var.chk_patriot) and not xbmcvfs.exists(var.patriot_ud):
                os.mkdir(var.patriot_ud)
                xbmcvfs.copy(os.path.join(var.patriot), os.path.join(var.chkset_patriot))

            if xbmcvfs.exists(var.chk_patriot) and not xbmcvfs.exists(var.chkset_patriot):
                xbmcvfs.copy(os.path.join(var.patriot), os.path.join(var.chkset_patriot))

            if xbmcvfs.exists(var.chk_patriot) and xbmcvfs.exists(var.chkset_patriot):
                chk_auth_patriot = xbmcaddon.Addon('plugin.video.patriot').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_patriot) or str(chk_auth_patriot) == '':

                    addon = xbmcaddon.Addon("plugin.video.patriot")
                    addon.setSetting("premiumize.token", your_pm_token)

                    rd_use = ("false")
                    addon.setSetting("debrid_use_rd", rd_use)

                    pm_use = ("true")
                    addon.setSetting("debrid_use_pm", pm_use)

                    ad_use = ("false")
                    addon.setSetting("debrid_use_ad", ad_use)

                    d_select = ("1")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Patriot Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Black Lightning PM: retired 1.5.1 (kept in memory of its developer, not to be used). Sends nothing;
    # a wipe still blanks what earlier versions sent.
        try:
            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and not xbmcvfs.exists(var.blackl_ud):
                os.mkdir(var.blackl_ud)
                xbmcvfs.copy(os.path.join(var.blackl), os.path.join(var.chkset_blackl))

            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and not xbmcvfs.exists(var.chkset_blackl):
                xbmcvfs.copy(os.path.join(var.blackl), os.path.join(var.chkset_blackl))

            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and xbmcvfs.exists(var.chkset_blackl):
                chk_auth_blackl = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("premiumize.token")
                chk_auth_blackl_rd = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("rd.auth")
                chk_auth_blackl_ad = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("alldebrid.token")
                if not str(your_pm_token) == str(chk_auth_blackl) or str(chk_auth_blackl) == '':

                    addon = xbmcaddon.Addon("plugin.video.blacklightning")
                    addon.setSetting("premiumize.token", your_pm_token)

                    pm_use = ("true")
                    addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_blackl_rd) != '':
                        rd_use = ("true")
                        addon.setSetting("debrid_use_rd", rd_use)
                    else:
                        rd_use = ("false")
                        addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_blackl_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Black Lightning Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

 #Chains Genocide PM
        try:
            if xbmcvfs.exists(var.chk_genocide) and not xbmcvfs.exists(var.genocide_ud):
                os.mkdir(var.genocide_ud)
                xbmcvfs.copy(os.path.join(var.genocide), os.path.join(var.chkset_genocide))

            if xbmcvfs.exists(var.chk_genocide) and not xbmcvfs.exists(var.chkset_genocide):
                xbmcvfs.copy(os.path.join(var.genocide), os.path.join(var.chkset_genocide))

            if xbmcvfs.exists(var.chk_genocide) and xbmcvfs.exists(var.chkset_genocide):
                chk_auth_genocide = xbmcaddon.Addon('plugin.video.chainsgenocide').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_genocide) or str(chk_auth_genocide) == '':

                    addon = xbmcaddon.Addon("plugin.video.chainsgenocide")
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.token", your_pm_token)
        except:
            xbmc.log('%s: Chains Genocide Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

 #Otaku PM
        try:
            if xbmcvfs.exists(var.chk_otaku) and not xbmcvfs.exists(var.otaku_ud):
                os.mkdir(var.otaku_ud)
                xbmcvfs.copy(os.path.join(var.otaku), os.path.join(var.chkset_otaku))

            if xbmcvfs.exists(var.chk_otaku) and not xbmcvfs.exists(var.chkset_otaku):
                xbmcvfs.copy(os.path.join(var.otaku), os.path.join(var.chkset_otaku))

            if xbmcvfs.exists(var.chk_otaku) and xbmcvfs.exists(var.chkset_otaku):
                chk_auth_otaku = xbmcaddon.Addon('plugin.video.otaku').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_otaku) or str(chk_auth_otaku) == '':

                    addon = xbmcaddon.Addon("plugin.video.otaku")
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.token", your_pm_token)

                    enabled_pm = ("true")
                    addon.setSetting("premiumize.enabled", enabled_pm)
        except:
            xbmc.log('%s: Otaku Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

 #Premiumizer PM
        try:
            if xbmcvfs.exists(var.chk_premx) and not xbmcvfs.exists(var.premx_ud):
                os.mkdir(var.premx_ud)
                xbmcvfs.copy(os.path.join(var.premx), os.path.join(var.chkset_premx))

            if xbmcvfs.exists(var.chk_premx) and not xbmcvfs.exists(var.chkset_premx):
                xbmcvfs.copy(os.path.join(var.premx), os.path.join(var.chkset_premx))

            if xbmcvfs.exists(var.chk_premx) and xbmcvfs.exists(var.chkset_premx):
                chk_auth_premx = xbmcaddon.Addon('plugin.video.premiumizerx').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_premx) or str(chk_auth_premx) == '':

                    addon = xbmcaddon.Addon("plugin.video.premiumizerx")
                    addon.setSetting("premiumize.status", 'Authorized')
                    addon.setSetting("premiumize.token", your_pm_token)
                    addon.setSetting("premiumize.refresh", '315360000')
        except:
            xbmc.log('%s: Premiumizer Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #All Accounts PM
        try:
            if xbmcvfs.exists(var.chk_allaccounts) and not xbmcvfs.exists(var.allaccounts_ud):
                os.mkdir(var.allaccounts_ud)
                xbmcvfs.copy(os.path.join(var.allaccounts), os.path.join(var.chkset_allaccounts))

            if xbmcvfs.exists(var.chk_allaccounts) and not xbmcvfs.exists(var.chkset_allaccounts):
                xbmcvfs.copy(os.path.join(var.allaccounts), os.path.join(var.chkset_allaccounts))

            if xbmcvfs.exists(var.chk_allaccounts) and xbmcvfs.exists(var.chkset_allaccounts):
                chk_auth_allaccounts = xbmcaddon.Addon('script.module.allaccounts').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_allaccounts) or str(chk_auth_allaccounts) == '':

                    addon = xbmcaddon.Addon("script.module.allaccounts")
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.token", your_pm_token)
        except:
            xbmc.log('%s: All Accounts Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #My Accounts PM
        try:
            if xbmcvfs.exists(var.chk_myaccounts) and not xbmcvfs.exists(var.myaccounts_ud):
                os.mkdir(var.myaccounts_ud)
                xbmcvfs.copy(os.path.join(var.myaccounts), os.path.join(var.chkset_myaccounts))

            if xbmcvfs.exists(var.chk_myaccounts) and not xbmcvfs.exists(var.chkset_myaccounts):
                xbmcvfs.copy(os.path.join(var.myaccounts), os.path.join(var.chkset_myaccounts))

            if xbmcvfs.exists(var.chk_myaccounts) and xbmcvfs.exists(var.chkset_myaccounts):
                chk_auth_myaccounts = xbmcaddon.Addon('script.module.myaccounts').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_myaccounts) or str(chk_auth_myaccounts) == '':

                    addon = xbmcaddon.Addon("script.module.myaccounts")
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.token", your_pm_token)
        except:
            xbmc.log('%s: My Accounts Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #ResolveURL PM
        try:
            if xbmcvfs.exists(var.chk_rurl) and not xbmcvfs.exists(var.rurl_ud):
                os.mkdir(var.rurl_ud)
                xbmcvfs.copy(os.path.join(var.rurl), os.path.join(var.chkset_rurl))

            if xbmcvfs.exists(var.chk_rurl) and not xbmcvfs.exists(var.chkset_rurl):
                xbmcvfs.copy(os.path.join(var.rurl), os.path.join(var.chkset_rurl))

            if xbmcvfs.exists(var.chk_rurl) and xbmcvfs.exists(var.chkset_rurl):
                chk_auth_rurl = xbmcaddon.Addon('script.module.resolveurl').getSetting("PremiumizeMeResolver_token")
                if not str(your_pm_token) == str(chk_auth_rurl) or str(chk_auth_rurl) == '':

                    addon = xbmcaddon.Addon("script.module.resolveurl")
                    if your_pm_token:       # 1.4.5: used only when enabled AND signed in
                        addon.setSetting("PremiumizeMeResolver_enabled", "true")
                    addon.setSetting("PremiumizeMeResolver_token", your_pm_token)

                    cache_only = ("true")
                    addon.setSetting("PremiumizeMeResolver_cached_only", cache_only)
        except:
            xbmc.log('%s: ResolveURL Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Gears PM
        try:
            if xbmcvfs.exists(var.chk_gears_video) and xbmcvfs.exists(var.chkset_gears):

                from reauthorize.modules.db import debrid_db
                conn = debrid_db.create_conn(var.gears_settings_db)

                with conn:
                    cursor = conn.cursor()
                    cursor.execute('''SELECT setting_value FROM settings WHERE setting_id = ?''', ('pm.token',))
                    auth_pm = cursor.fetchone()
                    chk_auth_gears = str(auth_pm)
                    cursor.close()

                    for char in char_remov:
                        chk_auth_gears = chk_auth_gears.replace(char, "")

                    if not str(your_pm_token) == chk_auth_gears:
                        from reauthorize.modules.db import debrid_db
                        debrid_db.auth_gears_pm()
                        var.remake_settings()
        except:
            xbmc.log('%s: Gears Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Genocide (plugin.video.genocide) PM
        try:
            if xbmcvfs.exists(var.chk_newgenocide) and xbmcvfs.exists(var.chkset_newgenocide):
                chk_auth_newgenocide = xbmcaddon.Addon('plugin.video.genocide').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_newgenocide) or str(chk_auth_newgenocide) == '':
                    addon = xbmcaddon.Addon("plugin.video.genocide")
                    addon.setSetting("premiumize.token", your_pm_token)
                    addon.setSetting("premiumize.username", your_pm_username)
        except:
            xbmc.log('%s: Genocide Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Orion PM
        try:
            if xbmcvfs.exists(var.chk_orion) and xbmcvfs.exists(var.chkset_orion):
                chk_auth_orion = xbmcaddon.Addon('plugin.video.orion').getSetting("pm_token")
                if not str(your_pm_token) == str(chk_auth_orion) or str(chk_auth_orion) == '':
                    addon = xbmcaddon.Addon("plugin.video.orion")
                    addon.setSetting("pm_token", your_pm_token)
                    addon.setSetting("pm_enabled", 'true')
        except:
            xbmc.log('%s: Orion Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Red Light PM
        try:
            from reauthorize.modules.db import redlight_db
            redlight_db.push([('pm.token', your_pm_token),
                              ('pm.account_id', your_pm_username),
                              ('pm.enabled', 'true')])
        except:
            xbmc.log('%s: Red Light Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Cosmos PM
        try:
            if xbmcvfs.exists(var.chk_cosmos) and xbmcvfs.exists(var.chkset_cosmos):
                chk_auth_cosmos = xbmcaddon.Addon('plugin.video.cosmos').getSetting("pm_access_token")
                if not str(your_pm_token) == str(chk_auth_cosmos) or str(chk_auth_cosmos) == '':
                    addon = xbmcaddon.Addon("plugin.video.cosmos")
                    addon.setSetting("pm_access_token", your_pm_token)
                    addon.setSetting("pm_auth_done", 'true' if your_pm_token else 'false')
        except:
            xbmc.log('%s: Cosmos Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #The Archives PM
        try:
            if xbmcvfs.exists(var.chk_thearchives) and xbmcvfs.exists(var.chkset_thearchives):
                chk_auth_thearchives = xbmcaddon.Addon('plugin.video.thearchives').getSetting("pm.token")
                if not str(your_pm_token) == str(chk_auth_thearchives) or str(chk_auth_thearchives) == '':
                    addon = xbmcaddon.Addon("plugin.video.thearchives")
                    addon.setSetting("pm.token", your_pm_token)
                    addon.setSetting("pm.enabled", 'true')
                    addon.setSetting("pm_access_token", your_pm_token)
                    addon.setSetting("pm_auth_done", 'true')
        except:
            xbmc.log('%s: The Archives Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Diamond Media Player Premiumize
        try:
            if xbmcvfs.exists(var.chk_rdtplayer) and xbmcvfs.exists(var.chkset_rdtplayer):
                chk_auth_rdtplayer = xbmcaddon.Addon('plugin.program.rdtplayer').getSetting("premiumize_api_key")
                if not str(your_pm_token) == str(chk_auth_rdtplayer) or str(chk_auth_rdtplayer) == '':
                    addon = xbmcaddon.Addon("plugin.program.rdtplayer")
                    addon.setSetting("premiumize_api_key", your_pm_token)
        except:
            xbmc.log('%s: Diamond Media Player Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Prism Premiumize
    #premiumize.username matters, not just cosmetic: Prism's own OAuth flow
    #(resources/lib/debrid/premiumize.py's _poll_token) always sets it from a
    #live account_info() call right after the token, and its settings screen
    #reads it to show "authorized" - a token with enabled=true but no username
    #still displays as unauthorized. Confirmed live: Prism showed Premiumize as
    #not authorized with only token+enabled set, on a real box, 2026-09-28.
        try:
            if xbmcvfs.exists(var.chk_prism) and xbmcvfs.exists(var.chkset_prism):
                chk_auth_prism = xbmcaddon.Addon('plugin.video.prism').getSetting("premiumize.token")
                chk_user_prism = xbmcaddon.Addon('plugin.video.prism').getSetting("premiumize.username")
                # A token synced before this username fix existed matches on every later
                # ReSync and never re-enters this block, so username stays blank forever
                # unless a mismatch on username alone can also trigger the write. Confirmed
                # live, 2026-09-29: token+enabled matched already, username never backfilled.
                if (not str(your_pm_token) == str(chk_auth_prism) or str(chk_auth_prism) == ''
                                or not str(your_pm_username) == str(chk_user_prism)):
                    addon = xbmcaddon.Addon("plugin.video.prism")
                    addon.setSetting("premiumize.token", your_pm_token)
                    addon.setSetting("premiumize.username", your_pm_username)
                    addon.setSetting("premiumize.enabled", 'true')
        except:
            xbmc.log('%s: Prism Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #TMDb Movies Premiumize
        try:
            if xbmcvfs.exists(var.chk_tmdbmovies) and xbmcvfs.exists(var.chkset_tmdbmovies):
                chk_auth_tmdbmovies = xbmcaddon.Addon('plugin.video.tmdbmovies').getSetting("pm_api_key")
                if not str(your_pm_token) == str(chk_auth_tmdbmovies) or str(chk_auth_tmdbmovies) == '':
                    addon = xbmcaddon.Addon("plugin.video.tmdbmovies")
                    addon.setSetting("pm_api_key", your_pm_token)
        except:
            xbmc.log('%s: TMDb Movies Premiumize Failed!' % var.amgr, xbmc.LOGINFO)

    #Youtube Theater Premiumize
        try:
            if xbmcvfs.exists(var.chk_youtubetheater) and xbmcvfs.exists(var.chkset_youtubetheater):
                chk_auth_ytheater = xbmcaddon.Addon('plugin.video.youtubetheater').getSetting("premiumize.token")
                if not str(your_pm_token) == str(chk_auth_ytheater) or str(chk_auth_ytheater) == '':
                    addon = xbmcaddon.Addon("plugin.video.youtubetheater")
                    addon.setSetting("premiumize.token", your_pm_token)
                    addon.setSetting("debrid_use_pm", 'true')
        except:
            xbmc.log('%s: Youtube Theater Premiumize Failed!' % var.amgr, xbmc.LOGINFO)
