# This file is executed on every boot (including wake-boot from deepsleep)
#import esp
#esp.osdebug(None)
#import webrepl
#webrepl.start()


import network

wifi = network.WLAN(network.STA_IF)
wifi.active(True)
wifi.connect("wifiName", "wifiPass")