print("Welocme to this METAR decryptor program a simple program which shows METAR data stats, please select your language.")
print("Witaj w programie do deszyfrowania depeszy METAR, prostym programie który podaje informacje z depeszy prosze wybierz język.")
print("1. PL")
print("2. EN")
choice = int(input())
if choice == 1:
    METAR = str(input("Wybrano język polski proszę wpisać depeszę (np. EPLB 071830Z 32003KT 9999 04000 17/14 Q1012)"))
    airport = METAR[2:4]
    dateDAY = METAR[5:7]
    dateHOUR = METAR[7:9]
    dateMINUTES = METAR[9:11]
    windDIR = METAR[13:16]
    windSPD = METAR[16:18]
    visibility = int(METAR[21:25])
    clouds = int(METAR[26:31])
    temperature = METAR[32:34]
    dew_point = METAR[35:37]
    pressure = METAR[39:43]
    if airport == 'LB':
        print(f"Lotnisko: Port Lotniczy Lublin\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'WA':
        print(f"Lotnisko: Lotnisko Chopina w Warszawie\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'KK':
        print(f"Lotnisko: Port Lotniczy Kraków Balice\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'KT':
        print(f"Lotnisko: Port Lotniczy Katwoice-Pyrzowice\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'WR':
        print(f"Lotnisko: Port Lotniczy Wrocław\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'RZ':
        print(f"Lotnisko: Port Lotniczy Jasionka (Rzeszów)\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'PO':
        print(f"Lotnisko: Port Lotniczy Poznań-Ławica\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'GD':
        print(f"Lotnisko: Port Lotniczy Gdańsk im. Lecha Wałęsy\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == "BY":
        print(f"Lotnisko: Port Lotniczy Bydgoszcz\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'ZG':
        print(f"Lotnisko: Port Lotniczy Zielona Góra-Babimost\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == 'MO':
        print(f"Lotnisko: Port Lotniczy Warszawa-Modlin\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
    if airport == "LL":
        print(f"Lotnisko: Port Lotniczy w Łodzi im. Władysława Reymonta\nDzień miesiąca: {dateDAY}\nGodzina: {dateHOUR}:{dateMINUTES} UTC\nKierunek wiatru: {windDIR}\nPrędkość wiatru: {windSPD}")
        if visibility >= 9999:
            print("Widzialność: 9999 metrów lub większa")
        else:
            print(f"Widzialność: {visibility}")
        print(f"Chmury na wysokości: {clouds} metrów\nTemperatura powietrza: {temperature} stopni Celsjusza\nPunkt rosy: {dew_point} stopni\nCiśnienie: {pressure}QNH")
