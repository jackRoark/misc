# ==============================================================================
# https://chat.deepseek.com/share/0yn00e7685gbwr95n1
# use 
# win32api.py to get current handles for "longList", "Phemex"  
# and 
# win32api_restore.py reposiiton
# https://claude.ai/chat/432b5a94-f4c7-4e19-a874-9a118c7a5889
# https://chat.deepseek.com/a/chat/s/9c8adc72-63cf-448f-bfc2-48e62ba65750
# https://copilot.microsoft.com/shares/LUvxR1KrvRE5ey5aB77mm
# ==============================================================================
import win32gui
import win32process
import json
import traceback
import pywintypes

def restore_window_direct(hwnd, rect):
    """Restore specific window by handle and rectangle"""
    if win32gui.IsWindow(hwnd):
        # Restore/unminimize the window first
        win32gui.ShowWindow(hwnd, 9) # win32con.SW_RESTORE = 9
        
        left, top, right, bottom = rect
        win32gui.MoveWindow(hwnd, left, top, right-left, bottom-top, True)
        return True
    return False

windows_to_size_back = [
    # edge
    (1578752, [-28, -11, 3846, 1167]  , 'phemex admin web console (phemex.com/futures)'),
    
    # # tv chart layouts (search: '% / ')
    (527526  ,[-19, -1088, 1917, -22]   ,"CYSUSDT.P ▲ 0.2512 +13.26% / bradyBunch"),
    (657186  ,[-19, -1088, 1917, -22]   ,"PIPPINUSDT.P ▲ 0.04629 +11.33% / notes"),
    (1442620   ,[-1687, -15, 3021, 1048]  ,"PIPPINUSDT.P ▲ 0.04629 +11.33% / longList"),

    # code
    (2558618   ,[-12, -1080, 956, -723] , 'vsCode--log_fn_addTPs.txt'),
    (2235312   ,[-12, -795, 956, -423]  , 'vsCode--websocket kline'),
    (1771756   ,[-10, -446, 3408, 558]  , 'vsCode--websocket entry output'),
    (11993550  ,[949, -1080, 1909, -438], 'vsCode--log_raw.txt '),
    (200792    ,[0, 0, 1920, 1161]      , "win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),
    (527870    ,[0, 0, 1920, 1161]      , "gcf_folder_compare (Workspace) - Visual Studio Code"),
    (2034270   ,[-12, -1080, 956, -723] , "log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),
    (461736    ,[949, -1080, 1909, -438], "log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),
    (265014    ,[1912, -9, 3848, 1057]  , "closedPNL_I_compact.py - phoenixRisen_closedPNL (Workspace) - Visual Studio Code"),
    (2100626   ,[1912, -9, 3848, 1057]  , "log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),
    (132574    ,[0, 0, 1920, 1161]      , "deploy_pSAR.bat - phoenixRisen_CLIs_4+1 (Workspace) - Visual Studio Code"),
    (199406    ,[-1688, 12, 8, 1048]    , "websocket_entryCurrent.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),
    (2427960   ,[0, 257, 1920, 1025]    , "Python: pippin_loop.prompt - phoenixRisen_2g (Workspace) - Visual Studio Code"),
    (1771756   ,[-10, -446, 3408, 558]  , "Python: websocket_entryCurrent - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),
    (132580    ,[0, 0, 1920, 1161]      , "notes.txt - gcf_folder_compare (Workspace) - Visual Studio Code"),
    (265014   ,[-1688, 12, 8, 1048]     , "limitTP_buyORsell.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),    
    (200792   ,[0, 0, 1920, 1161]                ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                        
    (527870   ,[-32000, -32000, -31840, -31972]  ,"highest.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),                        
    (1180380  ,[-1688, 12, 8, 1048]              ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                         
    (1706808  ,[-1688, 12, 8, 1048]              ,"limitTP_buyORsell.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),    
    (1316076  ,[-8, -8, 1928, 1169]              ,"debug_replenish.log - opaWwwroot (Workspace) - Visual Studio Code"),                         
    (1049396  ,[1912, -9, 3848, 1057]            ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                         
    (2034862  ,[949, -1080, 1909, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                            
    (528442   ,[1912, -9, 3848, 1057]            ,"debug_replenish.log - opaWwwroot (Workspace) - Visual Studio Code"),                         

    # pine
    (22351834,[2880, -1, 3840, 1049] , 'pine--atr ratio % - table'),
    ( 2170416,[1920, -1, 2880, 1049] , 'pine--ind_psar_st_adx_volBar_200'),
    ( 8195630,[-1053, 20, 0, 1018]   , 'pine--Line + Shading'),
    (12453578,[-840, 20, 0, 1040]    , 'pine--closedPNL_I_compact'),
    ( 3080496,[-1680, 20, -840, 1040], 'pine--closedOrders'),
    (11665730,[-1680, 20, -840, 1040], 'pine--strategy_pSAR'),
    
    # brave
    (597214  ,[1913, -1, 3261, 1056]  ,"meditation/spotify"),   
    (67204    ,[1913, -1, 2980, 1056]    ,"ai1"),
    (725796    ,[2932, -1, 3847, 1056]    ,"ai2"),

    # onenote
    (201278  ,[2946, -1, 3821, 1049]   ,"ai current topics - OneNote"),    
    (4590254  ,[1939, 498, 3774, 1033]  ,"alert or insomnia - OneNote"),    
    (1774888   ,[1920, -1, 3422, 1049]   ,"specialize in SHORTS - OneNote"),  #lock it in
    
    # file explorer
    (133712   ,[-847, 20, 7, 1047]    ,"ordersCreating"),
    (132330   ,[1401, 0, 1924, 1172]  ,"ClipMate Explorer"), #lock it in
    
    ]

results = []
skipped = 0
restored = 0
failed = 0
for handle, rect, title in windows_to_size_back:
    try:
        success = restore_window_direct(handle, rect)
        if success:
            restored += 1
            results.append({"title": title, "success": True, "reason": None})
            print(f"Window {title}: ✔")
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": "IsWindow returned False"})
            print(f"Window {title}: ✗ (IsWindow returned False)")
    except pywintypes.error as e:
        if e.winerror == 5:  # Access is denied
            skipped += 1
            print(f"⛔ Skipped {title}: Access denied")
            continue
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": str(e)})
            print(f"⚠️ pywintypes error with {title}: {e}")
            
    except Exception as e:
        failed += 1
        results.append({"title": title, "success": False, "reason": str(e)})
        print(f"⚠️ Unexpected error with {title}: {e}")
        traceback.print_exc()

print("Summary vvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(f"Restored:::::::::::::::: {restored}")
print(f"Skipped (access denied): {skipped}")
print(f"Failed:::::::::::::::::: {failed}")
print(f"Total attempted::::::::: {len(results)}")
print("Summary ^^^^^^^^^^^^^^^^^^^^^^^^^^^")

r"""
brave
handle     rect                               title                                                                                                             #
---------  ---------------------------------  --------------------------------------------------------------------------------------------------------------  ---
(17309188  ,[-1688, 12, 8, 1048]              ,"noWM_livingroomLibraryForestFireplaceLadder.jpg (1408×768) - Brave"),                                           0
(9505368   ,[-1688, 12, 8, 1048]              ,"kithcenIslandForestViewShelves.png (1408×768) - Brave"),                                                        1
(3347472   ,[1913, -1, 3163, 1056]            ,"Astral Travelers • Erik Wøllo - Brave"),                                                                        2
(24843030  ,[-32000, -32000, -31840, -31972]  ,"Your Life in Weeks — Wait But Why - Brave"),                                                                    3
(10816340  ,[-847, 20, 7, 1047]               ,"closedPNL_I_compact - Google Sheets - Brave"),                                                                  4
(20845594  ,[-1686, 20, -548, 1047]           ,"ledger - Google Sheets - Brave"),                                                                               5
(31852536  ,[1913, -1, 3167, 1056]            ,"WebSocket Error Handling - Brave"),                                                                             6
(28248418  ,[-946, 20, 7, 1040]               ,"Inbox (848) - tbilbao@gmail.com - Gmail - Brave"),                                                              7
(1187218   ,[-19, -1088, 1917, -22]           ,"aba5e3be-0ce7-476b-bd67-d5ef6b9a36ce.jpg (1280×720) - Brave"),                                                  8
(15863358  ,[1949, 45, 3226, 1065]            ,"What do errors mean when sending webhooks ? — TradingView - Brave"),                                            9
(13114542  ,[2516, 15, 3654, 1051]            ,"(17) Slayer - Raining Blood for Christmas #goth #metal #music #musiccover #piano #cover - YouTube - Brave"),   10
(3082816   ,[3001, 33, 3820, 1053]            ,"Photo - Google Photos - Brave"),                                                                               11
(3737006   ,[-19, -1088, 1917, -22]           ,"Source – gcf--psar – Cloud Run – pn--mothers-day – Google Cloud console - Brave"),                             12
(42340818  ,[-32000, -32000, -31840, -31972]  ,"Settings - Notifications - Brave"),                                                                            13
(6164900   ,[-1688, 12, 8, 1048]              ,"wd-20-1 - Google Sheets - Brave"),                                                                             14
(11931376  ,[-32000, -32000, -31840, -31972]  ,"BILBAO, ANTONIO HO3.pdf - Brave"),                                                                             15
(11866242  ,[-1688, 12, 8, 1048]              ,"slash fergie - YouTube - Brave"),           

chrome
D:\_\gitRepos\phoenixRisen>C:\Users\newye\AppData\Local\Programs\Python\Python311\python.exe d:/_/gitRepos/phoenixRisen/ordersCreating/win32api.py
handle     rect                               title                                                                                   #
---------  ---------------------------------  ------------------------------------------------------------------------------------  ---
(265222   ,[-1688, 12, 8, 1048]              ,"libraryForestLivingRoomDusk_.jpg (1280×720) - Google Chrome"),                        0
(3938228   ,[-1680, 20, -687, 1040]           ,"SomaFM Player: n5MD Radio - Google Chrome"),                                          1
(5971588   ,[-1688, 12, 8, 1048]              ,"forest living room library huge.jpg (1280×720) - Google Chrome"),                     2
(39850270  ,[-1688, 12, 8, 1048]              ,"image_597fdbe.png (1408×768) - Google Chrome"),                                       3
(1578480   ,[-32000, -32000, -31840, -31972]  ,"Wells Fargo - Thank you for visiting - Google Chrome"),                               4
(21631890  ,[340, 236, 1623, 1105]            ,"Credit Card, Mortgage, Banking, Auto | Chase Online | Chase.com - Google Chrome"),    5

vscode
handle     rect                               title                                                                                                    #
---------  ---------------------------------  -----------------------------------------------------------------------------------------------------  ---
(789540    ,[0, 0, 1920, 1161]               ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                      0
(199478    ,[-32000, -32000, -31840, -31972]  ,"deploy_pSAR.bat - phoenixRisen_CLIs_4+1 (Workspace) - Visual Studio Code"),                            1
(44897906  ,[-556, 142, -24, 966]             ,"4prices - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                          2
(25891088  ,[1912, -9, 3848, 1057]            ,"closedOrders.pine - phoenixRisen_closedPNL (Workspace) - Visual Studio Code"),                         3
(2235312   ,[-11, -794, 957, -422]            ,"websocket kline - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),              4
(23401116  ,[812, -1080, 1772, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                      5
(45421658  ,[-11, -1080, 1669, -723]          ,"log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),                               6
(15929872  ,[1912, -9, 3848, 1057]            ,"log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),                               7
(461038    ,[0, 0, 1920, 1161]               ,"str_psar_st_adx_volBar_200.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),               8
(22154318  ,[-1688, 12, 8, 1048]              ,"websocket_entryCurrent.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),    9
(2954374   ,[-1688, 12, 8, 1048]              ,"limitsUpdate.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),                  10
(8721076   ,[0, 0, 1920, 1004]                ,"websocket entry output - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),      11

onenote
handle     rect                               title                                                                #
---------  ---------------------------------  -----------------------------------------------------------------  ---
(396968    ,[1941, 38, 3620, 1039]            ,"specialize in SHORTS - OneNote"),                                  0
(20974902  ,[460, 555, 1192, 1122]            ,"A cold wallet is essentially just your private key - OneNote"),    1
(24383208  ,[3306, 38, 3816, 1027]            ,"long sleeve waterproof shirt - OneNote"),                          2
(19864730  ,[3317, 37, 3827, 1026]            ,"scratch - OneNote"),                                               3
(11538180  ,[1994, 460, 3674, 1027]           ,"alert or insomnia - OneNote"),                                     4
(9112330   ,[-32000, -32000, -31840, -31972]  ,"homeowners - OneNote"),                                            5
(17111662  ,[1133, 53, 1905, 1068]            ,"homeowners - OneNote"),                                            6
(2166468  ,[1001, -1080, 1773, 1161]         ,"ai current topics - OneNote"),                                     7
(37424432  ,[0, 0, 1920, 1161]               ,"American Heroes BBQ - OneNote"),                                   8

tradingview
handle     rect                       title                                            #
---------  -------------------------  ---------------------------------------------  ---
(20712002  ,[-1687, -15, 3021, 1048]  ,"TURBOUSDT.P ▲ 0.001174 +0.17% / longList"),    0
(21829934  ,[0, 0, 1920, 1161]       ,"TURBOUSDT.P ▲ 0.001174 +0.17% / notes"),       1

pine script
handle     rect                      title                                                    #
---------  ------------------------  -----------------------------------------------------  ---
(20121990  ,[-1053, 20, 0, 1018]     ,"Line + Shading — Pine Script® Editor"),                0
(10358866  ,[-840, 20, 0, 1040]      ,"closedPNL_I_compact — Pine Script® Editor"),           1
(19662418  ,[-1680, 20, -840, 1040]  ,"closedOrders — Pine Script® Editor"),                  2
(35593758  ,[2880, -1, 3840, 1049]   ,"atr%_bar — Pine Script® Editor"),                      3
(8851292   ,[1920, -1, 2880, 1049]   ,"ind_psar_st_adx_volBar_200 — Pine Script® Editor"),    4

4/09/26 5:49A Thursday
    handle    rect                               title                                                                                                #
--  --------  ---------------------------------  -------------------------------------------------------------------------------------------------  ---
    (132590   ,[0, 0, 1920, 1161]                ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                  0
    (1574850  ,[1920, -1, 2880, 1049]            ,"ind_psar_st_adx_volBar_200 — Pine Script® Editor"),                                                1
    (1182600  ,[2880, -1, 3840, 1049]            ,"volUSD_bar5 — Pine Script® Editor"),                                                               2
    (132346   ,[1912, -9, 3848, 1057]            ,"closedPNL_I_compact.py - phoenixRisen_closedPNL (Workspace) - Visual Studio Code"),                3
    (132626   ,[1912, -9, 3848, 1057]            ,"fns_misc.py - phoenixRisen_fns (Workspace) - Visual Studio Code"),                                 4
    (67728    ,[1912, -9, 3848, 1057]            ,"Gemini_Generated_Image_h9x160h9x160h9x1.png (1380×752) - Brave"),                                  5
    (67718    ,[2873, -1, 3847, 1056]            ,"Algo Trading - Crypto Altcoin Futures Screener - Brave"),                                          6
    (2558004  ,[1912, -9, 3848, 1057]            ,"Gemini_Generated_Image_7lws897lws897lws.png (1380×752) - Brave"),                                  7
    (67714    ,[1912, -9, 3848, 1057]            ,"Gemini_Generated_Image_xfifw1xfifw1xfif.png (1380×752) - Brave"),                                  8
    (198744   ,[1912, -2, 3163, 1056]            ,"Terrene - Album by Lauge, AES Dana | Spotify - Brave"),                                            9
    (2099174  ,[-32000, -32000, -31840, -31972]  ,"(PEMDAS/GEMS - Google Search - Brave"),                                                           10
    (198158   ,[-11, -1080, 957, -723]           ,"log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),                          11
    (198156   ,[949, -1080, 1909, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                 12
    (133238   ,[-11, -1080, 1909, -30]           ,"Source – gcf--psar – Cloud Run – pn--mothers-day – Google Cloud console - Brave"),                13
    (6555458  ,[-19, -1088, 1917, -22]           ,"aba5e3be-0ce7-476b-bd67-d5ef6b9a36ce.jpg (1280×720) - Brave"),                                    14
    (461912   ,[-19, -1088, 1917, -22]           ,"ARIAUSDT.P ▲ 0.7260 +3.45% / notes"),                                                             15
    (527526   ,[-19, -1088, 1917, -22]           ,"BASEDUSDT.P ▼ 0.0571 −7.46% / bradyBunch"),                                                       16
    (396676   ,[374, 88, 1374, 863]              ,"n - OneNote"),                                                                                    17
    (3474274  ,[-840, 20, 0, 1040]               ,"closedPNL_I_compact — Pine Script® Editor"),                                                      18
    (1247636  ,[-1054, 20, 0, 1018]              ,"str_psar_st_adx_volBar_200 — Pine Script® Editor"),                                               19
    (854726   ,[-1680, 20, -840, 1040]           ,"closedOrders — Pine Script® Editor"),                                                             20
    (592964   ,[-1202, 23, -129, 976]            ,"ledger - Google Sheets - Brave"),                                                                 21
    (1509488  ,[-1154, 20, 0, 1040]              ,"closedPNL_I_compact - Google Sheets - Brave"),                                                    22
    (2492496  ,[-1184, 95, -55, 1000]            ,"wd-20-1 - Google Sheets - Brave"),                                                                23
    (1116246  ,[-1064, 12, 8, 1048]              ,"Detailed Tracking - Brave"),                                                                      24
    (132582   ,[-1680, 20, 0, 1040]              ,"init_shared_prices.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),   25
    (132636   ,[-1680, 20, 0, 1040]              ,"limitTP_buyORsell.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),         26
    (265222   ,[-1688, 12, 8, 1048]              ,"libraryForestLivingRoomDusk_.jpg (1280×720) - Google Chrome"),                                    27
    (199790   ,[-1688, 12, 8, 1048]              ,"forest living room library huge.jpg (1280×720) - Google Chrome"),                                 28
    (396240   ,[-1680, 20, 0, 1040]              ,"Microsoft Foundry - Google Chrome"),                                                              29
    (199692   ,[-1680, 20, -687, 1040]           ,"SomaFM Player: n5MD Radio - Google Chrome"),                                                      30
    (199684   ,[-1680, 20, -467, 1040]           ,"Nirvana - Google Chrome"),                                                                        31
    (3213212  ,[-8, -8, 1928, 1169]              ,"noWM_livingroomLibraryForestFireplaceLadder.jpg (1408×768) - Brave"),                             32
    (461696   ,[-32000, -32000, -31840, -31972]  ,"The Hunger Games - Google Play Books - Google Chrome"),                                           33
    (132580   ,[0, 0, 1920, 1161]                ,"ind_psar_st_adx_volBar_200.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),          34
    (460920   ,[364, 14, 880, 137]               ,"kithcenIslandForestViewShelves.png (1408×768) - Brave"),                                          35
    (67726    ,[43, 103, 886, 1047]              ,"PHEMEX_PIPPINUSDT.P, 1_f9f78 - Google Sheets - Brave"),                                           36
    (919442   ,[454, 196, 1592, 1134]            ,"Your Life in Weeks — Wait But Why - Brave"),                                                      37
    (593028   ,[-1687, -15, 3021, 1048]          ,"ARIAUSDT.P ▲ 0.7260 +3.45% / longList"),                                                          38
    (67722    ,[0, 0, 1920, 1050]                ,"vintage-image-of-women-dressed-up-for-party.jpg (2048×1658) - Brave"),                            39
    (198706   ,[1133, 0, 1920, 1057]             ,"Photo - Google Photos - Brave"),                                                                  40
    (132574   ,[0, 0, 1920, 1161]                ,"deploy_pSAR.bat - phoenixRisen_CLIs_4+1 (Workspace) - Visual Studio Code"),                       41
    
    now::2026-04-10 12:03:50.220738
    handle    rect                               title                                                                                                                                                                                                                                        #
--  --------  ---------------------------------  -----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------  ---
    (132590   ,[-1572, 69, 3767, 939]            ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                                                                                                                                                          0
    (1443062  ,[-28, -11, 3846, 1167]            ,"▲ 0.09804 - H/USDT | Real-Time Chart & Trading Tools | Phemex Futures Trading - Personal - Microsoft​ Edge"),                                                                                                                              1
    (593028   ,[-1687, -15, 3021, 1048]          ,"LABUSDT.P ▲ 0.53263 +27.91% / longList"),                                                                                                                                                                                                  2
    (526326   ,[1913, -1, 3171, 1056]            ,"Industry Season 4 (HBO Original Series Soundtrack) - Album by Nathan Micay | Spotify - Brave"),                                                                                                                                            3
    (461528   ,[1913, -1, 3163, 1056]            ,"SSH Authentication Troubleshooting for Google Cloud - Google Gemini - Brave"),                                                                                                                                                             4
    (3736476  ,[719, 78, 1785, 1098]             ,"● notes.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                                                                                                                                                          5
    (2163572  ,[156, 156, 831, 581]              ,"35.234.76.213 - PuTTY"),                                                                                                                                                                                                                   6
    (7145210  ,[-1680, 20, 0, 1040]              ,"Set up Filter Keys"),                                                                                                                                                                                                                      7
    (264156   ,[-11, -1080, 1909, -30]           ,"Edit instance-20250822-215637 instance – Compute Engine – pn--bybitGermany – Google Cloud console - Brave"),                                                                                                                               8
    (1773064  ,[0, -751, 916, -30]               ,"ssh.cloud.google.com/v2/ssh/projects/pn-bybitgermany/zones/europe-west3-c/instances/instance-20250822-215637?authuser=0&hl=en_US&projectNumber=322556618308&useAdminProxy=true - Brave"),                                                  9
    (2099506  ,[774, 201, 1797, 805]             ,"Administrator: Command Prompt"),                                                                                                                                                                                                          10
    (6491084  ,[0, -751, 916, -30]               ,"ssh.cloud.google.com/v2/ssh/projects/pn-bybitgermany/zones/europe-west3-c/instances/instance-20250822-215637?authuser=0&hl=en_US&projectNumber=322556618308&interactiveSerialConsoleMode=true&interactiveSerialConsolePort=1 - Brave"),   11
    (3672938  ,[45, -785, 961, -64]              ,"ssh.cloud.google.com/v2/ssh/projects/pn-bybitgermany/zones/europe-west3-c/instances/instance-20250822-215637?authuser=0&hl=en_US&projectNumber=322556618308&interactiveSerialConsoleMode=true&interactiveSerialConsolePort=1 - Brave"),   12
    (4459294  ,[-1073, 178, -157, 899]           ,"ssh.cloud.google.com/v2/ssh/projects/pn-bybitgermany/zones/europe-west3-c/instances/instance-20250822-215637?authuser=0&hl=en_US&projectNumber=322556618308&useAdminProxy=true - Brave"),                                                 13
    (198640   ,[1920, -1, 3840, 1049]            ,"Gemini_Generated_Image_7lws897lws897lws.png (1380×752) - Brave"),                                                                                                                                                                         14
    (461696   ,[-32000, -32000, -31840, -31972]  ,"The Hunger Games - Google Play Books - Google Chrome"),                                                                                                                                                                                   15
    (198642   ,[2866, -1, 3840, 1049]            ,"Gemini Cloud Assist chat – Gemini for Cloud Co… – pn--bybitGermany – Google Cloud console - Brave"),                                                                                                                                      16
    (1312688  ,[-32000, -32000, -31840, -31972]  ,"giftedprog2@pm.me - OneNote"),                                                                                                                                                                                                            17
    (3474274  ,[-840, 20, 0, 1040]               ,"closedPNL_I_compact — Pine Script® Editor"),                                                                                                                                                                                              18
    (1247636  ,[-1054, 20, 0, 1018]              ,"str_psar_st_adx_volBar_200 — Pine Script® Editor"),                                                                                                                                                                                       19
    (264358   ,[-32000, -32000, -31484, -31911]  ,"kithcenIslandForestViewShelves.png (1408×768) - Brave"),                                                                                                                                                                                  20
    (919620   ,[-32000, -32000, -31840, -31972]  ,"Gemini_Generated_Image_xfifw1xfifw1xfif.png (1380×752) - Brave"),                                                                                                                                                                         21
    (198158   ,[-11, -1080, 957, -723]           ,"log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),                                                                                                                                                                  22
    (198156   ,[949, -1080, 1909, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                                                                                                                                                         23
    (788680   ,[-32000, -32000, -31840, -31972]  ,"ledger - Google Sheets - Brave"),                                                                                                                                                                                                         24
    (132346   ,[-32000, -32000, -31840, -31972]  ,"closedPNL_I_compact.py - phoenixRisen_closedPNL (Workspace) - Visual Studio Code"),                                                                                                                                                       25
    (1902544  ,[-32000, -32000, -31840, -31972]  ,"Your Life in Weeks — Wait But Why - Brave"),                                                                                                                                                                                              26
    (1837496  ,[1920, -1, 3422, 1049]            ,"specialize in SHORTS - OneNote"),                                                                                                                                                                                                         27
    (264234   ,[-32000, -32000, -31484, -31911]  ,"wd-20-1 - Google Sheets - Brave"),                                                                                                                                                                                                        28
    (461912   ,[-32000, -32000, -31500, -31650]  ,"LABUSDT.P ▲ 0.53263 +27.91% / notes"),                                                                                                                                                                                                    29
    (1574850  ,[1920, -1, 2880, 1049]            ,"ind_psar_st_adx_volBar_200 — Pine Script® Editor"),                                                                                                                                                                                       30
    (1182600  ,[2880, -1, 3840, 1049]            ,"volUSD_bar5 — Pine Script® Editor"),                                                                                                                                                                                                      31
    (329710   ,[3105, -1, 3847, 1056]            ,"Photo - Google Photos - Brave"),                                                                                                                                                                                                          32
    (855632   ,[2944, 1, 3819, 1051]             ,"ai current topics - OneNote"),                                                                                                                                                                                                            33
    (1837058  ,[169, 82, 1331, 1116]             ,"ssh.cloud.google.com/v2/ssh/projects/pn-bybitgermany/zones/europe-west3-c/instances/instance-20250822-215637?authuser=0&hl=en_US&projectNumber=322556618308&useAdminProxy=true - Brave"),                                                 34
    (527858   ,[729, 30, 1784, 931]              ,"Administrator: Windows PowerShell"),                                                                                                                                                                                                      35
    (591918   ,[-32000, -32000, -31840, -31972]  ,"Administrator: Windows PowerShell"),                                                                                                                                                                                                      36
    (854726   ,[-1680, 20, -840, 1040]           ,"closedOrders — Pine Script® Editor"),                                                                                                                                                                                                     37
    (132582   ,[-1680, 20, 0, 1040]              ,"init_shared_prices.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),                                                                                                                                           38
    (198636   ,[-32000, -32000, -31484, -31903]  ,"noWM_livingroomLibraryForestFireplaceLadder.jpg (1408×768) - Brave"),                                                                                                                                                                     39
    (5507030  ,[-7, 0, 967, 1168]                ,"Cloud Shell - Brave"),                                                                                                                                                                                                                    40
    (198820   ,[-19, -1088, 1917, -22]           ,"aba5e3be-0ce7-476b-bd67-d5ef6b9a36ce.jpg (1280×720) - Brave"),                                                                                                                                                                            41
    (2426828  ,[-8, -8, 1928, 1169]              ,"IAM & Admin – pn--bybitGermany – Google Cloud console - Brave"),                                                                                                                                                                          42
    (2623810  ,[953, 0, 1927, 1168]              ,"Viewing directories on Linux via SSH - Claude - Brave"),                                                                                                                                                                                  43
    (264248   ,[-32000, -32000, -31484, -31911]  ,"Gemini_Generated_Image_h9x160h9x160h9x1.png (1380×752) - Brave"),                                                                                                                                                                         44
    (198728   ,[-1680, 20, -1164, 109]           ,"Google Contacts - Brave"),                                                                                                                                                                                                                45
    (2756222  ,[-1688, 12, 8, 1048]              ,"Cloud Shell - Brave"),                                                                                                                                                                                                                    46
    (329706   ,[-1154, 20, 0, 1040]              ,"closedPNL_I_compact - Google Sheets - Brave"),                                                                                                                                                                                            47
    (921332   ,[-1072, 20, 0, 1040]              ,"REMINDER: Summit-Questa Montessori School Automatic Payment - tbilbao@gmail.com - Gmail - Brave"),                                                                                                                                        48
    (1182448  ,[-1072, 20, 0, 1040]              ,"REMINDER: Summit-Questa Montessori School Automatic Payment - tbilbao@gmail.com - Gmail - Brave"),                                                                                                                                        49
    (66444    ,[1104, 560, 1424, 880]            ,"Sticky Notes"),                                                                                                                                                                                                                           50
    (198816   ,[43, 103, 886, 1047]              ,"PHEMEX_PIPPINUSDT.P, 1_f9f78 - Google Sheets - Brave"),                                                                                                                                                                                   51
    (2034224  ,[312, 64, 1671, 1094]             ,"Cloud Shell - Brave"),                                                                                                                                                                                                                    52
    (2885846  ,[152, 75, 894, 1132]              ,"pre mint (c27 check register) - Google Sheets - Brave"),                                                                                                                                                                                  53
    (199684   ,[-1680, 20, -467, 1040]           ,"Online Debt Repayment Portal - APH - Google Chrome"),                                                                                                                                                                                     54
    (132626   ,[1912, -9, 3848, 1057]            ,"myFunctions.py - phoenixRisen_fns (Workspace) - Visual Studio Code"),                                                                                                                                                                     55
    (790350   ,[-32000, -32000, -31840, -31972]  ,"TOTAL CHECKING (...3527) - chase.com - Google Chrome"),                                                                                                                                                                                   56
    (132636   ,[-1680, 20, 0, 1040]              ,"limitTP_buyORsell.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),                                                                                                                                                 57
    (132574   ,[0, 0, 1920, 1161]                ,"deploy_pSAR.bat - phoenixRisen_CLIs_4+1 (Workspace) - Visual Studio Code"),                                                                                                                                                               58
    (199790   ,[-1688, 12, 8, 1048]              ,"forest living room library huge.jpg (1280×720) - Google Chrome"),                                                                                                                                                                         59
    (265222   ,[-1688, 12, 8, 1048]              ,"libraryForestLivingRoomDusk_.jpg (1280×720) - Google Chrome"),                                                                                                                                                                            60
    (396240   ,[-1680, 20, 0, 1040]              ,"Microsoft Foundry - Google Chrome"),                                                                                                                                                                                                      61
    (199692   ,[-1680, 20, -687, 1040]           ,"SomaFM Player: n5MD Radio - Google Chrome"),                                                                                                                                                                                              62
    (132580   ,[0, 0, 1920, 1161]                ,"ind_psar_st_adx_volBar_200.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),                                                                                                                                                  63
    (131738   ,[1920, -1, 2224, 310]             ,"Sticky Notes"),                                                                                                                                                                                                                           64
    (66276    ,[0, 0, 1920, 1200]                ,"Microsoft Text Input Application"),                                                                                                                                                                                                       65
    (65954    ,[-1680, -1080, 3840, 1200]        ,"Program Manager"),                                                                                                                                                                                                                        66
    
"""


r"""

D:\_\gitRepos\phoenixRisen>C:\Users\newye\AppData\Local\Programs\Python\Python311\python.exe d:/_/gitRepos/phoenixRisen/ordersCreating/win32api.py
now::2026-05-22 15:42:31.152464
    handle     rect                               title                                                                                                    #
--  ---------  ---------------------------------  -----------------------------------------------------------------------------------------------------  ---
    (265026    ,[-8, -8, 1928, 1169]              ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                      0
    (4981942   ,[1924, -1, 3426, 1049]            ,"proxy proxies on my vms (tags: squid, vm, ip) - OneNote"),                                             1
    (787954    ,[-1152, 32, 7, 1031]              ,"5_5_Passage1.pdf - Brave"),                                                                            2
    (67242     ,[-1202, 23, -76, 1028]            ,"Google Sheets: Sign-in - Brave"),                                                                      3
    (1705918   ,[1913, -1, 2887, 1056]            ,"SQL Region Folding in VS Code - Google Gemini - Brave"),                                               4
    (15668244  ,[-32000, -32000, -31840, -31972]  ,"Google Sheets: Sign-in - Brave"),                                                                      5
    (67284     ,[-32000, -32000, -31840, -31972]  ,"Google Sheets: Sign-in - Brave"),                                                                      6
    (67214     ,[-32000, -32000, -31840, -31972]  ,"Photo - Google Photos - Brave"),                                                                       7
    (3672402   ,[-32000, -32000, -31840, -31972]  ,"CancellationNotice_03764839_02282022_164654776001_ANI - Brave"),                                       8
    (67220     ,[-32000, -32000, -31840, -31972]  ,"docs.google.com - Brave"),                                                                             9
    (199404    ,[-32000, -32000, -31840, -31972]  ,"Photo - Google Photos - Google Chrome"),                                                              10
    (330040    ,[1924, -1, 3426, 1049]            ,"specialize in SHORTS - OneNote"),                                                                     11
    (8457830   ,[-8, -8, 1928, 1169]              ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                                  12
    (9768314   ,[-32000, -32000, -31840, -31972]  ,"homeowners - OneNote"),                                                                               13
    (2296200   ,[-32000, -32000, -31840, -31972]  ,"Meta AI - Brave"),                                                                                    14
    (198160    ,[1920, -1, 3171, 1049]            ,"elevated Dream Deep - playlist by Jack Roark | Spotify - Brave"),                                     15
    (2887942   ,[1920, -1, 3422, 1049]            ,"todo (m)  - OneNote"),                                                                                16
    (854656    ,[-32000, -32000, -31840, -31972]  ,"init_shared_prices.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),       17
    (5704488   ,[2773, 12, 3840, 1040]            ,"Pine Script v5 to v6 conversion - Claude - Brave"),                                                   18
    (9573420   ,[99, 85, 1258, 1084]              ,"BIG-IP ACL denied page - Brave"),                                                                     19
    (1575692   ,[-1688, 12, 8, 1048]              ,"forest living room library huge.jpg (1280×720) - Google Chrome"),                                     20
    (199410    ,[-1688, 12, 8, 1048]              ,"libraryForestLivingRoomDusk_.jpg (1280×720) - Google Chrome"),                                        21
    (199402    ,[-1680, 20, -681, 1040]           ,"raw.githubusercontent.com/wiki/ccxt/ccxt/exchanges/hyperliquid.md - Google Chrome"),                  22
    (12980850  ,[-847, 20, 7, 1047]               ,"Alexa Shopping List - Brave"),                                                                        23
    (657102    ,[2941, -1, 3816, 1049]            ,"ai current topics - OneNote"),                                                                        24
    (5050628   ,[1912, -9, 3848, 1057]            ,"forestwalkWalkwayLeftWoodenFloorsCeilings.jfif (1280×720) - Brave"),                                  25
    (67234     ,[444, 182, 1356, 940]             ,"kithcenIslandForestViewShelves.png (1408×768) - Brave"),                                              26
    (9505430   ,[10, 58, 1003, 1108]              ,"The Hunger Games - Google Play Books - Google Chrome"),                                               27
    (265014    ,[1921, 0, 3839, 1048]             ,"closedOrders.py - phoenixRisen_closedPNL (Workspace) - Visual Studio Code"),                          28
    (265054    ,[284, 100, 1724, 1000]            ,"● UB_0547.csv - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),                    29
    (67250     ,[-1688, 12, 8, 1048]              ,"Gemini_Generated_Image_h9x160h9x160h9x1.png (1380×752) - Brave"),                                     30
    (3409884   ,[-32000, -32000, -31840, -31972]  ,"Google Docs: Sign-in - Brave"),                                                                       31
    (3476444   ,[-32000, -32000, -31840, -31972]  ,"Cart - Walmart.com - Brave"),                                                                         32
    (32445646  ,[-32000, -32000, -31840, -31972]  ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                                  33
    (1118576   ,[-32000, -32000, -31840, -31972]  ,"● phem_pippin_LAB_0427_2008__0502_1654_1777759236.8518884.csv - phem_pippin - Visual Studio Code"),   34
    (14223582  ,[-32000, -32000, -31840, -31972]  ,"ibi™ WebFOCUS® Report - Brave"),                                                                      35
    (67226     ,[-19, -1088, 1917, -8]            ,"noWM_livingroomLibraryForestFireplaceLadder.jpg (1408×768) - Brave"),                                 36
    (67230     ,[-19, -1088, 1917, -22]           ,"4_ChatGPT Image Apr 18, 2026, 01_56_53 PM.png (1024×1536) - Brave"),                                  37
    (67246     ,[-19, -1088, 1917, -22]           ,"Gemini_Generated_Image_xfifw1xfifw1xfif.png (1380×752) - Brave"),                                     38
    (2297418   ,[-32000, -32000, -31840, -31972]  ,"Google Sheets: Sign-in - Brave"),                                                                     39
    (67222     ,[-32000, -32000, -31840, -31972]  ,"Google Sheets: Sign-in - Brave"),                                                                     40
    (265024    ,[-8, -8, 1928, 1169]              ,"fns_ccxt.py - phoenixRisen_fns (Workspace) - Visual Studio Code"),                                    41
    (461736    ,[949, -1080, 1909, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                     42
    (2034270   ,[-11, -1080, 957, -723]           ,"log_fn_addTPs.txt - phoenixRisen_fns (Workspace) - Visual Studio Code"),                              43
    (791886    ,[-32000, -32000, -31840, -31972]  ,"● UB_0547.csv - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),                    44
    (1969280   ,[-32000, -32000, -31840, -31972]  ,"ind_psar_st_adx_volBar_200.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),              45
    (67212     ,[-32000, -32000, -31840, -31972]  ,"Your Life in Weeks — Wait But Why - Brave"),                                                          46
    
now::2026-06-08 16:12:12.490471
    handle    rect                               title                                                                                                    #
--  --------  ---------------------------------  -----------------------------------------------------------------------------------------------------  ---
    (200792   ,[-8, -8, 1928, 1169]              ,"win32api.py - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                      0
    (1442620  ,[-1687, -15, 3021, 1048]          ,"PORTALUSDT.P ▲ 0.01644 +3.07% / longList"),                                                            1
    (657186   ,[-19, -1088, 1917, -22]           ,"PORTALUSDT.P ▲ 0.01644 +3.07% / notes"),                                                               2
    (855054   ,[1932, -1, 3434, 1049]            ,"jack roark - OneNote"),                                                                                3
    (196832   ,[-32000, -32000, -31840, -31972]  ,"Voice - (99+) Messages - Brave"),                                                                      4
    (67204    ,[1913, -1, 2887, 1056]            ,"highest+st--I have some pine script that creates buy signals and sell signals.... - Brave"),           5
    (1774888  ,[-32000, -32000, -31840, -31972]  ,"specialize in SHORTS - OneNote"),                                                                      6
    (67144    ,[-32000, -32000, -31840, -31972]  ,"jenni potts - playlist by Jack Roark | Spotify - Brave"),                                              7
    (201278   ,[3039, -1, 3765, 1049]            ,"ai current topics - OneNote"),                                                                         8
    (265132   ,[1923, 6, 3211, 1046]             ,"todo (m)  - OneNote"),                                                                                 9
    (661168   ,[-32000, -32000, -31840, -31972]  ,"Detailed Tracking - Brave"),                                                                          10
    (1706808  ,[-1688, 12, 8, 1048]              ,"limitTP_buyORsell.py - phoenixRisen_dash_ordersCreate (Workspace) - Visual Studio Code"),             11
    (1180380  ,[-1688, 12, 8, 1048]              ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                                  12
    (1316076  ,[1912, -9, 3848, 1057]            ,"debug_replenish.log - opaWwwroot (Workspace) - Visual Studio Code"),                                  13
    (265178   ,[-32000, -32000, -31840, -31972]  ,"websocket_entryCurrent.py - phoenixRisen_webSocket-sharedMemory (Workspace) - Visual Studio Code"),   14
    (67216    ,[3155, 136, 3762, 940]            ,"ai prompts - Google Docs - Brave"),                                                                   15
    (1970468  ,[-1271, 22, 0, 840]               ,"scan.aceopa.com/admin_replenish__FIX.cfm?thisAhole=Robert - Brave"),                                  16
    (460394   ,[1912, -9, 3848, 1057]            ,"kithcenIslandForestViewShelves.png (1408×768) - Brave"),                                              17
    (68944    ,[-32000, -32000, -31840, -31972]  ,"Nirvana - Google Chrome"),                                                                            18
    (1049396  ,[-8, -8, 1928, 1169]              ,"opaRetails_into_wof.sql - opaSQL (Workspace) - Visual Studio Code"),                                  19
    (67208    ,[-19, -1088, 1917, -22]           ,"forestwalkWalkwayLeftWoodenFloorsCeilings.jfif (1280×720) - Brave"),                                  20
    (68936    ,[-19, -1088, 1917, -22]           ,"libraryForestLivingRoomDusk_.jpg (1280×720) - Google Chrome"),                                        21
    (2034862  ,[949, -1080, 1909, -438]          ,"log_raw.txt - phoenixRisen_2g (Workspace) - Visual Studio Code"),                                     22
    (132702   ,[-11, -1080, 1909, -30]           ,"noWM_livingroomLibraryForestFireplaceLadder.jpg (1408×768) - Brave"),                                 23
    (394832   ,[-11, -1080, 1909, -30]           ,"4_ChatGPT Image Apr 18, 2026, 01_56_53 PM.png (1024×1536) - Brave"),                                  24
    (67196    ,[-11, -1080, 1909, -30]           ,"Gemini_Generated_Image_xfifw1xfifw1xfif.png (1380×752) - Brave"),                                     25
    (67220    ,[-1671, 67, -999, 580]            ,"PHEMEX_PIPPINUSDT.P, 1_f9f78 - Google Sheets - Brave"),                                               26
    (528442   ,[-8, -8, 1928, 1169]              ,"debug_replenish.log - opaWwwroot (Workspace) - Visual Studio Code"),                                  27
    (264022   ,[-1055, 20, 0, 1018]              ,"str_psar_st_adx_volBar_200 — Pine Script® Editor"),                                                   28
    (132674   ,[-1281, 72, -314, 887]            ,"sumAvgMaxMin_1777735670.2332063 - Google Sheets - Brave"),                                            29
    (68960    ,[-32000, -32000, -31840, -31972]  ,"crazypony.com — Welcome to the Stampede - Google Chrome"),                                            30
    (919294   ,[1920, -1, 2880, 1049]            ,"Vol Spike — Pine Script® Editor"),                                                                    31
    (263726   ,[1292, 6, 1911, 1056]             ,"Photo - Google Photos - Brave"),                                                                      32
    (68952    ,[-1687, 20, -833, 1047]           ,"raw.githubusercontent.com/wiki/ccxt/ccxt/exchanges/hyperliquid.md - Google Chrome"),                  33
    (1708172  ,[-1289, 358, -18, 1038]           ,"scan.aceopa.com/admin_replenish__MINE.cfm?u=123456789012 - Brave"),                                   34
    (132722   ,[-1202, 23, -76, 1028]            ,"ledger - Google Sheets - Brave"),                                                                     35
    (67224    ,[-1688, 12, 8, 1048]              ,"grouped_runs_trades_summary_20260604_090116_retry - Google Sheets - Brave"),                          36
    (67232    ,[-1345, 278, -497, 796]           ,"phemex api/ccxt api/under chart/contract history - Google Sheets - Brave"),                           37
    (67228    ,[-1439, 256, -620, 803]           ,"closedPNL_I_compact - Google Sheets - Brave"),                                                        38
    (527870   ,[-8, -8, 1928, 1169]              ,"highest.pine - gcf_folder_compare (Workspace) - Visual Studio Code"),                                 39
    (329414   ,[960, 0, 1920, 1050]              ,"highest — Pine Script® Editor"),                                                                      40
    (787890   ,[-840, 20, 0, 1040]               ,"str_st_outIn — Pine Script® Editor"),                                                                 41
    (589998   ,[-32000, -32000, -31840, -31972]  ,"strategy_pSAR — Pine Script® Editor"),                                                                42
    (460664   ,[-32000, -32000, -31840, -31972]  ,"forest living room library huge.jpg (1280×720) - Google Chrome"),                                     43
    (329336   ,[-1680, 20, 0, 1040]              ,"forestwalkWalkwayLeftWoodenFloorsCeilings.jfif (1280×720) - Brave"),                                  44
    (67200    ,[-1415, 171, -631, 572]           ,"closedPNL_I_compact - Google Sheets - Brave"),                                                        45
    (329268   ,[-1489, 33, -670, 580]            ,"wd-20-1 - Google Sheets - Brave"),                                                                    46
    
"""