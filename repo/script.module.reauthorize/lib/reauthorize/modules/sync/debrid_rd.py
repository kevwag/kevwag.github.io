import xbmc, xbmcaddon
import xbmcvfs
import os
import json

from libs.common import var

char_remov = ["'", ",", ")","("]

#Account Manager Real-Debrid
# Shared accessor: a cached Addon handle can revert settings written
# through another instance. See control._Settings.
from reauthorize.modules.control import accountmgr
from reauthorize.modules import control
your_rd_username = accountmgr.getSetting("realdebrid.username")
your_rd_token = accountmgr.getSetting("realdebrid.token")
your_rd_client_id = accountmgr.getSetting("realdebrid.client_id")
your_rd_refresh = accountmgr.getSetting("realdebrid.refresh")
your_rd_secret = accountmgr.getSetting("realdebrid.secret")

class Auth:
    def realdebrid_auth(self):
    #Seren RD
        try:
            if xbmcvfs.exists(var.chk_seren) and xbmcvfs.exists(var.chkset_seren): #Check that the addon is installed and settings.xml exists

                #Get add-on setting to compare
                chk_auth_seren = xbmcaddon.Addon('plugin.video.seren').getSetting("rd.auth")
                chk_auth_seren_pm = xbmcaddon.Addon('plugin.video.seren').getSetting("premiumize.token")
                chk_auth_seren_ad = xbmcaddon.Addon('plugin.video.seren').getSetting("alldebrid.apikey")
                if not str(your_rd_token) == str(chk_auth_seren) or str(chk_auth_seren) == '': #Compare Account Mananger token to Add-on token. If they match authorization is skipped

                    #Write data to settings.xml
                    addon = xbmcaddon.Addon("plugin.video.seren")
                    addon.setSetting("rd.username", your_rd_username)
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    premium_stat = ("Premium")
                    addon.setSetting("realdebrid.premiumstatus", premium_stat)

                    #Enable authorized debrid services
                    enabled_rd = ("true")
                    addon.setSetting("realdebrid.enabled", enabled_rd)

                    if str(chk_auth_seren_pm) != '': #Check if Premiumize is authorized
                        enabled_pm = ("true")
                        addon.setSetting("premiumize.enabled", enabled_pm)
                    else:
                        enabled_pm = ("false")
                        addon.setSetting("premiumize.enabled", enabled_pm)

                    if str(chk_auth_seren_ad) != '': #Check if Real-Debrid is authorized
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enabled", enabled_ad)
        except:
            xbmc.log('%s: Seren Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Coalition RD
        try:
            if xbmcvfs.exists(var.chk_coal) and xbmcvfs.exists(var.chkset_coal):
                chk_auth_coal = xbmcaddon.Addon('plugin.video.coalition').getSetting("rd.token")
                chk_auth_coal_pm = xbmcaddon.Addon('plugin.video.coalition').getSetting("pm.token")
                chk_auth_coal_ad = xbmcaddon.Addon('plugin.video.coalition').getSetting("ad.token")
                if not str(your_rd_token) == str(chk_auth_coal) or str(chk_auth_coal) == '':

                    addon = xbmcaddon.Addon("plugin.video.coalition")
                    addon.setSetting("rd.username", your_rd_username)
                    addon.setSetting("rd.token", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    enabled_rd = ("true")
                    addon.setSetting("rd.enabled", enabled_rd)

                    if str(chk_auth_coal_pm) != '':
                        enabled_pm = ("true")
                        addon.setSetting("pm.enabled", enabled_pm)
                    else:
                        enabled_pm = ("false")
                        addon.setSetting("pm.enabled", enabled_pm)

                    if str(chk_auth_coal_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("ad.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("ad.enabled", enabled_ad)
        except:
            xbmc.log('%s: Coalition Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #POV RD
        try:
            if xbmcvfs.exists(var.chk_pov) and xbmcvfs.exists(var.chkset_pov):
                chk_auth_pov = xbmcaddon.Addon('plugin.video.pov').getSetting("rd.token")
                chk_auth_pov_pm = xbmcaddon.Addon('plugin.video.pov').getSetting("pm.token")
                chk_auth_pov_ad = xbmcaddon.Addon('plugin.video.pov').getSetting("ad.token")
                if not str(your_rd_token) == str(chk_auth_pov) or str(chk_auth_pov) == '':

                    addon = xbmcaddon.Addon("plugin.video.pov")
                    addon.setSetting("rd.username", your_rd_username)
                    addon.setSetting("rd.token", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    enabled_rd = ("true")
                    addon.setSetting("rd.enabled", enabled_rd)

                    if str(chk_auth_pov_pm) != '':
                        enabled_pm = ("true")
                        addon.setSetting("pm.enabled", enabled_pm)
                    else:
                        enabled_pm = ("false")
                        addon.setSetting("pm.enabled", enabled_pm)

                    if str(chk_auth_pov_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("ad.enabled", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("ad.enabled", enabled_ad)
        except:
            xbmc.log('%s: POV Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Umbrella RD
        try:
            if xbmcvfs.exists(var.chk_umb) and xbmcvfs.exists(var.chkset_umb):
                chk_auth_umb = xbmcaddon.Addon('plugin.video.umbrella').getSetting("realdebridtoken")
                chk_auth_umb_pm = xbmcaddon.Addon('plugin.video.umbrella').getSetting("premiumizetoken")
                chk_auth_umb_ad = xbmcaddon.Addon('plugin.video.umbrella').getSetting("alldebridtoken")
                if not str(your_rd_token) == str(chk_auth_umb) or str(chk_auth_umb) == '':

                    addon = xbmcaddon.Addon("plugin.video.umbrella")
                    addon.setSetting("realdebridusername", your_rd_username)
                    addon.setSetting("realdebridtoken", your_rd_token)
                    addon.setSetting("realdebrid.clientid", your_rd_client_id)
                    addon.setSetting("realdebridrefresh", your_rd_refresh)
                    addon.setSetting("realdebridsecret", your_rd_secret)

                    enabled_rd = ("true")
                    addon.setSetting("realdebrid.enable", enabled_rd)


                    if str(chk_auth_umb_pm) != '':
                        enabled_pm = ("true")
                        addon.setSetting("premiumize.enable", enabled_pm)
                    else:
                        enabled_pm = ("false")
                        addon.setSetting("premiumize.enable", enabled_pm)

                    if str(chk_auth_umb_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enable", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enable", enabled_ad)
        except:
            xbmc.log('%s: Umbrella Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Infinity RD
        try:
            if xbmcvfs.exists(var.chk_infinity) and xbmcvfs.exists(var.chkset_infinity):
                chk_auth_infinity = xbmcaddon.Addon('plugin.video.infinity').getSetting("realdebridtoken")
                chk_auth_infinity_pm = xbmcaddon.Addon('plugin.video.infinity').getSetting("premiumizetoken")
                chk_auth_infinity_ad = xbmcaddon.Addon('plugin.video.infinity').getSetting("alldebridtoken")
                if not str(your_rd_token) == str(chk_auth_infinity) or str(chk_auth_infinity) == '':

                    addon = xbmcaddon.Addon("plugin.video.infinity")
                    addon.setSetting("realdebridusername", your_rd_username)
                    addon.setSetting("realdebridtoken", your_rd_token)
                    addon.setSetting("realdebrid.clientid", your_rd_client_id)
                    addon.setSetting("realdebridrefresh", your_rd_refresh)
                    addon.setSetting("realdebridsecret", your_rd_secret)

                    enabled_rd = ("true")
                    addon.setSetting("realdebrid.enable", enabled_rd)


                    if str(chk_auth_infinity_pm) != '':
                        enabled_pm = ("true")
                        addon.setSetting("premiumize.enable", enabled_pm)
                    else:
                        enabled_pm = ("false")
                        addon.setSetting("premiumize.enable", enabled_pm)

                    if str(chk_auth_infinity_ad) != '':
                        enabled_ad = ("true")
                        addon.setSetting("alldebrid.enable", enabled_ad)
                    else:
                        enabled_ad = ("false")
                        addon.setSetting("alldebrid.enable", enabled_ad)
        except:
            xbmc.log('%s: Infinity Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Shadow RD
        try:
            if xbmcvfs.exists(var.chk_shadow) and not xbmcvfs.exists(var.shadow_ud):
                os.mkdir(var.shadow_ud)
                xbmcvfs.copy(os.path.join(var.shadow), os.path.join(var.chkset_shadow))

            if xbmcvfs.exists(var.chk_shadow) and not xbmcvfs.exists(var.chkset_shadow):
                xbmcvfs.copy(os.path.join(var.shadow), os.path.join(var.chkset_shadow))

            if xbmcvfs.exists(var.chk_shadow) and xbmcvfs.exists(var.chkset_shadow):
                chk_auth_shadow = xbmcaddon.Addon('plugin.video.shadow').getSetting("rd.auth")
                chk_auth_shadow_pm = xbmcaddon.Addon('plugin.video.shadow').getSetting("premiumize.token")
                chk_auth_shadow_ad = xbmcaddon.Addon('plugin.video.shadow').getSetting("alldebrid.token")
                if not str(your_rd_token) == str(chk_auth_shadow) or str(chk_auth_shadow) == '':

                    addon = xbmcaddon.Addon("plugin.video.shadow")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    rd_use = ("true")
                    addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_shadow_pm) != '':
                        pm_use = ("true")
                        addon.setSetting("debrid_use_pm", pm_use)
                    else:
                        pm_use = ("false")
                        addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_shadow_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Shadow Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Ghost RD
        try:
            if xbmcvfs.exists(var.chk_ghost) and not xbmcvfs.exists(var.ghost_ud):
                os.mkdir(var.ghost_ud)
                xbmcvfs.copy(os.path.join(var.ghost), os.path.join(var.chkset_ghost))

            if xbmcvfs.exists(var.chk_ghost) and not xbmcvfs.exists(var.chkset_ghost):
                xbmcvfs.copy(os.path.join(var.ghost), os.path.join(var.chkset_ghost))

            if xbmcvfs.exists(var.chk_ghost) and xbmcvfs.exists(var.chkset_ghost):
                chk_auth_ghost = xbmcaddon.Addon('plugin.video.ghost').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_ghost) or str(chk_auth_ghost) == '':

                    addon = xbmcaddon.Addon("plugin.video.ghost")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("0")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Ghost Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Blue Balls RD
        try:
            if xbmcvfs.exists(var.chk_blueballs) and not xbmcvfs.exists(var.blueballs_ud):
                os.mkdir(var.blueballs_ud)
                xbmcvfs.copy(os.path.join(var.blueballs), os.path.join(var.chkset_blueballs))

            if xbmcvfs.exists(var.chk_blueballs) and not xbmcvfs.exists(var.chkset_blueballs):
                xbmcvfs.copy(os.path.join(var.blueballs), os.path.join(var.chkset_blueballs))

            if xbmcvfs.exists(var.chk_blueballs) and xbmcvfs.exists(var.chkset_blueballs):
                chk_auth_blueballs = xbmcaddon.Addon('plugin.video.blueballs').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_blueballs) or str(chk_auth_blueballs) == '':

                    addon = xbmcaddon.Addon("plugin.video.blueballs")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("0")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Blue Balls Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Twisted RD
        try:
            if xbmcvfs.exists(var.chk_twisted) and not xbmcvfs.exists(var.twisted_ud):
                os.mkdir(var.twisted_ud)
                xbmcvfs.copy(os.path.join(var.twisted), os.path.join(var.chkset_twisted))

            if xbmcvfs.exists(var.chk_twisted) and not xbmcvfs.exists(var.chkset_twisted):
                xbmcvfs.copy(os.path.join(var.twisted), os.path.join(var.chkset_twisted))

            if xbmcvfs.exists(var.chk_twisted) and xbmcvfs.exists(var.chkset_twisted):
                chk_auth_twisted = xbmcaddon.Addon('plugin.video.twisted').getSetting("rd.auth")
                chk_auth_twisted_pm = xbmcaddon.Addon('plugin.video.twisted').getSetting("premiumize.token")
                chk_auth_twisted_ad = xbmcaddon.Addon('plugin.video.twisted').getSetting("alldebrid.token")
                if not str(your_rd_token) == str(chk_auth_twisted) or str(chk_auth_twisted) == '':

                    addon = xbmcaddon.Addon("plugin.video.twisted")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    rd_use = ("true")
                    addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_twisted_pm) != '':
                        pm_use = ("true")
                        addon.setSetting("debrid_use_pm", pm_use)
                    else:
                        pm_use = ("false")
                        addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_twisted_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Twisted Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Aliunde K19 RD
        try:
            if xbmcvfs.exists(var.chk_aliunde) and xbmcvfs.exists(var.chkset_aliunde):
                chk_auth_aliunde = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("rd.auth")
                chk_auth_aliunde_pm = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("premiumize.token")
                chk_auth_aliunde_ad = xbmcaddon.Addon('plugin.video.aliundek19').getSetting("alldebrid.token")
                if not str(your_rd_token) == str(chk_auth_aliunde) or str(chk_auth_aliunde) == '':

                    addon = xbmcaddon.Addon("plugin.video.aliundek19")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    rd_use = ("true")
                    addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_aliunde_pm) != '':
                        pm_use = ("true")
                        addon.setSetting("debrid_use_pm", pm_use)
                    else:
                        pm_use = ("false")
                        addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_aliunde_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Aliunde K19 Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Base RD
        try:
            if xbmcvfs.exists(var.chk_base) and not xbmcvfs.exists(var.base_ud):
                os.mkdir(var.base_ud)
                xbmcvfs.copy(os.path.join(var.base), os.path.join(var.chkset_base))

            if xbmcvfs.exists(var.chk_base) and not xbmcvfs.exists(var.chkset_base):
                xbmcvfs.copy(os.path.join(var.base), os.path.join(var.chkset_base))

            if xbmcvfs.exists(var.chk_base) and xbmcvfs.exists(var.chkset_base):
                chk_auth_base = xbmcaddon.Addon('plugin.video.base').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_base) or str(chk_auth_base) == '':

                    addon = xbmcaddon.Addon("plugin.video.base")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    d_select = ("0")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Base Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Chains RD
        try:
            if xbmcvfs.exists(var.chk_chains) and not xbmcvfs.exists(var.chains_ud):
                os.mkdir(var.chains_ud)
                xbmcvfs.copy(os.path.join(var.chains), os.path.join(var.chkset_chains))

            if xbmcvfs.exists(var.chk_chains) and not xbmcvfs.exists(var.chkset_chains):
                xbmcvfs.copy(os.path.join(var.chains), os.path.join(var.chkset_chains))

            if xbmcvfs.exists(var.chk_chains) and xbmcvfs.exists(var.chkset_chains):
                chk_auth_chains = xbmcaddon.Addon('plugin.video.thechains').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_chains) or str(chk_auth_chains) == '':

                    addon = xbmcaddon.Addon("plugin.video.thechains")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    d_use = ("true")
                    addon.setSetting("debrid_use", d_use)

                    d_select = ("0")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Chains Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Patriot RD
        try:
            if xbmcvfs.exists(var.chk_patriot) and not xbmcvfs.exists(var.patriot_ud):
                os.mkdir(var.patriot_ud)
                xbmcvfs.copy(os.path.join(var.patriot), os.path.join(var.chkset_patriot))

            if xbmcvfs.exists(var.chk_patriot) and not xbmcvfs.exists(var.chkset_patriot):
                xbmcvfs.copy(os.path.join(var.patriot), os.path.join(var.chkset_patriot))

            if xbmcvfs.exists(var.chk_patriot) and xbmcvfs.exists(var.chkset_patriot):
                chk_auth_patriot = xbmcaddon.Addon('plugin.video.patriot').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_patriot) or str(chk_auth_patriot) == '':

                    addon = xbmcaddon.Addon("plugin.video.patriot")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    d_select = ("0")
                    addon.setSetting("debrid_select", d_select)
        except:
            xbmc.log('%s: Patriot Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Black Lightning RD: retired 1.5.1 (kept in memory of its developer, not to be used). Sends nothing;
    # a wipe still blanks what earlier versions sent.
        try:
            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and not xbmcvfs.exists(var.blackl_ud):
                os.mkdir(var.blackl_ud)
                xbmcvfs.copy(os.path.join(var.blackl), os.path.join(var.chkset_blackl))

            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and not xbmcvfs.exists(var.chkset_blackl):
                xbmcvfs.copy(os.path.join(var.blackl), os.path.join(var.chkset_blackl))

            if (control.wiping() and xbmcvfs.exists(var.chk_blackl)) and xbmcvfs.exists(var.chkset_blackl):
                chk_auth_blackl = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("rd.auth")
                chk_auth_blackl_pm = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("premiumize.token")
                chk_auth_blackl_ad = xbmcaddon.Addon('plugin.video.blacklightning').getSetting("alldebrid.token")
                if not str(your_rd_token) == str(chk_auth_blackl) or str(chk_auth_blackl) == '':

                    addon = xbmcaddon.Addon("plugin.video.blacklightning")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    rd_use = ("true")
                    addon.setSetting("debrid_use_rd", rd_use)

                    if str(chk_auth_blackl_pm) != '':
                        pm_use = ("true")
                        addon.setSetting("debrid_use_pm", pm_use)
                    else:
                        pm_use = ("false")
                        addon.setSetting("debrid_use_pm", pm_use)

                    if str(chk_auth_blackl_ad) != '':
                        ad_use = ("true")
                        addon.setSetting("debrid_use_ad", ad_use)
                    else:
                        ad_use = ("false")
                        addon.setSetting("debrid_use_ad", ad_use)
        except:
            xbmc.log('%s: Black Lightning Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Chains Genocide RD
        try:
            if xbmcvfs.exists(var.chk_genocide) and not xbmcvfs.exists(var.genocide_ud):
                os.mkdir(var.genocide_ud)
                xbmcvfs.copy(os.path.join(var.genocide), os.path.join(var.chkset_genocide))

            if xbmcvfs.exists(var.chk_genocide) and not xbmcvfs.exists(var.chkset_genocide):
                xbmcvfs.copy(os.path.join(var.genocide), os.path.join(var.chkset_genocide))

            if xbmcvfs.exists(var.chk_genocide) and xbmcvfs.exists(var.chkset_genocide):
                chk_auth_genocide = xbmcaddon.Addon('plugin.video.chainsgenocide').getSetting("realdebrid.token")
                if not str(your_rd_token) == str(chk_auth_genocide) or str(chk_auth_genocide) == '':

                    addon = xbmcaddon.Addon("plugin.video.chainsgenocide")
                    addon.setSetting("realdebrid.username", your_rd_username)
                    addon.setSetting("realdebrid.token", your_rd_token)
                    addon.setSetting("realdebrid.client_id", your_rd_client_id)
                    addon.setSetting("realdebrid.refresh", your_rd_refresh)
                    addon.setSetting("realdebrid.secret", your_rd_secret)
        except:
            xbmc.log('%s: Chains Genocide Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

 #Otaku RD
        try:
            if xbmcvfs.exists(var.chk_otaku) and not xbmcvfs.exists(var.otaku_ud):
                os.mkdir(var.otaku_ud)
                xbmcvfs.copy(os.path.join(var.otaku), os.path.join(var.chkset_otaku))

            if xbmcvfs.exists(var.chk_otaku) and not xbmcvfs.exists(var.chkset_otaku):
                xbmcvfs.copy(os.path.join(var.otaku), os.path.join(var.chkset_otaku))

            if xbmcvfs.exists(var.chk_otaku) and xbmcvfs.exists(var.chkset_otaku):
                chk_auth_otaku = xbmcaddon.Addon('plugin.video.otaku').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_otaku) or str(chk_auth_otaku) == '':

                    addon = xbmcaddon.Addon("plugin.video.otaku")
                    addon.setSetting("rd.username", your_rd_username)
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)

                    enabled_rd = ("true")
                    addon.setSetting("realdebrid.enabled", enabled_rd)
        except:
            xbmc.log('%s: Otaku Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

 #Realizer RD
        try:

            if xbmcvfs.exists(var.chk_realx) and not xbmcvfs.exists(var.realx_ud):
                os.mkdir(var.realx_ud)
                xbmcvfs.copy(os.path.join(var.realx), os.path.join(var.chkset_realx))

            if xbmcvfs.exists(var.chk_realx) and not xbmcvfs.exists(var.chkset_realx):
                xbmcvfs.copy(os.path.join(var.realx), os.path.join(var.chkset_realx))

            if xbmcvfs.exists(var.chk_realx) and not xbmcvfs.exists(var.chkset_realx_json):
                xbmcvfs.copy(os.path.join(var.realx_json), os.path.join(var.chkset_realx_json))

            if xbmcvfs.exists(var.chk_realx) and xbmcvfs.exists(var.chkset_realx) and xbmcvfs.exists(var.chkset_realx_json):

                with open(var.chkset_realx_json) as r:
                    data = json.load(r)
                    chk_auth_realx = data['token']

                    if not str(your_rd_token) == str(chk_auth_realx) or str(chk_auth_realx) == '':

                        rdauth = {}
                        rdauth = {'client_id': accountmgr.getSetting('realdebrid.client_id'), 'client_secret': accountmgr.getSetting('realdebrid.secret'), 'token': accountmgr.getSetting('realdebrid.token'), 'refresh_token': accountmgr.getSetting('realdebrid.refresh'), 'added': '202312010243'}

                        with open(var.chkset_realx_json, 'w') as w:
                            json.dump(rdauth, w)

        except:
            xbmc.log('%s: Realizer Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #All Accounts RD
        try:
            if xbmcvfs.exists(var.chk_allaccounts) and not xbmcvfs.exists(var.allaccounts_ud):
                os.mkdir(var.allaccounts_ud)
                xbmcvfs.copy(os.path.join(var.allaccounts), os.path.join(var.chkset_allaccounts))

            if xbmcvfs.exists(var.chk_allaccounts) and not xbmcvfs.exists(var.chkset_allaccounts):
                xbmcvfs.copy(os.path.join(var.allaccounts), os.path.join(var.chkset_allaccounts))

            if xbmcvfs.exists(var.chk_allaccounts) and xbmcvfs.exists(var.chkset_allaccounts):
                chk_auth_allaccounts = xbmcaddon.Addon('script.module.allaccounts').getSetting("realdebrid.token")
                if not str(your_rd_token) == str(chk_auth_allaccounts) or str(chk_auth_allaccounts) == '':

                    addon = xbmcaddon.Addon("script.module.allaccounts")
                    addon.setSetting("realdebrid.username", your_rd_username)
                    addon.setSetting("realdebrid.token", your_rd_token)
                    addon.setSetting("realdebrid.client_id", your_rd_client_id)
                    addon.setSetting("realdebrid.refresh", your_rd_refresh)
                    addon.setSetting("realdebrid.secret", your_rd_secret)
        except:
            xbmc.log('%s: All Accounts Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #My Accounts RD
        try:
            if xbmcvfs.exists(var.chk_myaccounts) and not xbmcvfs.exists(var.myaccounts_ud):
                os.mkdir(var.myaccounts_ud)
                xbmcvfs.copy(os.path.join(var.myaccounts), os.path.join(var.chkset_myaccounts))

            if xbmcvfs.exists(var.chk_myaccounts) and not xbmcvfs.exists(var.chkset_myaccounts):
                xbmcvfs.copy(os.path.join(var.myaccounts), os.path.join(var.chkset_myaccounts))

            if xbmcvfs.exists(var.chk_myaccounts) and xbmcvfs.exists(var.chkset_myaccounts):
                chk_auth_myaccounts = xbmcaddon.Addon('script.module.myaccounts').getSetting("realdebrid.token")
                if not str(your_rd_token) == str(chk_auth_myaccounts) or str(chk_auth_myaccounts) == '':

                    addon = xbmcaddon.Addon("script.module.myaccounts")
                    addon.setSetting("realdebrid.username", your_rd_username)
                    addon.setSetting("realdebrid.token", your_rd_token)
                    addon.setSetting("realdebrid.client_id", your_rd_client_id)
                    addon.setSetting("realdebrid.refresh", your_rd_refresh)
                    addon.setSetting("realdebrid.secret", your_rd_secret)
        except:
            xbmc.log('%s: My Accounts Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #ResolveURL RD
        try:
            if xbmcvfs.exists(var.chk_rurl) and not xbmcvfs.exists(var.rurl_ud):
                os.mkdir(var.rurl_ud)
                xbmcvfs.copy(os.path.join(var.rurl), os.path.join(var.chkset_rurl))

            if xbmcvfs.exists(var.chk_rurl) and not xbmcvfs.exists(var.chkset_rurl):
                xbmcvfs.copy(os.path.join(var.rurl), os.path.join(var.chkset_rurl))

            if xbmcvfs.exists(var.chk_rurl) and xbmcvfs.exists(var.chkset_rurl):
                chk_auth_rurl = xbmcaddon.Addon('script.module.resolveurl').getSetting("RealDebridResolver_token")

                if not str(your_rd_token) == str(chk_auth_rurl) or str(chk_auth_rurl) == '':
                    addon = xbmcaddon.Addon("script.module.resolveurl")
                    # 1.4.5 (outside audit): RealDebridResolver_login is a hidden yes/no switch
                    # (default true), not a user name; up to 1.4.4 the RD user name went in it.
                    # A resolver is used only when enabled AND signed in, so a sign-in turns it on.
                    addon.setSetting("RealDebridResolver_login", "true")
                    if your_rd_token:
                        addon.setSetting("RealDebridResolver_enabled", "true")
                    addon.setSetting("RealDebridResolver_token", your_rd_token)
                    addon.setSetting("RealDebridResolver_client_id", your_rd_client_id)
                    addon.setSetting("RealDebridResolver_refresh", your_rd_refresh)
                    addon.setSetting("RealDebridResolver_client_secret", your_rd_secret)

                    cache_only = ("true")
                    addon.setSetting("RealDebridResolver_cached_only", cache_only)
        except:
            xbmc.log('%s: ResolveURL Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Gears RD
        try:
            if xbmcvfs.exists(var.chk_gears_video) and xbmcvfs.exists(var.chkset_gears):

                from reauthorize.modules.db import debrid_db
                conn = debrid_db.create_conn(var.gears_settings_db)

                with conn:
                    cursor = conn.cursor()
                    cursor.execute('''SELECT setting_value FROM settings WHERE setting_id = ?''', ('rd.token',))
                    auth_rd = cursor.fetchone()
                    chk_auth_gears = str(auth_rd)

                    cursor.execute('''SELECT setting_value FROM settings WHERE setting_id = ?''', ('pm.token',))
                    auth_pm = cursor.fetchone()
                    chk_auth_gears_pm = str(auth_pm)

                    cursor.execute('''SELECT setting_value FROM settings WHERE setting_id = ?''', ('ad.token',))
                    auth_ad = cursor.fetchone()
                    chk_auth_gears_ad = str(auth_ad)
                    cursor.close()

                    for char in char_remov:
                        chk_auth_gears = chk_auth_gears.replace(char, "")

                    if not str(your_rd_token) == chk_auth_gears:

                        from reauthorize.modules.db import debrid_db
                        debrid_db.auth_gears_rd()

                        for char in char_remov:
                            chk_auth_gears_pm = chk_auth_gears_pm.replace(char, "")

                        if chk_auth_gears_pm != 'empty_setting' or chk_auth_gears_pm != '' or chk_auth_gears_pm != None:
                            from reauthorize.modules.db import debrid_db
                            debrid_db.enable_gears_pm()
                        else:
                            from reauthorize.modules.db import debrid_db
                            debrid_db.disable_gears_pm()

                        for char in char_remov:
                            chk_auth_gears_ad = chk_auth_gears_ad.replace(char, "")

                        if chk_auth_gears_ad != 'empty_setting' or chk_auth_gears_ad != '' or chk_auth_gears_ad != None:
                            from reauthorize.modules.db import debrid_db
                            debrid_db.enable_gears_ad()
                        else:
                            from reauthorize.modules.db import debrid_db
                            debrid_db.disable_gears_ad()
                        var.remake_settings()
        except:
            xbmc.log('%s: Gears Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Genocide (plugin.video.genocide) RD
        try:
            if xbmcvfs.exists(var.chk_newgenocide) and xbmcvfs.exists(var.chkset_newgenocide):
                chk_auth_newgenocide = xbmcaddon.Addon('plugin.video.genocide').getSetting("realdebrid.token")
                if not str(your_rd_token) == str(chk_auth_newgenocide) or str(chk_auth_newgenocide) == '':
                    addon = xbmcaddon.Addon("plugin.video.genocide")
                    addon.setSetting("realdebrid.token", your_rd_token)
                    addon.setSetting("realdebrid.username", your_rd_username)
                    addon.setSetting("realdebrid.client_id", your_rd_client_id)
                    addon.setSetting("realdebrid.refresh", your_rd_refresh)
                    addon.setSetting("realdebrid.secret", your_rd_secret)
                    addon.setSetting("realdebrid.enable", 'true')
        except:
            xbmc.log('%s: Genocide Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Orion RD
        try:
            if xbmcvfs.exists(var.chk_orion) and xbmcvfs.exists(var.chkset_orion):
                chk_auth_orion = xbmcaddon.Addon('plugin.video.orion').getSetting("rd_token")
                if not str(your_rd_token) == str(chk_auth_orion) or str(chk_auth_orion) == '':
                    addon = xbmcaddon.Addon("plugin.video.orion")
                    addon.setSetting("rd_token", your_rd_token)
                    addon.setSetting("rd_refresh", your_rd_refresh)
                    addon.setSetting("rd_client_id", your_rd_client_id)
                    addon.setSetting("rd_client_secret", your_rd_secret)
                    # No rd_expires: ReAuthorize never stores a
                    # Real-Debrid expiry, it reads it live from the
                    # API. The line that used to be here referenced
                    # an undefined name, so it raised every time and
                    # the bare except swallowed it - which meant
                    # rd_enabled below never ran and Orion got a
                    # token it would not use.
                    addon.setSetting("rd_enabled", 'true')
        except:
            xbmc.log('%s: Orion Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Red Light RD
        try:
            from reauthorize.modules.db import redlight_db
            redlight_db.push([('rd.token', your_rd_token),
                              ('rd.refresh', your_rd_refresh),
                              ('rd.client_id', your_rd_client_id),
                              ('rd.secret', your_rd_secret),
                              ('rd.account_id', your_rd_username),
                              ('rd.enabled', 'true')])
        except:
            xbmc.log('%s: Red Light Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Cosmos RD
        try:
            if xbmcvfs.exists(var.chk_cosmos) and xbmcvfs.exists(var.chkset_cosmos):
                chk_auth_cosmos = xbmcaddon.Addon('plugin.video.cosmos').getSetting("rd_access_token")
                if not str(your_rd_token) == str(chk_auth_cosmos) or str(chk_auth_cosmos) == '':
                    addon = xbmcaddon.Addon("plugin.video.cosmos")
                    addon.setSetting("rd_access_token", your_rd_token)
                    addon.setSetting("rd_refresh_token", your_rd_refresh)
                    addon.setSetting("rd_client_id", your_rd_client_id)
                    addon.setSetting("rd_client_secret", your_rd_secret)
                    addon.setSetting("rd_auth_done", 'true' if your_rd_token else 'false')
                    if not your_rd_token:
                        addon.setSetting("rd_username", '')
        except:
            xbmc.log('%s: Cosmos Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #The Archives RD
        try:
            if xbmcvfs.exists(var.chk_thearchives) and xbmcvfs.exists(var.chkset_thearchives):
                chk_auth_thearchives = xbmcaddon.Addon('plugin.video.thearchives').getSetting("rd.token")
                chk_auth_thearchives_pm = xbmcaddon.Addon('plugin.video.thearchives').getSetting("pm.token")
                chk_auth_thearchives_ad = xbmcaddon.Addon('plugin.video.thearchives').getSetting("ad.token")
                if not str(your_rd_token) == str(chk_auth_thearchives) or str(chk_auth_thearchives) == '':

                    addon = xbmcaddon.Addon("plugin.video.thearchives")
                    addon.setSetting("rd.token", your_rd_token)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.secret", your_rd_secret)
                    addon.setSetting("rd.enabled", 'true')
                    addon.setSetting("rd_access_token", your_rd_token)
                    addon.setSetting("rd_refresh_token", your_rd_refresh)
                    addon.setSetting("rd_client_id", your_rd_client_id)
                    addon.setSetting("rd_client_secret", your_rd_secret)
                    addon.setSetting("rd_auth_done", 'true')

                    if str(chk_auth_thearchives_pm) != '':
                        addon.setSetting("pm.enabled", 'true')
                    else:
                        addon.setSetting("pm.enabled", 'false')

                    if str(chk_auth_thearchives_ad) != '':
                        addon.setSetting("ad.enabled", 'true')
                    else:
                        addon.setSetting("ad.enabled", 'false')
        except:
            xbmc.log('%s: The Archives Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Diamond Media Player RD
        try:
            if xbmcvfs.exists(var.chk_rdtplayer) and xbmcvfs.exists(var.chkset_rdtplayer):
                chk_auth_rdtplayer = xbmcaddon.Addon('plugin.program.rdtplayer').getSetting("api_key")
                if not str(your_rd_token) == str(chk_auth_rdtplayer) or str(chk_auth_rdtplayer) == '':
                    addon = xbmcaddon.Addon("plugin.program.rdtplayer")
                    addon.setSetting("api_key", your_rd_token)
        except:
            xbmc.log('%s: Diamond Media Player Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Prism RD
        try:
            if xbmcvfs.exists(var.chk_prism) and xbmcvfs.exists(var.chkset_prism):
                chk_auth_prism = xbmcaddon.Addon('plugin.video.prism').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_prism) or str(chk_auth_prism) == '':
                    addon = xbmcaddon.Addon("plugin.video.prism")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.secret", your_rd_secret)
                    addon.setSetting("realdebrid.enabled", 'true')
        except:
            xbmc.log('%s: Prism Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #TMDb Movies RD
    #No AllDebrid support in this addon at all - not guessed, confirmed absent
    #from both its settings.xml and a source grep.
        try:
            if xbmcvfs.exists(var.chk_tmdbmovies) and xbmcvfs.exists(var.chkset_tmdbmovies):
                chk_auth_tmdbmovies = xbmcaddon.Addon('plugin.video.tmdbmovies').getSetting("rd_api_key")
                if not str(your_rd_token) == str(chk_auth_tmdbmovies) or str(chk_auth_tmdbmovies) == '':
                    addon = xbmcaddon.Addon("plugin.video.tmdbmovies")
                    addon.setSetting("rd_api_key", your_rd_token)
        except:
            xbmc.log('%s: TMDb Movies Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)

    #Youtube Theater RD
    #Despite the name, this is a Shadow-family debrid/streaming addon (Diamond
    #Build, same publisher as Diamond Media Player) - confirmed from its real
    #settings.xml and source, not from its label. Trakt client id/secret are
    #honoured from settings (Addon.getSetting('trakt_client_id') or a hardcoded
    #default), so no source patching or router.py block needed there.
        try:
            if xbmcvfs.exists(var.chk_youtubetheater) and xbmcvfs.exists(var.chkset_youtubetheater):
                chk_auth_ytheater = xbmcaddon.Addon('plugin.video.youtubetheater').getSetting("rd.auth")
                if not str(your_rd_token) == str(chk_auth_ytheater) or str(chk_auth_ytheater) == '':
                    addon = xbmcaddon.Addon("plugin.video.youtubetheater")
                    addon.setSetting("rd.auth", your_rd_token)
                    addon.setSetting("rd.refresh", your_rd_refresh)
                    addon.setSetting("rd.client_id", your_rd_client_id)
                    addon.setSetting("rd.secret", your_rd_secret)
                    addon.setSetting("debrid_use_rd", 'true')
        except:
            xbmc.log('%s: Youtube Theater Real-Debrid Failed!' % var.amgr, xbmc.LOGINFO)
