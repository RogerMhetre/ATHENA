"""
athena_theme.py  -  shared bright look for every PROJECT ATHENA mission.
Keep this file in the SAME folder as the mission files (they all do:  from athena_theme import *).

  PALETTE : colour constants (BG, CYAN, BLUE, GREEN, RED, AMBER ...)
  FONTS   : Poppins is embedded (SIL Open Font License) - nothing to install
  SCENES  : build_room_bright() / build_cafe_bright()
  TkLike  : small drawing toolkit used by the Pretexting and Biometrics missions
"""

# =====================================================================================================
#  SHARED THEME  -  one bright, stylish "ATHENA" look used by every mission
#  (cream paper background, white cards with soft shadows, teal / indigo / marigold accents,
#   Poppins / Nunito style fonts when installed, and subtle cyber-security circuit motifs)
# =====================================================================================================
import array
import math
import random
import sys

import pygame

W, H, FPS = 1280, 720, 60            # internal resolution (window scales to fit)

# ---- palette ---------------------------------------------------------------------------------------
BG = (251, 245, 235)                 # warm cream paper
PANEL = (255, 255, 255)              # cards
INK = (31, 36, 68)                   # main text (deep indigo-navy)
CYAN = (0, 150, 170)                 # primary accent: cyber teal
BLUE = (64, 96, 224)                 # indigo
GREEN = (16, 148, 92)                # success emerald
RED = (222, 58, 84)                  # alert rose-red
AMBER = (236, 146, 22)               # marigold
WHITE = INK                          # legacy name: "main text colour" (now dark ink on light cards)
GREY = (104, 112, 140)               # muted text
NAVY = INK
VIOLET = (126, 94, 226)
SKY = (56, 150, 230)
MAROON = (150, 38, 62)               # warm Indian-textile accent
SOFT = (226, 216, 200)               # hairlines
SCAN_TIME = 2.2                      # seconds a scan takes


class BackToHub(Exception):
    """Raised by a mission to return to the mission hub."""


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(x + (y - x) * t) for x, y in zip(a, b))


# ------------------------------------------------------------------------------------------- fonts
# POPPINS (SIL Open Font License 1.1, (c) The Poppins Project Authors) is embedded below in a small
# Latin-only subset, so the game looks the same on every computer - nothing to install.
# Mono text uses a system monospace font; if the embedded font ever fails to load, a clean system
# sans-serif is used instead.
import base64
import io
import zlib

_FONT_B64 = {
    "regular": (
        "eNqVOwlYW1W655wAYS2EEELZQ4CwB7JCCBBIIAmENewJ+w6FQks322IX7Wir1uVpdWoX61a14zI6Ou04altHnWdHHbXWpW6j"
        "rfMct3Fca3N5/7k3CYF25n0v9OTe+9+z/Offzr+kCCOEQtEWxEMGc0O93bTWtgahogiAJpvtLRVJFtkEPOfDc369Xa7omN2c"
        "hpDmGnjuHZjsmx7cOXAdPP8dnleMrNgwXPTAU3+C+1PQfXB0qG8w9s+pfQgpvgGYZhQAoWvIX+B2EJ5TRydn1z8bLXsKIWUG"
        "Qjz9ipUDfX0FU4EIFTQghA9O9q2fRufwMnim6ydP9U0OSVOLlAhpm+H9r6dXrp6d/z1SIFRI509GBLXPX0Cvk6Owm3CEhDwp"
        "LzJdrdIoFdGiqADpyRBbSFxqauxyqXQ5OcqE4u9c5amxsam0wVgpacGIFw9j+TCWL5UpoW0IKQt9Hxov/kX4QC8JYCogn6I4"
        "lAQ48JUiKV+qZZtayTYln20iqZSvJGvSd+7Nbst+Hdq+h9P3HnHf7/rX6+mv41NPNLwEnwbPBVbWzz9AwnlRKBVl032lBgTw"
        "RVJ1erpMGR0tVucR2IxWrRTBgxSAokQiQgAPCBBFatQqAJDw/K5yjWMV7vPTKoxNupluTctoYJ+/KrvCXsTs1BWqSj8o0Wt3"
        "t+n8GhsDh+qySgMvCFJthsbxALud32OTFgV9J5DayrFIJfjMv0jJVFbkFagjvkDIH2XNf0dOkT+hEKBtHJIh4EOkh7Qp6eo0"
        "LMV+AaKoaKWC4iL1fafxgWc1GQxNtBELM9GJb2W2yWQpKRkZKV8CsLERXqyEBwogs42NpsrGxsqdripyLFeel5dfkJsnZyoA"
        "ZGpqrOyS5+XK5QBBwJc0wO498iLKQAUISWQBdF3Key37TXGJ5ks16dIUiopYrAUeBfDFqRqtjMWNDDqUs1bLyhJ7Y3J8brNW"
        "05BBHDg/PaNAInst0tTfJBDvY2bbZH/Z0mJyqpWqXoN1ZXK6IT3HnJFVk5cpz5UmFmb+NX7VDYmSfRVZOa8UjBfXIUxlCm1k"
        "ZYqVqI2hZWFUkuDNivkqfC/vPiqn0cDWSK1SFEBEUZFikfTMxMxYz/TMxEiPE6ccPoKz+4LGmHcO7GXOjwfBSAmM7ORGitWa"
        "SLWKyNTK6EhRFOHnj0zMTPeMzUz0Hgsax7F7D2DZWFAfc/rIYeaDbhBXVIJH8WHyARLAg5gv5svEUi1fppVpxSDteHvqruvS"
        "N0TUhG+Q7dqVtinCJiD7y3VFxvY9ezpMukJjx+23wxxtaCVpIZMgBwhLQTpB6EEklaTldMubb7acxua336595x14Oc/Mz6CH"
        "0BzdvZYnFT40XWKdY/6Fw9D8PNJhC/4zvhU498pXFLMc0Nz70Fo6a7SPzja49TXAq6jQVz3fiu/iPUznxSB1+C7mq04s4D38"
        "y2G/dioLpfClhl2GgJwuktHUdCoAlOFUGjXq0unrdk1P77puGu8Tm40ms1hsNhnNYpJw/PiRR06ceKRtQ3X1hrbOK6qrr+iE"
        "ddPByvyNvAG6gIRqpUAqSH/aSbbYXblkC7xVokASRT5CMQiVEirpKQEgce7VA/gSkUT92xsHyqpMNbx2vy1DIxsG5vpxO5P0"
        "yPbdleU1LebpK1YN2vetq7eV0z0WzP9CIsjHYAe4HdBJ+CL2QrdCDYJboYD+Go1nPeOWYdOA0lxUblONWsevCWznN1dVWQeH"
        "xDHO7kpDqY3fQTaMFjSrSzvD/CO6bUUO1cphvc2qq6mw4eJStcGgAfqBNSbt5BQKRmHAOTVWCsCcAaeFWJKBeyYHBzv9KBvv"
        "qsTnmdT6u+7Cp5jtFGfrPEOKyJtgiRGWiDQetJfgS9EUSEgIc5e4U2UfzdWsbBrbtqwjrNlQ39BQp66PbMWPk6s+Tc6snCyx"
        "rKpY0Vlk6Kmra1Hm4NsBN7pGKfkbUBnOIQSTib0kZjU+QqIA47iMLBgc/IfVHe1YPFExslE9YRuZzcOofzq4+XGbvL2pyt5Q"
        "S267dp+qeMuMaYXBeWgdXjneeKvUrLT1tFXXddBdgcXHv5C/ogBO2iRqCf6F+dyJY5k5/C65zjVLttch1nZ/QfQgdR7b6LU7"
        "lHPRCxiCTUp12yGKYYCPbdyp10zYbBPaUk2p1bDGZlttsJTi8IaqygZ7hdH+UbejtrbTWYNvaNZr2pTKNo2uTSTsMZb3qdV9"
        "5cbeyLcrKkoLTZWFJysrDXV1BqOZpdc8UYEcxVLp1dCFFmzjAt1kXhGiyPzRWmqvJ6J+vXFMv2nVdTO5E13DqwKbX2tttlXZ"
        "m+quLd3261yldrxmYvuTT8zd0zrVcrPdXONst1jbqWazmkxSUAq1UHCWwjc+AnAxWIPniRSoE45i8G8At7DllL7N6Br8e2Kn"
        "WpUmA7MsxpX//Ofqb7+95vy5c+eh1xA6SyYJ4s5lDFrkD41Mun4igdBQbe2Z2lo6TzfMc5KbR6gUw4ncDZOs/pbYz50/z50Q"
        "F/BZcgKJkRTwYk0CPeQ9QimSUnYRH9uD+6/YtpJX75cwMG0pKTW3agbKOzzuw4np7rGhnv16u77KqNM7FK5CH0/CMl/EO0K2"
        "okJURVfyEpn95qRCrFXygNasFVJxRikAmKMVe3gDqCy8ogfUo/e0qwYqFBq/pB61ra1s2twjCalX8NQZxYn7dq97dgU+eEO3"
        "JbRjYuLujm2f3VhpyylS5VszYJqtzXsG6m/qVGRnK7rqa7bVW0qZD4URetvqwu03rn5pw1W7U0rTGvcMXv8/O1zPqh0aVXlR"
        "l0JNTSiVfLKV/A7oHgy8kfClQqVQKuPx8P8wrxX2Xhz7pbdpbm7vXvI7V8053MscpDwCVoC8HYUTJpajM7d7icCjCWkesxXJ"
        "XURK/FpZmmakirl4wTyoMGoZ5g5DVVXFnnO2BuP+u3CfojpL3VJAjsobFKWNkWl6tVrvet9QpDP+QLmePX+B/DdwNYHaSco5"
        "6hn5GHmt0i3u2c4DfaselE0mTNqssxUVs1Yb3MoeXNV3wIlP3u2cGiozmTY32zebjGWDk45Dw7B/upfbYS/BSLiwE6lA6cZc"
        "oMS339/Rcf+qd9751Q27d8zNkaMt+ycm9tnJUdfNu7duu9l1lmJIhfN5coyebEIRNaRwEggkosMMg+OZa/E6svJ/ar6pIcdq"
        "3H3PwIpBrKTT3nDK4DPMX3/4wUGOVv+jmnkB3nK7/pAcZ23T4u2CeRItI14hAnqQroQpq3WN0bjGOnxVCPM5XhfovM3Zd7Cr"
        "62Dfyodk+OsSo3FzU9Mm4xWj1VWtu+2w9+G7HVODbtzJMKxIz3rARAJNCd9k2MHsczjwAOzUjPXM8+BOv4IV7hHoMOuBIyH0"
        "PuygXVicM+d/xkfgjtoDAXceuw8FAT4y3tY+7sBKpVIB/V2tI2MOpaFETnhuHEpZLiAJZhHASozxi8zHgEHyauZ5XIZLmROA"
        "wh+xkbmbucdNxzthDNgCcKxA+A5/xzzmqK4GEPeWF0GegLiH3RWECXRajHkRjvOGzxz9GPqQJ1w24ue6SPxdv8D980TvoccM"
        "8BL4I5GyyGCBksw4mJsBlykHyXadJsdcb5EskJ7s+Z/JZ8CjcBop+KX7HgcBUtZDWGAczmDZ0X/Q6TzYT3k1W109SznGd9xN"
        "ueE4NDJyyFFvmrM3b2bFdM7kls8kljKRQHUqmlKqZqIAkE8qniRp3RU7HB+v3Xiv5b927MC3rWbeJ0dXdV5ZUbJ1HrEYbiLf"
        "AoZCqqn+sgAfqWFVVYzcfpIHVbJpl1Ld50G1vfZR122Aoxffq3Yt86I7eDDvEXzDnMmLshvfTMB3GdhgJOG50WWXEmKPWcBP"
        "3zfl+Lh+UmO3P8JcuaO62lqzAycwn5CjGmexZSqSOYuHrSWlJuBGEVA4EnQ/h/qMPi5GuoyNlHysASWyGKIlSvpzk6W4z99s"
        "Kq/JqSistBfrxkz9mwMH/atLiizZZUWVcLiOW/gFbUUFxnJlhiI2PDK1tryoPb+/MaOkWJ2evzxCmFZboewsBAxSQCguwI7Y"
        "k4nuR6rGF55xPAu66rqJrKymMlMDWLZDHyHVCO6oBxn2eAOC+xyNDQ5H1brq6nWVIMPmrs7OLnyUsbSt0+nWteHfwwzRQLfr"
        "YQa3B6IUCsn1zM9jzM99773HqZfrfsL6KuL5ed5R6EklG8Sax+dBZ/jHO/rfw4cOD53su/3w8ME72DEFrlcxyOpjpN71OKmF"
        "sbmwSrlb14UwVipkB+Pxt0buPzB0+q3hwweHsZO5B0cw32An7mK+xjSMoPsCb/soCqRrUnWi+Kk/cXw6dATUnaljfsZ8/Fvm"
        "AO6jvfPg6yvOwmmpS0z9KdGvcTNjwE3Mb/Gx+noLSam3QM+rIc4pgjjHTVtqC3FRT88TvPtqLmptfr10tu3zrSSaiwT8qVV4"
        "mnmxExc96Nf+y2F4OwUzpHAz+Eupw65W4pQnYIpjNt6fa+j4NPQAaYQTDiirZU833vbuf7R80fPkAyTU9R2+k/YZm99BNs+/"
        "y65BPY/Nri/Sm2kCAgmAbud5y1hbJ5Kpz58mN5lW1XOa9SNpI7mglynec4lFwM31pYFItmmd1TIe63TGTZita034NUWLUtms"
        "UDQrlS0KPHplVal80HV2OL/Mss1e4izId5aWdRUUdLGndC2stYF86lnL1+mmZBP4LVnr+RWV1WtNsKB5Ig6s1iwsRVdrUdCl"
        "vi6turLZvs1Smj9EPmXeXeHML+gqKaVrlXGn7Y9ECfuKW3Laci7swllr2lA3tF3Uv6xRX9fbW6dvCO+PvmqgboOJbqW/TaGb"
        "6B9YUahqHqra0uql1qeLqCX4z9SqNkwlALXGzdZ1l6FWcT5OccWPFFxCLm6tcthBDI1SEF+y2EnwGL88QsMUCSnnMdX+Q5bi"
        "+gjYQH/dxirTxoa69eXdefX5lX183InDEhod2rz6gaqtLS1bKk3rasw1snYa+YOFwznkIhtpc4ZBST1LEdAKPJ6c1Q6zuWdM"
        "X7Aav8PI8Ds1MmeLTa6RsbLDfMvKThKSU6+Dys3iGErtg2z0EtLgtROxTsO6+hU3hnWGd1fU9HAkAm6f8iUSyaUC9VrNmorh"
        "dkVJd8vqfAOQqvnKqrO+1OLOu0LgTBTn/8A+OF+ZPYZhebx3sKizyWxpcTjieopJnnrcBqewpqmts5X5KwjQt1l5XDyOfk9+"
        "ZjNHyDcjJ4Z5+t0udY6DbPb40B2uswQifTJ/jrmI/sCOFC8eKYQGJGVt6aBUGhsLLbfarE5PT/KZxxVqNdUmppI7PH7YL7AX"
        "6kdwmqGlfsSVZxyON64EZ4z37beAce2/mK+ZLxc8mU99PJlPXfHwzPkPz5A8j3/rS5UF8nDxL41OecmDus7GSnMz+wWUcmgr"
        "x2PF4+U+9HK0Mq97riS1PjuvVK8zIC8H8jgP9NIV8NObPPTvgm4bVvmQP7WOpT6V+BaQJ9YPif7PfsjXm83Wubq6OWvNlrqC"
        "VrWquUBhVxQ0FQSBfDdvrazc0tKytaohz1lR4czNdVYYnbmsBWIuggXKvZwFYvFcaoFOTrhlsmoi/hIL9FUZZ4HK5MweXsbQ"
        "5CILRLXj4mUtq+A/2ArzxHKnM3aFxXI5y1qWN3jxbTyWZ1hqKziJ6QDah7C7EklTOLI/12GIuQPwvqDqvo95i6SyJ698/kfw"
        "3HNpvmaRL/LvXBExJdBrgzpet19loUpvMJbUahXOYse0n4NXpi7QSdXy4mo1VjiKg7JrFZmqPGmqVBAhKVdnVWU6G7JVWSlx"
        "UlFYRFKpIteSCevHAhI15GGvl0HRBe/CnZwTPZ2SZWyy2cxmx26wOH/MkNRWNWBjzc6dNOqwzP8EVj2VajlesLrUSeG8FaJ0"
        "xHYVGoaLQdSszSTVdbYxSw6ii8uZlxtB1nAupQD4HCQVZoGzNE2oBO9DiZc/2Hdm/Ex/M36NVWi2D08Gdx7/ROrxT2QPdV91"
        "VfeRrrlruq7eRFfAjzO1JJVR4VOMEv+Fzh8GX6AblBsSGZ96JzSIFuKJbZt7HntsZNumnkcfO3UKR+Col19m/sn8g8WJYUga"
        "jOGznhPr0JA05snuFe8PHXmQpF58FweSRMaEn6bxCfTZD30XeSY34TBmFw5mfsIzNTU1eHd1NesRVOKd4FeAfRYCj2WsXaIE"
        "Z3PLC5k6Phe6c6xQaWnXseHg4EaTLlOWHoiD1VqtOhgHpssydabG4OBhfIewNd3Zn2Ox1UszElrCe3PU5lASalHn9Ia3JGRI"
        "622WnH5neqsQcBicvw09y4uj1kkMQvmswzHOuxrgJsBtiMMNiaJYZNyGEmSRTT6p01lkPLlDBYsodBWh+f+EW9lS1CyAmvkS"
        "1MysV/Uj/hveydpsKvieM5YahHQuAVi2Oi47LiZJEJvmZ1q+JjYjISZRGJvuZ8Q7hZHhy6SJN0dGhodLExFb01mDXicq9+nh"
        "SeUCxfngrz0CJwe19Vm2kH6i8tj9lxkqYKh8/n6SQwao3Utlz3iumLKoiOJ2XvCVtSEtQTNtmhXr16/QtM0EtYTaSmw9PbYG"
        "bUF1P7+7O+j6iYnrg5xOfr81v7CvtbWXzVkzREJepZm1NJFERkkqA4ouhN7e+cUgA5TORMJURGRlBs04wpZpBwzDU37NxFim"
        "sy5bduLhIHO1TSVvLYtNNUjL0g09qrWdxRZTlaQ4w5Aa21MLlChDD+J3SDWbYQTfRcynIZuML9NShsq0YjavJOZzAaB3Z88k"
        "F2fq5Tp9dnFWcWJySVZJdnFxTkmmXnKtvjg7q6gwG5fkFWfpExPgfZ6+NFefVZKQUJKlzylbW6bVGsoKC6ktXA6sKAa/PQYI"
        "qxTx+SIuJUzti0ymVnKhwp5rfxP30kuOl16KP3LtvcMPPTSMr6wgKplx3z6jTEUqsI45iHspTxekl9bawHwLQYYHHfTDi2N2"
        "uL7HG6FX3ryeCMhLSI3KgYOXppKpNC0q8fiaWC6uTF/IOovwsSKw6841xOFXXKQpTjAZhgfMRiUAy5yzxMEDoB6AQ4NVpotN"
        "lcb6JpOp3mKQZ1uy2upyC7Ozl6dJRCnNVYVtwuVlFNpel1OUnRmbliKSALRVtKrCmK8wVOQD5mIyhaXkzKV+i8LnXpOUFC1K"
        "ShJdl5gYHQ33ZIq7Rid6rkCfgvkL5DPyHHt663yzidye2UT3QpDufdRKPVoCVAGJlOJv97e17R8a3t/evn+4a2d19c4u57XV"
        "1dc6Swd0ugF9zVRUc6JDb7PpcwxhzcIpG3nOcdfIyF0O7juj/oburt0NDbu7um+otxeOVVWNFTWa7K31Da3ZGeY6mivEDnwL"
        "+ROcy4mXjXh80v8iSY5NLjcKLJYIY15+bU6NQZ5vMOTLDaSqKTctsYQ5pE9Ik9vVOpOxqMhYUQSz56L1eC9+C/lT669ls8RK"
        "9vv63t6OgQFHT0/nwMD6R9wfxFrzs6QbP0ozQBA9qiFu63Yw6fjRN6+zLKo+LQOa+iEVzsR/JifYymYmrbwupXOkj0ZpAqjq"
        "UemnjOR7ExdFTpXKqSum38WWjg6Lta3N2rk8urAsX6DqTclclxkSHh6SSU6ou3S6brW6W6frUjO7nVark7anJHw7bmg4k5q0"
        "PDQkJISLL7fiGaApj8t74xnmIPmTiWZ+4oHam8kf4ByNWahwuUtcC6WF+IG6uv68RmVdH44pzs0pLsrN1RNHb2+9uiGnr6Go"
        "vLyouMygoyu1o7XgI06zuTnQbAlotcdzwNveYHinT59ueQNveLK29snaBx+k2YJE3Isl5AXWHkB/7UIJylOP4fOxhJmflEgT"
        "xDFxPCsxFRdV5hTU473Fqva4goS4xLgYud6Ql16cSjMpYthRFsyXubAfd7nrkmrXQhkp2aortKXEx6fVluitfhY/SVy8RBqf"
        "nZmQkhwfm+RfSXZr9dmJGYEkODsxs7BQGRcbHxMTnx8bI06IiVoawfPV2vOnT5NnV5k2U98P/MxC8AZEPj4R6816naJCR2xP"
        "SYZR1NnZYjbbqc8yqNEmSpgXeBnMm21OcIvkMA+cPSSAPEHlTMLGgQK3XipJQGNtY8ia9RtmL5BJ1y04cbqzcxXIphyL0QP4"
        "FrZywsMJFEuIghh4jnSL5QIR4Eb0+yqTZnWfJClJoigpUuXLC4ujYsRRG9gq4nIwt3vAengrlsvnLOSaQjDDGazOdrI6G74Q"
        "zy9Iva8gSfJbVOrm/AL4tufjjPI8eVmpPK+C6mtuk0Ztz8tr0ugqKop15ay2KkBbD3q0VSijxZg09vvWgQ7QVyzuZy8yj7r6"
        "0ROUOFk8g8ALFXuwpb8pEHLHjBZkUcZXps9Z8MPMzla89nC+5an9fflrV650b0hBfyXg2lVZmfXtl9QG8FDq/DxZ7Z4VogUh"
        "mwOiGTThv5PYTg3MfzdzSxueOnUZ2eVW6mQX2nIZMYadQExIHmTlOBcVouL/jzRfutuc/0u+K5iNLfiqPXJKCjklxX8S+LbF"
        "BKLn6yA+R3KAS96KGCebXBVMqxQviICSygUedAfrhy6pjJEcb9BduKQ2BjLNVpJ4BxCtCtKaYDn6C7rpMvDZRfCtXvhx9KQP"
        "vMMLP4l+4wMf9cJH0e984Ce88BPobXQT7JzGIUAMkPxIzuKxVRm1hC/FEhEW8EjOxYs4ltnFfN82gHfhR5hdn5BVX1d9b9m7"
        "lxyzMNP4FmaSzYeBlaDVJ/mCh6lZqqFLA0B3xv+NyYTJ1D1DxQva67ileWmNymosc64IVGOvWk8GdO3rH/YtV8Eu2QoTS8V0"
        "N3WvYHe/FD67CL7VCz+OBnzgo174KOpn4eCjobPsPFnc/PM/XBY+y8Hnv4F5/Nn5Ofjx+Q9Z+Pc0CmPn5+Cj8x+w3AhidYbW"
        "BeJ862xUXZXeKqGIVgofpPW2mXfa2t7ZccMNO+aee85bc8MFzVjluv6Wbdtu/rz5H4jbDZlhZUXulpWnWazZugyLdT63G8y/"
        "LHx2EXyrF34cfeMD7/DCT6K/+8BHvfBR9DXsEqMRdBuJIxZqE9Nk3I9uwFkX448PHNAfuFO3b59+3/7b2Ptien+AWjApzPU1"
        "OQ7edwrNLOCFxApf6uP2apVwfnKylSrDnDtIbsjOcx7sL5vJLavuy5J3Hexjb113aPFKU1/1rJEQDXOjqc+6xkga5ZstI4cc"
        "slTTeP4m8/Dd9I7RWvCNRSBjE1Zmusg0Z6c0ZWsZLI00i/R4KXx2EXyrF+7RYw4+6oV79JWtJbDz6NzzHGQlhKt0HQO9FXGV"
        "LrYg4Kl1pS8Uuxw71m68z2qt2bED+6++mRy7aVXntsqS0irmAnBAP/8DWcnjeX+5xprlAC5ov8Q2u2ML9ylBMz/6dbOVA8r8"
        "rLiYvHJrxVBH2xTfyStWyBU52sbK9LQUSaV+t4PcsCbPlpNvlIoTIqKTo2NqwRXsbS7QZclScyLj9HlSlSQpJz5XeaPrXVLA"
        "SsuPpA08kBRUgSjHy9ErCF0GPusLJ9944cfRUz7wl7zwk+gRH/gZL3wUOLAwf4EXfgK9w14B7pdEckFDFewbviSRLGTIZSKp"
        "elGqHHx80aKUuZ9PuZDaOb8kP6bEX9OQY2he1h+9pcc4k1CfuKLSus5Uud5mHJPYzDttawzd8sYCyxgfj7keb1F4M3Q4dHlh"
        "fQZNr5eqx8eUZVyKukg9NDRVuc5SXpvprP8KIrpST9bOY5FphSL3/2GR2TB5VUN4f9Sadh97XDlevLiOYSpU1Q3wFQvWeIJv"
        "3VjfslDScNO1nOVblZufv/XS2xc+6wtn+Vnl5udeH/gZL3wU3cHCOZtL53kO0Ui6/IfLQWcplLPD7Nwc9PiHyGOF2Zk56OgH"
        "nopVM/kMxdNqKloU+yjEYG7UWqobYq2IT5ZwmDRbrmys31xZdYVtXWly5bbu5MyujIDt3c4WpQLYaC/Ib1LgX54bu6navL3F"
        "fmWVs6c2R5GcJJEG5CiTXY/md5eXd8vljvKKngK31S5k5bjeLcf7vfRo4YkA3uC2PE8j/mXgs75w8qMXfhzd6wN/1Qs/ifb5"
        "wD/wwkfRPfDNQ3XIQWzkKvevXhHyrV6Ax+Ab22O12ztyMeQzzw+FAj1u0eraWuaFhV8x8lA6rOgASRWjZDb36LHtvqb98pY9"
        "Mllas6Wurzqr3JIstc7VDVVnlzO5UhycX6WwK/C0lPlBXlHQqsZvpvXrWrZWgQalDxQ3b60symcOqXFqZq6zoraAOZue56yg"
        "tGXzv6z0tLpl9ml0OfisL5yVq1a3zN7rAz/jhVMaUjibhWXn6XTPcytaqBt8+u/qBpdULk9MWLi6gWX80srl3yu5uoFZx1zF"
        "+ztzqtuncODBgcWtk5P6zQs1nlSfGk+qO1MtIC04Hfboz0WGYtGdu3btJA+2WOx2Cx0fTnrQObCfXIZnIdki8qmHqs+V5OWW"
        "lubmlaiTxOIk2sjtRTq5XFeUH5uUtHx5cvJyLgrtwmaQ+eVuKoh9i5KejGmMOkMYJ1wWHSaI4akCNBnChMgIYZhAzFOTmzVh"
        "ocEh0SKFJiwsODg6ms5pwxbSiW/15A5Ip+tbfGttLfeGl7nwhpfpkrrfxEDMdtT92x2pVjk33FuO3/qEzpYMb55zv1HypY6h"
        "XgM5+gmlA4zBDvYNnxsldo8c4UZ/wvaC8bjf2wtm0LpneX+otxxm+oRdxY7ewFb8EvWQND569WuzWamyWFRvwMVsVinN7l8Z"
        "kgS0FiKXcPQH+ktQFI7XsZylvzqkv2ZYj86zMag7X8RlitZ78kMQo6J/cO+FvrGpzP0eqITfW6ASfo+ZcVMJoVdBfkNh7QD2"
        "aeHDg9W5TyIqQL3oYeSCWVrwKnwj/i1+EZ/G7+N/ER6Rk1IyRO4mz5J/8rJ4pbxreSd4r/De5X3OY/yW+Rn97vc77vezv8y/"
        "2r/Xf9b/sP9x/1f8Pw/wCxAG5AdUBawL2BPwasCP/EJ+NX+Cv4W/n3+M/1f+ef5PgfzAmMCsQG2gKfCKwEcD3wsSBFUG9Qcd"
        "Dno56O/By4LTg5XBY8E7g/8Q/M8QWUhJyOaQvSHPhLwW8lVoYGhiqDJ0TejW0JOhn4d+HsYP04atDPtN2Jthny0zLRtb9sdl"
        "X4T7h0eFx4ePhM+G3xn+u/D3I2Ii0iKsEf0RExHXROyJOBlxVsAXlAv2CE4J3hZ8KvhGcDEyMDIqsjByY+SvIm+JPBD5UORT"
        "kScjX418TxggjBQmCrOEGmGFsE44KnxU+LTwJeGbwo+EX0SFR3VEDUXNRG2Oujbq1qi7RFhULqoVdYiGRDOiTaJfiW4W7RN9"
        "LPpS9HO0f7QgOiE6M7o1em/0/dGPRz8b/XL0GXGYOEacJlaLHeKrxTeLD4iPiI+KT4k/FH8f4x8jikmLUbAc88MB1/7X+md6"
        "wvXfIx6P/t8V9PY9DzxDr+9Fa065vnQ9H8z3y2TPATdH8XfQaFIuC7XjVCTlWZCETCE9nDBZ5BOUhg4gKX4BrYAmwedRCXkI"
        "taEX5hkiA0/2dZSDzyI1mUWl2IDSSRlSklpUQNagDIBZyUZoKTDfOphvLbKi09A/EIlJNmomb6AhEoe6SShK432PLOQQ9BtC"
        "tTw/lE1OoloCNgz/BM/B8PwE2LMfABaJMkkbwB8FeBc8PwvXSHhvhGsUXHsBVoOKQH9SyN2ohtyDonmvwXqTKBfiEyHA8/D9"
        "6GpyM9oO1ynAM428j8YwtVT3wPh7YHwPe80mK1A2tsJYer+FXb8U/TR/jvA4XPwCoO8WtnHjoB9eA9dgJMcrUCzALaQAhfJU"
        "KBR/iMKIEq4vokz8CqwnRYNwNRE+SvPQntyBymHNHLIclRE7Wk77AD3zsA6JeTGoAJ8A+v8F9rETaAC0xy6kwtuRAP8axZOH"
        "gXfVKBHbwGb/CHu5GvBoRknoTcAlAgnQ8zDfE+x4BeCVDrRJJX9CUlg/j6X7ZRrvKsCd8gJzvPA02Dufa+CF/TD/PTmNgjx8"
        "WNrIdjQCVynLC99GeQE8Iw+AXNzjpveS5meFaw/HB992yfpzHH9YPixtN6E6dr+UF74NeMHyDK6Ul1gLNPoX2NkOoN29yMZb"
        "g2zoPRQDLRlvgpNgE1zvRHZSCfIbg3KhKYAHNqpzfrHMITQY9KXry5+ngvlL7Ca1qH48O76RWmOyk7QDpIa74m6kwBbaxd/X"
        "zvp8rM1V9eDJJifruDX8VpLV7AmA2Hr0MfZ/hvmxJwM3Mgrx2LdRAKUrRaII1nLPofnkqOTlyQnJKcnpyTo4Y+jIg8nC5Jjk"
        "eBZWBN7zx/PPffTYRw9/dOSjwx/d+9Etl+yE+/DBy4BV/ILg/hC7Lr3HaBk8cfe08vCo+56H9OgZ970fnB0X3Pf+KBhoyN0H"
        "gNymICNaiabRBrQKjaER8K9mAUMFymdbMmoGyBBcG9he09BnCq1mn1cBZBzeDbAjytEauI4CbBX7PoOdaRZGrAZrJYe/ERhL"
        "e6xB/SgPRq1EkwClsGG4XwPzDsLYDQBbvFbmkucmWHME+q9AfdDfChhWgV9ffBkcF/ekPVSwcj78qQCHwv+j/0Lfxf1yl/Tz"
        "ys7879gqz6Ufys9giIISETZV2ZpRICs7iJWGhfc5sB6PfR81OLRWgRLhuw/GLO4Ln/8FMRwt8w=="
    ),
    "medium": (
        "eNqNOwlgk0XWM5O06Ulp0zQtPdO0TY+kTZMmaZr0SO/7Su+79KAtbWnTg3PLIYsiIiq6IuqqwOKJuu7vgrK6IrIiouKxrvyu"
        "LrsieOC9rgvar/+b+ZI0Laz/Buc73jfz5s17b94xryKMEPJBm5AA5RRVV1nzp8unEEr/GqBRRdb63MhixUqEjEvhXV1lTdE0"
        "n51RI6TfAO9dPSPdY7039twE73+F9+EVw2v7r9+YNAPPp6F700Bfd++yh2JWIKQ5DzD9AAB86si98NgE7zEDI5NrTjcpLiGk"
        "DUNIYB5e1dPdfvfQIEKp+Qjh+0e614yhj7EHvMdQeka7R/qiMg3bEDIUw/dtY6smJueOIA3Qe4Z+RwQ1zV1Gn5LDsBo/hMQC"
        "uSAgTpem12qCJIHu8v/17fSVJSZGRiQmRpDDXCj+eDY3MTIykTYYG02qcZQgHMaKYKxIrtBC2+5T6ctBE4S/Bj/oFQmUKsl5"
        "FEqfsEgrkYvkBtZ0Wta0ItYkMrlIS26L3XpX/Ej8S9DufjJ27xOKEcVL0H7JXX4p9iV86lDvM/DrPdT7e/j1HgLUyDz3MIkS"
        "LEUxKImuLMbdXSSR6+LidNqgIKkumcByDDqtBF7kcXEKSQSRIIC7u0sC9Lo0AJCo1E6LpWNynUCZkFdnmuywNK0UrRMkyvPq"
        "MrhbUlVJ2lc1qarbm8zuNTWevbWwyL/6y8tzrSOeNTUendbIVM/3lsrLcrFv8pJTbmlKrscYH69a8ipyQ4lz35GvyQnkDbwN"
        "BvqUCAU4WBsdp4vFciyUBGo1QIccuXzQUyDAEuvz8uppI8u58TG8i1uRHSHLRnP1ebn19bl59U3Z2dnEZrWWlNTVleyaLSZH"
        "0hubklSNXLMd1kh/CGQgB0ouk5dRHEpGSKZwp9NQORvYlU4dJJLr4+TR7pLAIKkUxCGSxhgU9E1Lehs00yWltqzamvDglKYM"
        "kzVBaMNxMllCpOJI0fqWkIe5LcVHpsvNDZrUtO6c4nGZPDM2uThRVamOTVCEheoSD0/tTXioruKZlE5tAagA1Ru0nekN05rt"
        "dm2BLxvmCvGbgoNUF4NAcAEGrcSdSAIDpBL5x4Pjo9MTk8Mrpttw9MFHcPJy7yHuvXvv5C4MecPIUBg5xo+U6vQBujSiAAUI"
        "kAQSUcqK4cmJ6dHxweXPeg/hZXfei+OHvJdzbz1ykPuwg9KTjQfw0+Qc8ocXqUgqUkjlBpHCoDBIQdj4BtX27ck2SZvYpr7h"
        "huSpwPYg8mC1VlvbcuutbfXa1NqW224DHP1oiPSSAZA1wnLQP1BsUDpg3qmhU/AfNr7xRtcbb9DZ3Oam0Em0na7eIJCLT64t"
        "LdrOXcKBaG4ONeIM/C3eCxJ7HdG+atidx9AOijXIZV+22PekyLkZoW/mXA1+TvAkxYtBs/Bz3Ndj2E/w5I8PCDupDpgRIfnk"
        "AuAKXaiHMXFU8FTWQaCLep15ateuKdrwHklOdnaOJNCSnW0JJPLjxw89ceLEEzVjRUVjNXW2wkJbHcyrAkpnyVnQdyTWaf3l"
        "/qozE2R8YFZBxuGrBnmREPIJWgarzQKR0qlA1ezTu4tEMolMt75rVakx02Qho4Lr+kbWl/RVqnAmt+xu68rJDHN+WbZt7Zre"
        "4l8OFsR3Wnmu/ESCyGew3/l1UEwiCbvRBSm0bCF0LpCCXu+YNOe6/sL+tNxkU65+qHR4h9uosDQ7M7e5bVloTX2WMT3LfRXZ"
        "MqBp0Gc1+QkDOktNbbpVA7q8PF2hqQOnpauNRmrzYP+QPnIGeSFfWJEOa/3BoIG8xQJtMq6+sb19zO3SpT0N+B9cUs+ePfgl"
        "7j5KcSmMyifvg8VFWCbRO4heRC0l0l9GArjfSqwpdYMq43jtyFbfVd7lxqKi4sLUPL9hfISsfjksrng0s3Qid7g5xdBQVFyR"
        "moh/A5Txc3wOnI4DiTBsCyaK0y2VacAIMknbZ8TPZKRVVZJlvRm5fUbDcPmKqRRMeie8Bn9fX1WUXVJUQDqS196kVBuHywpH"
        "s1sPbsCjw1WHSgoKaiot+TV0ZfEwqxd5F7nzWifTyYgX99kEDuFuxv8gm2c3kqluaqUz574kuaB9lDqw0gEOs0NF50IimKQY"
        "uxmiJLrSWqUfrqwY0RtTjLm502VlU7m56di7MNNcWGI0lp6wVhfkV9Xk4t+O6Vt0uhZ9er1U0plj6dXre8G4S143m42a7BzN"
        "SUumsag43ZxLd0QFwiQD9IhxTG+f0E6GXT+ZgBwqRGl5Jze9KDe4UWsZytw8fsNE0lDHyknR4NGCkmxgV/HtaWPXR8fqBstG"
        "r3v66OYDdWP1j5RlFVRU5WRWwe5mu5mkoGhqpcBnwhUfAHgUWISPAK4ASBA+AJT5hlLeLkfb8HuknO6sWAXYZCkuvnDhlosX"
        "t30EP+i1Fp0kO4k3738x7CM3aGTn7CUSCM27q+ujri6KZwzwXODxiLVS8Lxjt1A8pJyiATzxc5fxRXIMSZEc6GJmgTpzh1JK"
        "5FRWxMX+4OH1m4aEPW6y7hWZen3WSn1fXqcjTDg21t3XX3VvWonOnJFm7kibTXeJGArndIKjZBsyoiI6k5PF7MqrBDgfgV3q"
        "9vn5N4PUIRqgZcEn8vzBRsOKQm2GKLJDW9GYbStqlHv2aASS0Dh96O07p48O7dnZWeTXOj5yoOWXl+4oL4jXqZMs8uQUsq3u"
        "zt7q29pUCfHJ7dXlW6tMGu4fkqXLlpWNpm3cNvbSmk3b5OWK2jt7d13aPvtqak2yOlNXl5xioDyLhssecgQ47wXSkYnkYq1Y"
        "rhAI8JfcB5rVl7deXlM7brv5ZnJktvhznMc9R/dAGYwpgFhrKQqh4xG/fJm/zL4PYh1WK4C/SbT4h0rDQAH3GfYs6k/L0XPc"
        "zvTs7PSd7+QWZvxqL25dnqWrTyWH1TUac7U4WatO0XGCdI3WfJZKPXbuCnmVvIDCqZWkkqPxj4uhN2jtyh7bub971SHF9tCu"
        "7ILhzMzhguyu0O2KQ6uW7+vEx/e1jvQa9FmTFRWT2XpD73Drvn5YPV3JfbASLySel6PcX2sn3F+L732wtfXBVR99tG7LlnXj"
        "4+Rw/X1DQ/dYyeHZg1vXrL2Bo06KYsGvAg/Bu4kl1IyCL/CXSZ77+mu8hNuEN5HW0+1/bidH2u19z8OMnkzTaW/wNPg8d/bC"
        "BRs53P5aO3cGvvKrPgerlkG/hcsF0yRZQpw6BPwguc4lt0/6cj/ijd7td7TCsnmG4K/SdFm2srKJrIHm1uaaG2pg7f2UH3ba"
        "yTTMSP09UCKDpoUrmbZxz9hsuAhWWoLVlCjuXZxoH4GeY5E2EkPv52y0C6NZCfvvT/BE7YE/75PtTsEf/2m8rW18AquUymRA"
        "5d0+PNyerDeo8Pd2GjqZFJAMMwKwFmN8ivsOKFiyi3sLXg3cKzDuOLjTA9xv7Hx8CMaALYDgSuavfe5zbr+trQ1A/FeBAh59"
        "+FVBOkDRisUChe2dqj/b1v/zO7auv3IxtMHz34jMwY1tIEmQjkzOSMH+WrLNxj0MlDTaiGj2MuyEK8QddCd27jL5HCTkR/MB"
        "4XwAynSIhQjzYsOK/VQYy/d3dOxfzkuKv4pa91NZUInsb+3JngL1zKJKOpVt185UtopA4DnTTKCITuFOQ23YVyRVM9owY/u6"
        "epXh6ZzNMzP4dx0m7gI5bOjIGDfpbcwqxs5tIf8COsXUKrop3F00h+1WKQpyGCmeYNK3TqXvdhBsLXlw9oCTXrjObPV1Et11"
        "d8pv8c1T2U7C7VSbgeolYIeRTOCkGaYSY4dlwP9zfyMju6r2MW7zTI4lxzKDg7jPyOH0joz8VYHcOTyeo9dngkwygM9RQL+S"
        "xo5OjQJiFSwncrEIlNVSyIuoAD4by1knzDaachMy9fn1ZvNwUd9m0YwgV5+apTCnFTRmGkdKRaktZlWGUSVXBi8JiK20mFvU"
        "fU1xek1KVELwEnFcVa6uw0i1QgEr8oEVMe9E1yPXEZ9nbM/Cfp09SFraWWQEVA5CHzHdFbyvBz12hAP+f7CWllltpRvKytYX"
        "gx4XVFVXV+GjXFH9dEbGdD1+BjDASLIPMNgjENBWso/7cSt3Zd3rb/BbbPZ5kkvnEs/NCd6xazeotkAkgM5Uu995ffNtd286"
        "sfaWezbdeisbs2T2Wwwae4roZ18jWhbHItJj3+9g6MHeC7TgqvCN7226d/fG985u+vXtG3Er95uffsKtuI3j6Hywn0kljPGg"
        "80GMSKcjlRdsFzc+8ABdDPQ9yj2K6xGPH//E2zcDDYlpJCV5BjyHHudyz+NTPT3N+MeeZuh5O2Q6vZDp2LlKLSHu7es7IzjY"
        "8VN7p5B5/ANzNSSHzwXcqE04w70zhpVPCDt/fAC+bgIM1TwGNzkN2XVaXH0GUDzbKdjPMqIY9BBZCfsZeGpgnk2wd/qL4S9X"
        "P/YQWTr7Nd5G+8zMjZLH5t5jc9C447HZt+KHhugXL1KJLgrCmKWTKHQXPyD76ka6+T31A2klahRA/Z/dKzEC7PJenIrEFqwu"
        "tnSHT0yE9+YUTRfg4ynlSmV5SkpFElzx4KYibVz17NlaRVrJdVZDnTLJajQ2qJT1RjpXGcy1iZx3zOUaclO2+QsXzfW/fVkl"
        "0/n5q4tzesLBalWlVCiTKthUFSl4Vlu42Wq9rkSjqCbnuW+2WZOUdUZjvVLVYOR97Q9gcdQ0ywlYtLMgcnE62oJ1Vb3XSdf7"
        "5WoKrdbCnqj1wVuXV60rwIObCzubEpJ7mpt7G+t6ijbXz/Pq/AJe+f88r0r0g5ETE2E9OcWrr8GrFAX2mg2zxl/FLH6ufKBf"
        "iiJoZCoLciXbYfMUbEIRyRdyrW5NOW1x60Ou6676RVHBL2oq1+Wvxk0WU50HJiG51RXl3bCI+s2F+eurY7LLy3Ioj4LhohEI"
        "WZbNGwMtjSglwCUIdDT9ExZL33BaYj/4Lz0+1a7obOxUqBWME9zXTGsiUQqNNqjGLMyddC6UBi1iCx7sCZvIWVs3drvXuG+9"
        "qaA+vCcb2AOK9UdXBhE1VaUz5avzB1uSdHXVbQodsMm6qegjV07xni4PpBLIxz2wDj5GptaaJnb4wR7jeGlOTpnNFt6sI2r9"
        "UBl3FKeVVlWVcqfJ+Vl5HJ+LI/SagLCTIeR64iYFPP32UDrdRsYcsXPJ7FlCeTF3nrtiHyldOFIMDVjK7KcTQ02FSSEPd8Ez"
        "G1NT0hUaSXY7vLYc1uLF2zS2K8CkxXJ7T9tsJ3+NxdwXX3wB6l77zXz8ct4lfjk/GwbvfNTwCshHfjVPFjIHNBiuAsUKE2OR"
        "nU9hDam5A2EhQ5mLuOXkmiI7Oi5dpzEhJ//V/5n/+1ZkOPA2pi7mP8VE+R8H+t4EWPyovgf9XAyivTRTXLqpqmpTafl1VcoK"
        "dTLoTJmytcATFLxuS2Hhlrq6LUU9iXVmszUx0Wpu7qaWh7sClkd9LcvDyLzK8vSCRlLLk7088irL81Na0SZqebRx3CMCVc31"
        "CywP3RtXrmlR/X/GSuT0hE5MhPZbiqauYSXSYqt/ehs3xF5lJfjYcTnM5cNWJXGy/V2rMTyvwGYjOGU6v477kCiq6bnQ3A+Q"
        "darpKQ1weP6Y4z+FH1LKordWmMm0IDNZrTPlZFUa07qzOyaENoE+WaWOSlaZK9JxWmeOZ0qNRp4SGx4ZEeAflatXliR21sYq"
        "o8OCIvx9l8pydCmliTB/GFDbQJ50RhaUYIgo7AdzkjPh8sKWilqLZWIbWJw3IkM7i2twavv27TTbKJz7N8mCDRfI4mCHeaGB"
        "CR+hkCxbaGOqxa7HRDF71hKtAFXD+dxrVNWwlvlBEJAOsIAXjRVrIeLQ4qh71r51w5vr+vExtqFZH0EKPDliErkjJkl5dM2q"
        "VWsem5yYWj1mozPgO7lBouAKaPgDgQ8/Fn8KYxfHJIanNq8eW/0Uu2Ip9+nRo9gPBx89ysZws8QEY0QsWhKzkMTEPT49dnbj"
        "3Q8QxU/vYh8SwbXhAzQvgT6PQF9PPlfQieUQkzx5hdvy4494pr29HY+0t/ORQD5+RPAQSgVO03hYwcwSryCBQdL54zkRv6V4"
        "SaQZmDbMqLUentb8PGVUpDv21Op0Wk/sHhmlzMu3enpo1fgBN7UipqtFX1TdEx4VXO3flqHN9ybe+dqMNv/q4KjwnuoifUtX"
        "jELtBpQMzu1C7wtk1EZJQTPft9nGBfR0tgUo3MZTiIAERpLdWgIJ7NiJVgyAJMexoYaRS8mX4Iafp7DwvyWwgUVWl4gb3o1C"
        "7JZB6pqL2z2sXFubFZYUFhIeEKIQWv2sWWGJYUFRAcsUwlqcWxMQ4LdEFlFnvyNWw1mLPiUGuzdxHOuCCEQQuf0R/AC1/dpO"
        "37XE4PADZzl2wpQ79xBoaCfNxGIYEfbSiWvJxB7G4I05PkMeow2WVatXr7I0jHoM+eToi+rqitqSFIVdno2NXrcMDd3q1djo"
        "2VWoSGqprKSxauIcR5LJmygWdoBEpmDKAcx1ZuByx7maFHSCcpwkc6mBifFuo/WSjP68laNkIN2kt/h4v/ioW15re5aqOTcw"
        "qCrblLdct6Zdn52VG66XVUkDu4uYTz2APyHVKJTmHYge4wMbFCKFgcpVYZCysyWpiE8Cnas6HWnSZCnNRqVZmxEeadZmqdKN"
        "qiyNKfJXBn1cXJo2DmcmmbSZy0LMWlOSOQues0JCsrQmlXmlUaM1GrXadJdIn8Y4WolIJOEPhamtUSh0Wran8VMzD0eePGk7"
        "eTLy4V/cs/H++zfhHbXEFFF70021ESZSi5XcIWyl8pzXYlpXA2MuBl0etNGfQMZtgNRkK/RKmFOSEPIHpEMWkJ7Dw7jmeYtK"
        "PBIXc8vnlTHzJ88SfCo5rdvSPmUTqFXqtFCLZXlHtjkpZTEsM5ObKzGbCktMpiJTplJVrmqsjE9WxEllMqm8IU9fFxRyNVRX"
        "GzKVaVYqzWYlXZ8XGcbJEDlcFcNoXJ5VcnlICLTd9jsZ5u/zDfiTDH78ov0sweR6osiveQlx+j3q0Z2vBrnjwJEqoRY+4W9+"
        "3dT06/7++5qa7utvvb6k5PrWFrhua83pNWb0ZJaPigd81fG6nBxdnM5rQDxcSV5o3bdixf7W1v0rVuxrTS7f2d5+U2XlTe3t"
        "O8urjQP5+YPGmtyo6Iri4vLoqMIKuupISAx/TU6Ap464Zu7jUgaQRKoqkpNyxM3N/jmJ6kpVmzkh0WRKTDCTwprkiGA1ty9Z"
        "Gp5Sl6bLNKelmU1pgF2F1uDD+F3kRr2BgZ0Wa9l1e1vbaFdXLbuuecL+YzkLOkPa8e/oSRDkkTrI4NptXAb+3Uc3Ni+oRC0B"
        "vgqRBkfit8kx4HQoSqDZ6mJeB7jsKr27SCpX0B1AhSlyHl5kd+p0nWZzp17faS5ubCwuaWgoaQsS68qVouw+eeJEtIe3t0c0"
        "OaZ3dIIrd1NLSUkLbU/LPGrLyv6iiBR7enh4sDxzPV5DzrCKF02Z13C3kTP19UBzGPB6F3ke+TrtrHN/uJYXwgZqdXXq1AZd"
        "bR8OTo9XGHTx8UbS3p1Uo9PVKJdX60wmnd6YoYO5BtBG0kdG2BmdhDpDraPEJ8H3vMIJTp06NfQKnryjq+uOrrvu6qIVSdyF"
        "E8nLlAJKnWG+EDV/hiTCidx3wzJZiDggiLSQoqyETFmStgQ/VJxbtUy5TBoaGKDOiEqLiEmPTqEyC4B16QBnwtWVr6sKX3Zl"
        "EsmXVWbFWWKjQ8NirDk5laRJGCaVhkcEx0aHhIcGJ3rVk5uNYerwCIUH8UqISDSaAEsw+MiMoMBAqXxxPi/SGS5+8AE5OlK3"
        "jkaEEH3mLYyTWIjrjJPybKGtGeaEcWec1JiijuQ+Eqi40yxOSqP4YRKSxE6+kIxlhv72zSkjSX15fUumV6+ZwqGkY3YfXjbR"
        "2jpJK6Vp2B2dwHtYFUWIfVlkcwXuIthfvGrO8wAeJCeKiw1bR8LgZyhTGzQaU/FSiWTpegOdPxB3of1gRZwVzMBdzWRDPnc/"
        "DrPv23th3/rxddOFJTVXbYrUNOr1jRptk17fkIqjTQkJxvQEumdrVUqrXmdVqWr1sFv1aRkmLeDVwI79g2PHihW0MBPLrrd2"
        "Qlw1giP5m8KxZYWs5nAdo9MTOC51UEv/jkDMuxsI07QKkTZ6VzN+k9syjDeeUDU/e+cG1daeHvuCzPTPBGZ35OVpLl3Yt49W"
        "JaLn5sitdqwgCTE7EaInaeL/qLVNepjgT9zOYTzxt2vpLz9XE5tq17VUWUjP58lppskqlE5t93+vz1evN+H/0/AebnQlvu2J"
        "eWb8nMo3LmQRQdq5QfwtSQU5OetjvH7yNTGDVjqvBFqqGXjCnoAfvKpORlKdqXj6okoZaDWrKgkOwT2aVQgt6AN06zXgkwvg"
        "O5zwY+glF3i/E34cPekCn3LCB2DEPPwVJ/xFdAHdCiuHrETQSI6A7gfwdo/VaHQykRzLJNhfQEq/+gr7cpu52YoNeCM+zW1+"
        "i3S+3fR+M618NXM34C3cDPM1HF+LSpmPMzWL9+jitNBeAXi5K3R7zJ7ejPn923SLdXHFql1vaFvpkeTc12OeHXd39rvWrqjN"
        "YPUmxsU4O3e3sdUvhk8ugO9wwo+hERf4lBM+gIYYnHrKzxmeRDt+4TXhkzx87nuatzH8PPzY3OcM/i3Agxh+Hj4w9wmTBuRh"
        "5BFmJ0Ndq250w2qdJUMJLRs+fLC19eCq8xUV59du2bJ2/KmnnBU4HDuIE2bvv3HN2u2vDb5u5wrZxnQlxa4rf2BUszoNo1rN"
        "rwZ7XBM+uQC+wwk/hr5ygfc74cfR+y7wKSd8AF2CVWK0Ht1IskkZtYqxCv7PcCBsl+J/7dlTdtcdJXfcUXbHnTfC8x7+eQ+1"
        "YcsAF63V0LpqEuWe88BFJJ8PgCE3RlLM61aMAvOBIdmdmNyxf3nmKlVGa29iCmhW5pjK2Dp7IBlbs+tAvfBfVdwhcwM8kYqU"
        "9YX9+1tjorOH1fC0D56yuOJ8PJ4CStZh4W5RZ09VUJ6yqgbjkd6uCWfZmhfDJxfAdzjhx9ALLvApJ3wAPcfgLN9geDLseJ5g"
        "GsJXvo7wNSRW+WIVAmftK86l+DW+kVW/ciwzM1jRYYINu9PQkTGVZTBkf073rH7uX+SXAjekdbXN7nxGv8BAsxSapRrOP5QA"
        "r6TfsKFkQJeaKJUkZZXlD3e0josmiVpVr0irLYmNjYrINhRl2sjNq1MrVWl5conUNyBcElKTWdra1ZiUapEp/EOzU+Vp8oiE"
        "kARVrmX2A6JhOvMDaYVIJBrlIip3C3oboWvAJ13h5IoTfgw96wL/sxN+HB10gZ93wgfQYRf86U74i+iv7A5wYTBRwz5NpVkY"
        "EskiiEs6L5G7nkxrINyXLDxLd3cpH1JrJwwWciXumqJYQ9GSDSEb28xDsuXRfWZ6Xr2ubE1xZ2JXZtl07jRuzc9q9/q6PMV5"
        "eIfdQ1Ly5Yny8m5tgtWaoKVn15sLGysrkxMK1leEWaqrLR8r641Gx4Ge3SbTmgWkZDH/pUlmGfOvotYHjde72OP8AePCwkZj"
        "Y3m3R4LTGI96lK2trJ8vcdj5mc/kVWiX49NOPrvCJ13hTI6Fdjne4wI/74QPoLsYnLe4FM8LiOZeFuG1oJMUylthhpuHHvsc"
        "OWwww8xDBz5x1GQayUUUzv7qbUH+A0wCa6Mz0E0hNUhEZJFoSWPp5tqqmeLi9WWp5dFh2vVV0fGTksBf1IxVpNBD5VJlUokS"
        "//Ds4O5S/mg5LNxijs9cFiULCEzIDJ09qaw3m+uTkuDakOSw23lMh6vsOryPrZ2dbQtiAV5ttz1/RJ7XgE8ugAuc8GOwF5xw"
        "8qETfhzd5gL/wgkfQPvBMwlQCyoD+A52CkX9k2tVA2IG1zwfm+3x0SxH/mF/xJcdgVFnVxf32/m/bBSgMJiRnjtLIHNWULnw"
        "jGe23flHQ0gqdlh2gd2yS/LKr6vqKoqvKs8t3VS1vCShiktf9mVShrJMiUuWfRWfrqxQ47crbHVbitKSrBWTwHSdkns8BbtF"
        "J1rNWSruSmRinZnylJ0HM81psOvrCXQt+KQrnOlUg11fH3OBn3fCB9DDDM5OZRmeFjue/Uzr+ErC+f9USbiqhnm2x8JXEizL"
        "r65hfm/iKwmZWm634DPu79MupQQHDYy2Fjtt16P5uo/Cpe6jcJxdk0ocD6t04/NCqeSuXbt2kQMNzVZrM6VeRNrRJ2A1+XOe"
        "+RMXSZxL1vSJRZ1isaSoLTlhksCwsEBJGLnLbE7VmM2a4LAwaVB4eBCfg3bgFtD2nz03DTCrxGGBfhJff6kgxwNeIgICxD70"
        "hew1+fh4eUkkGSZfH2/PIAnF2YgzyCje6zg/IKOzn+K9XV38F0HB/BdBwWyA/UsIfgW9Zf8rHrlBe8eGwWr8ypcUWxR8OWv/"
        "ohXJ2+ELOfwl5QOMwdvYFxE/SmofuZof/SXrBePxTmcvwGCwY/mGx/Qlm6UXvYqH8Bkametd/lBR/qJJXq5PLy9Pf1VuijGU"
        "lxsMZfxfHJI6tAPyFj/0CsgR7ng30yw/JlsVWoN+YDmo/cxo+/w5Ef9XCWvQT/x3sWtuqrB/d5wSOU5gvuX67HxC6A10C1A5"
        "hdzZ2/xPALPzvwjwmt3ocfQdYCnCvXgLPoCfwS/jN/DH+HsiI2pIKfeQ35GPBVGCNMGM4PeCFwWvCz4UfCskQoPwHuHvhV+4"
        "hbpludW5Dbjd4/a024tuH7r9G5yq3N3oPuS+0/2E+xeiZFGOqFs0Lbpd9LjoJdFZ0eeiKx7eHuEeiR4GjxGP/R6veQo8dZ61"
        "nns8j3q+58l5SbyivZq81ns94nXOO8hb5T3ivcP7ce8XvD/0/rfPEp9onxU+Ez5HfP4B/+Z8U3z7fPf7nvL9YEnGks4lTy85"
        "v2TWz8cv0K/Db6Xf7X6H/P6yNGBp5NLcpW1L+5ZuWXrr0ueWvuuP/c3+t/m/7P+2/9/8P/f/IUAQ4BegDZgO2BJwc8DegIMB"
        "TwU8H3Aq4F0xFvuKQ8Sx4lRxprhE3CN+VHxYfFz8hvh98cVA38DGwJ7AVYHrA68P3B14X+CsxCQpklglnZKVkmnJZslNkjsl"
        "H0g+lXwfhIN8g0KCYoNqg3YH3Rf0aNDhoONBb0jdpP7SCGmytE46I90h3SP9jfQp6Qnpe9KvpHPBfsGRwUomMSF2Pxey90Cn"
        "n/l7JBB8QgX23oGHX6T394P0p2cvzj7reUmoYz7ALlH8T2hCaBbUhPNQtGAARZIbkVmwDCWSy6B9j6FofAltgBaK/42yySnU"
        "j/6O3EgJakTfIDUhKJNsRmbcgVTEgjSkFmDXo2SyEZWSLdDUKJ7MQJ/1qAJ9j9RYjaJIL1oucEdrSSUaI8tQvBCjQvIMiibT"
        "qAyi11hyAvySDzSB/f0YKoOMpYykISVZC89/ALgN3t+E+1L4boW7GO5rANaGMqCfgjwFc/8eiQUXkZjcDnS1Iz+SjDT4Y3Q7"
        "eQ0dwOfRJnIzihFEoBnEga06COMPUn/I7rFkEMXichTMnrez+c3YY+48SeRpEfpBX4DD2uLYOOiHN8E9CKnwJAqDb4UkB3kJ"
        "jMgLfwf4C+H+F6BfiGZwPhqEewtJQDEO3gO9uWQb8DwGmSmtrE8uSsDpgEOCkvFJFIk/BR5vB3qA98QN1rIFcD4Kc72GBnAd"
        "yKcBvM43MNfNQMc0yO6fKA1LkRd6EwUCz+h4DXkE+PwctAtIBrzXMr5fownuQj6M9z52WdgbrH0J3+a+h/YtOYM8HXJY3MhR"
        "tB7uy5gsXBuVBcgMvuvtfL+qCTPh3sTLwbVdNf8GXj5MDovbg8DjGbssXFshk3cZkwnIEmuAR18iEe4F+EuoUXAP6Pa34Le+"
        "BQt/EHzBQbi/jnoBlxongHwTgI9U/2HPCZdx+1Cv57uzFy/Xe15aZDepRRUKWmGPgTUmNxL6f4SV8XfYLxpcSru4u9pZl19J"
        "XWEVRLJRURn8HMJVZIJ5AOoMFCAj+n+DCZln4EcGwhWzuxDRmQLQUma5Z9BcVGBUSFR4VHRUXFQG+Bg68v4ocVRwVBiDQSwx"
        "9/e5F8799tzj5x4799C535zbfdVK+J8IIg2YRegJz/vYvPSZVu732Z9p9eF5+7MAct3T9mehSx834Lu7/dkdheGlKA+tQmNo"
        "LbKhQbQC4phJoFCD1KxFoTqA9MG9mvUagz6jaIK92wAyBN962AgL+K5J6LsK4PR7PMM0CSMmgJIU+LcCxtIeU2g5SoZRq9AI"
        "QCmsH56nAG8vjF0LsIVzJVw1dwXM2gtvU4ChFp5XwNMw+EYbKgF6CyHCN12DYtdR9HsaUKGGf2lAT7rL28JxqgXjnHoy9zSr"
        "6lz9o7LzAn5HIJxfWF6HPJieICb5+e9KmE3Avgf29k1rUARcu2HMwr7w+z/LRRD8"
    ),
    "bold": (
        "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"
    ),
}

_MONO = ("jetbrainsmono", "cascadiacode", "consolas", "dejavusansmono", "couriernew")
_FALLBACK = ("segoeui", "trebuchetms", "calibri", "verdana", "arial", "dejavusans")
_fonts, _paths, _poppins_bytes = {}, {}, {}


def _poppins(weight):
    if weight not in _poppins_bytes:
        _poppins_bytes[weight] = zlib.decompress(base64.b64decode("".join(_FONT_B64[weight])))
    return io.BytesIO(_poppins_bytes[weight])


def _find(names, bold):
    key = (names, bold)
    if key not in _paths:
        _paths[key] = next((p for p in (pygame.font.match_font(n, bold=bold) for n in names) if p), None)
    return _paths[key]


def font(size, bold=False, mono=False):
    """Cached font.  Bold text under 18px uses Poppins Medium so small labels stay crisp and elegant."""
    key = (size, bold, mono)
    if key not in _fonts:
        f = None
        if not mono:
            try:
                f = pygame.font.Font(_poppins(("bold" if size >= 18 else "medium") if bold else "regular"),
                                     max(8, int(round(size * 0.9))))
            except Exception:
                f = None
        if f is None:
            path = _find(_MONO if mono else _FALLBACK, bold)
            f = pygame.font.Font(path, size) if path else pygame.font.SysFont("arial,helvetica,dejavusans", size, bold=bold)
        _fonts[key] = f
    return _fonts[key]


# ----------------------------------------------------------------------------------------- helpers
def wrap(fnt, text, width):
    """Split text into lines that fit in `width` pixels."""
    lines, cur = [], ""
    for word in text.split():
        test = (cur + " " + word).strip()
        if fnt.size(test)[0] <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def wrap_chars(fnt, text, width):
    """Wrap by characters (for long file names with no spaces)."""
    lines, cur = [], ""
    for ch in text:
        if fnt.size(cur + ch)[0] > width:
            lines.append(cur)
            cur = ch
        else:
            cur += ch
    return lines + [cur]


def text(surf, s, fnt, color, pos, center=False, alpha=255):
    img = fnt.render(s, True, color)
    if alpha < 255:
        img.set_alpha(alpha)
    r = img.get_rect(center=pos) if center else img.get_rect(topleft=pos)
    surf.blit(img, r)
    return r


def paragraph(surf, s, fnt, color, x, y, width, nchars=10 ** 6, lh=None):
    """Draw wrapped text, revealing only the first `nchars` characters (typewriter)."""
    lh = lh or fnt.get_linesize() + 2
    left = nchars
    for line in wrap(fnt, s, width):
        if left <= 0:
            break
        text(surf, line[:left], fnt, color, (x, y))
        left -= len(line) + 1
        y += lh
    return y


def lerp(a, b, t):
    return a + (b - a) * t


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


_shadows = {}


def shadow(surf, rect, radius=14, spread=10, alpha=40, dy=5):
    """Soft drop shadow under a rounded rectangle (cached per size)."""
    r = pygame.Rect(rect)
    key = (r.w, r.h, radius, spread, alpha)
    if key not in _shadows:
        s = pygame.Surface((r.w + spread * 2, r.h + spread * 2), pygame.SRCALPHA)
        for i in range(spread):
            a = int(alpha * ((i + 1) / spread) ** 2 / 4)
            pygame.draw.rect(s, (80, 56, 44, a), pygame.Rect(i, i, r.w + 2 * (spread - i), r.h + 2 * (spread - i)),
                             border_radius=radius + spread - i)
        _shadows[key] = s
    surf.blit(_shadows[key], (r.x - spread, r.y - spread + dy))


def panel(surf, rect, color=CYAN, alpha=190, glow=0.5, radius=14):
    """Bright white card: soft shadow, thin coloured border and a coloured accent strip on top.
    `glow` (0..2) makes the border stronger - missions use it for hover and pulsing."""
    rect = pygame.Rect(rect)
    shadow(surf, rect, radius)
    s = pygame.Surface(rect.size, pygame.SRCALPHA)
    a = min(255, int(170 + alpha * 0.4))
    pygame.draw.rect(s, (*mix(PANEL, color, 0.045), a), s.get_rect(), border_radius=radius)
    if rect.h >= 44:
        pygame.draw.rect(s, color, (0, 0, rect.w, 5), border_top_left_radius=radius, border_top_right_radius=radius)
    g = max(0.0, min(1.0, glow))
    pygame.draw.rect(s, mix(color, PANEL, 0.62 - 0.40 * g), s.get_rect(), 2, border_radius=radius)
    surf.blit(s, rect)


def draw_icon(surf, kind, cx, cy, size=64, alpha=255):
    """Simple friendly icons drawn with primitives: exe, txt, pdf, folder, usb, lock."""
    s = pygame.Surface((64, 64), pygame.SRCALPHA)
    edge = (150, 160, 190)
    if kind == "exe":
        pygame.draw.rect(s, (255, 255, 255), (6, 10, 52, 44), border_radius=6)
        pygame.draw.rect(s, BLUE, (6, 10, 52, 13), border_top_left_radius=6, border_top_right_radius=6)
        for i in range(3):
            pygame.draw.circle(s, (255, 255, 255), (14 + i * 7, 16), 2)
        pygame.draw.circle(s, CYAN, (32, 40), 11, 3)
        pygame.draw.circle(s, CYAN, (32, 40), 3)
        pygame.draw.rect(s, BLUE, (6, 10, 52, 44), 2, border_radius=6)
    elif kind in ("txt", "pdf"):
        pygame.draw.rect(s, (255, 255, 255), (14, 5, 36, 54), border_radius=4)
        if kind == "txt":
            for y in range(16, 50, 8):
                pygame.draw.line(s, edge, (20, y), (44, y), 2)
        else:
            pygame.draw.rect(s, (224, 60, 70), (14, 28, 36, 18))
            img = font(14, True).render("PDF", True, (255, 255, 255))
            s.blit(img, img.get_rect(center=(32, 37)))
        pygame.draw.rect(s, edge, (14, 5, 36, 54), 2, border_radius=4)
    elif kind == "folder":
        pygame.draw.rect(s, (226, 160, 40), (6, 14, 24, 10), border_radius=3)
        pygame.draw.rect(s, (250, 190, 70), (6, 20, 52, 34), border_radius=5)
        pygame.draw.rect(s, (226, 160, 40), (6, 20, 52, 34), 2, border_radius=5)
    elif kind == "usb":
        pygame.draw.rect(s, (150, 158, 180), (6, 24, 18, 16), 2)
        pygame.draw.rect(s, (70, 90, 190), (24, 18, 34, 28), border_radius=6)
        pygame.draw.rect(s, (40, 60, 150), (24, 18, 34, 28), 2, border_radius=6)
        pygame.draw.circle(s, (120, 240, 170), (50, 32), 3)
    elif kind == "lock":
        pygame.draw.arc(s, GREEN, (18, 6, 28, 30), 0, math.pi, 4)
        pygame.draw.line(s, GREEN, (18, 21), (18, 30), 4)
        pygame.draw.line(s, GREEN, (46, 21), (46, 30), 4)
        pygame.draw.rect(s, GREEN, (12, 30, 40, 28), border_radius=5)
        pygame.draw.circle(s, (255, 255, 255), (32, 43), 4)
    if size != 64:
        s = pygame.transform.smoothscale(s, (max(1, int(size)), max(1, int(size))))
    if alpha < 255:
        s.set_alpha(int(alpha))
    surf.blit(s, s.get_rect(center=(cx, cy)))


def draw_star(surf, cx, cy, r, color):
    """Five-point star (drawn, so it never depends on a font having the glyph)."""
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rad = r if i % 2 == 0 else r * 0.45
        pts.append((cx + rad * math.cos(a), cy + rad * math.sin(a)))
    pygame.draw.polygon(surf, color, pts)


# --------------------------------------------------------------------------------------- background
def make_bg():
    """Bright cream background: soft gradient, dotted tech grid, faint circuit traces and window-light streaks."""
    bg = pygame.Surface((W, H))
    for y in range(H):
        pygame.draw.line(bg, mix((255, 251, 244), (246, 236, 220), y / H), (0, y), (W, y))
    for x in range(20, W, 40):
        for y in range(20, H, 40):
            pygame.draw.rect(bg, (230, 218, 200), (x, y, 2, 2))
    ov = pygame.Surface((W, H), pygame.SRCALPHA)
    for rad, a in ((460, 12), (320, 16), (190, 22)):                       # warm morning glow, top right
        pygame.draw.circle(ov, (255, 214, 140, a), (W - 60, -50), rad)
    for x0, w in ((120, 70), (260, 36), (360, 90)):                        # sunlight through a window
        pygame.draw.polygon(ov, (255, 255, 255, 46), [(x0, 0), (x0 + w, 0), (x0 + w - 360, H), (x0 - 360, H)])
    teal = (0, 150, 170)
    for pts in ([(0, 130), (90, 130), (130, 170), (250, 170)], [(W, 580), (W - 120, 580), (W - 170, 630), (W - 330, 630)],
                [(0, 640), (70, 640), (110, 600), (200, 600)], [(W, 96), (W - 100, 96), (W - 140, 56), (W - 250, 56)]):
        pygame.draw.lines(ov, (*teal, 52), False, pts, 2)
        for p in (pts[0], pts[-1]):
            pygame.draw.circle(ov, (*teal, 80), p, 5, 2)
    bg.blit(ov, (0, 0))
    return bg


def fade_surface(alpha):
    """Cream fade used for screen transitions."""
    f = pygame.Surface((W, H))
    f.fill(BG)
    f.set_alpha(int(alpha))
    return f


# ------------------------------------------------------------------------------------------- sound
class Sound:
    """Generates short soft beeps in code, so no sound files are required."""

    def __init__(self):
        self.enabled = True
        self.sounds = {}
        try:
            pygame.mixer.init(22050, -16, 1, 512)
            freq, _, ch = pygame.mixer.get_init()
            mk = lambda notes: self._make(notes, freq, ch)
            self.sounds = {
                "click": mk([(900, .05)]),
                "scan": mk([(400, .08), (500, .08), (600, .08), (800, .08)]),
                "alert": mk([(300, .18), (0, .05), (300, .18), (0, .05), (300, .25)]),
                "ok": mk([(700, .1), (1050, .18)]),
                "win": mk([(523, .12), (659, .12), (784, .12), (1047, .3)]),
            }
        except Exception as exc:  # no audio device? the game still works
            print("Sound disabled:", exc)

    @staticmethod
    def _make(notes, freq, ch, vol=0.22):
        data = array.array("h")
        for f, dur in notes:
            n = int(freq * dur)
            for i in range(n):
                env = min(1.0, (n - i) / (n * 0.4), i / (freq * 0.005 + 1))
                v = int(32767 * vol * env * math.sin(2 * math.pi * f * i / freq)) if f else 0
                data.extend([v] * ch)
        return pygame.mixer.Sound(buffer=data.tobytes())

    def play(self, name):
        if self.enabled and name in self.sounds:
            self.sounds[name].play()


# ------------------------------------------------------------------------------------------ button
class Button:
    """Hover-animated button.  Centered buttons are solid colour pills; `left=True` makes a white
    answer card with a coloured stripe.  GREY buttons are quiet outline buttons."""

    def __init__(self, rect, label, color=CYAN, size=22, left=False):
        self.rect, self.label, self.color = pygame.Rect(rect), label, color
        self.size, self.left, self.h = size, left, 0.0   # h = hover amount 0..1

    def update(self, mouse, dt):
        target = 1.0 if self.rect.collidepoint(mouse) else 0.0
        self.h += (target - self.h) * min(1, dt * 12)

    def hit(self, pos):
        return self.rect.collidepoint(pos)

    def draw(self, surf):
        r, h, col = self.rect, self.h, self.color
        f = font(self.size, True)
        if self.left:                                           # answer-card style
            shadow(surf, r, 12, 8, 34, 3)
            pygame.draw.rect(surf, mix(PANEL, col, 0.03 + 0.12 * h), r, border_radius=12)
            pygame.draw.rect(surf, mix(col, PANEL, 0.60 - 0.50 * h), r, 2, border_radius=12)
            pygame.draw.rect(surf, col, (r.x, r.y, 9, r.h), border_top_left_radius=12, border_bottom_left_radius=12)
            text(surf, self.label, f, INK, (r.x + 28, r.centery - f.get_height() // 2))
            return
        r = r.move(0, -int(round(2 * h)))
        rad = min(14, r.h // 2)
        shadow(surf, r, rad, 8, 44 + int(30 * h), 4)
        if col == GREY:                                         # quiet outline button
            pygame.draw.rect(surf, mix(PANEL, col, 0.10 * h), r, border_radius=rad)
            pygame.draw.rect(surf, mix(col, PANEL, 0.35 - 0.2 * h), r, 2, border_radius=rad)
            text(surf, self.label, f, INK, r.center, center=True)
            return
        pygame.draw.rect(surf, mix(col, PANEL, 0.10 * h), r, border_radius=rad)
        pygame.draw.rect(surf, mix(col, INK, 0.18), r, 2, border_radius=rad)
        pygame.draw.rect(surf, mix(col, PANEL, 0.22), (r.x + 6, r.y + 3, r.w - 12, max(2, r.h // 3)), border_radius=rad)
        text(surf, self.label, f, INK if col == AMBER else (255, 255, 255), r.center, center=True)

# =====================================================================================================
#  TkLike  -  tiny drawing toolkit used by the two "story card" missions (Pretexting, Biometrics).
#  They were Tkinter programs; they now run in pygame so the whole project is ONE engine / ONE window,
#  with the same bright theme.  Coordinates are "design units" (1000x760) scaled to fit the window.
# =====================================================================================================
PANEL2 = (255, 252, 247)             # warm white (inner cards)
TEXT, MUTED, EDGE = INK, GREY, SOFT


class TkLike:
    DW, DH = 1000, 760

    def __init__(self, title):
        pygame.init()
        pygame.display.set_caption(title)
        info = pygame.display.Info()
        k = min(1.0, (info.current_w - 60) / W, (info.current_h - 120) / H)
        self.screen = pygame.display.set_mode((int(W * k), int(H * k)), pygame.RESIZABLE)
        self.canvas = self.surf = pygame.Surface((W, H))
        self.scale, self.off, self.mouse = 1.0, (0, 0), (0, 0)
        self.bg = make_bg()
        self.snd = Sound()
        self.hits, self.hover, self._cursor = [], None, None
        self.s = min(W / self.DW, H / self.DH)
        self.ox, self.oy = (W - self.DW * self.s) / 2, (H - self.DH * self.s) / 2
        self.t0 = pygame.time.get_ticks() / 1000
        self.now = 0.0

    # ---- coordinates / window
    def X(self, v):
        return self.ox + v * self.s

    def Y(self, v):
        return self.oy + v * self.s

    def to_canvas(self, pos):
        return ((pos[0] - self.off[0]) / self.scale, (pos[1] - self.off[1]) / self.scale)

    def present(self):
        ww, wh = self.screen.get_size()
        self.scale = min(ww / W, wh / H)
        size = (int(W * self.scale), int(H * self.scale))
        self.off = ((ww - size[0]) // 2, (wh - size[1]) // 2)
        self.screen.fill(BG)
        self.screen.blit(self.canvas if size == (W, H) else pygame.transform.smoothscale(self.canvas, size), self.off)
        pygame.display.flip()

    def to_hub(self):
        raise BackToHub()

    # ---- drawing primitives (design coordinates)
    def font(self, size, bold=False, mono=False):
        return font(max(9, int(size * self.s * 1.06)), bold, mono)

    def _rect(self, x1, y1, x2, y2):
        return pygame.Rect(round(self.X(x1)), round(self.Y(y1)), max(1, round((x2 - x1) * self.s)),
                           max(1, round((y2 - y1) * self.s)))

    def rr(self, x1, y1, x2, y2, r=12, fill="", outline="", width=1):
        rect = self._rect(x1, y1, x2, y2)
        rad = int(min(r * self.s, rect.w / 2, rect.h / 2))
        if fill:
            pygame.draw.rect(self.surf, fill, rect, border_radius=rad)
        if outline:
            pygame.draw.rect(self.surf, outline, rect, max(1, int(round(width * self.s))), border_radius=rad)

    def glow(self, x1, y1, x2, y2, r, color, k=1.0):
        """Soft shadow (and a faint coloured halo when highlighted) - replaces the old neon glow."""
        if k <= 0.02:
            return
        rect = self._rect(x1, y1, x2, y2)
        rad = int(min(r * self.s, rect.w / 2, rect.h / 2))
        shadow(self.surf, rect, rad, 8, int(34 + 16 * min(k, 2)), 4)
        if k > 1.0:
            pygame.draw.rect(self.surf, mix(BG, color, 0.40), rect.inflate(8, 8), 3, border_radius=rad + 4)

    def label(self, x, y, txt, size=12, color=TEXT, bold=False, anchor="center", width=None, mono=False, justify="center"):
        f = self.font(size, bold, mono)
        lines = []
        for para in str(txt).split("\n"):
            lines += wrap(f, para, width * self.s) if width else [para]
        lh = f.get_linesize()
        y0 = self.Y(y) - lh * len(lines) / 2
        bw = width * self.s if width else max(f.size(l)[0] for l in lines)
        x0 = self.X(x)
        left = x0 - bw / 2 if anchor == "center" else (x0 if anchor == "w" else x0 - bw)
        for i, ln in enumerate(lines):
            img = f.render(ln, True, color)
            lx = left + (bw - img.get_width()) / 2 if justify == "center" else (left + bw - img.get_width() if justify == "right" else left)
            self.surf.blit(img, (round(lx), round(y0 + i * lh)))

    def line(self, x1, y1, x2, y2, color, width=1):
        pygame.draw.line(self.surf, color, (self.X(x1), self.Y(y1)), (self.X(x2), self.Y(y2)), max(1, int(round(width * self.s))))

    def oval(self, cx, cy, r, outline="", fill="", width=2):
        c, rad = (round(self.X(cx)), round(self.Y(cy))), max(1, int(r * self.s))
        if fill:
            pygame.draw.circle(self.surf, fill, c, rad)
        if outline:
            pygame.draw.circle(self.surf, outline, c, rad, max(1, int(round(width * self.s))))

    def poly(self, pts, fill="", outline="", width=2):
        p = [(self.X(x), self.Y(y)) for x, y in pts]
        if fill:
            pygame.draw.polygon(self.surf, fill, p)
        if outline:
            pygame.draw.polygon(self.surf, outline, p, max(1, int(round(width * self.s))))

    def arc(self, cx, cy, rx, ry, start, extent, color, width=2):
        """Elliptical arc, angles in degrees counter-clockwise from 3 o'clock (like Tk)."""
        n = max(8, int(abs(extent) / 6))
        pts = [(self.X(cx + rx * math.cos(math.radians(start + extent * i / n))),
                self.Y(cy - ry * math.sin(math.radians(start + extent * i / n)))) for i in range(n + 1)]
        pygame.draw.lines(self.surf, color, False, pts, max(1, int(round(width * self.s))))

    def button(self, key, x1, y1, x2, y2, txt, color, cb, size=15, enabled=True):
        """Pill button. Registers a click region only when enabled."""
        hov = enabled and self.hover == key
        rect = self._rect(x1, y1, x2, y2)
        rad = min(14, rect.h // 2)
        f = self.font(size, True)
        if enabled and color == GREY:                                  # quiet outline button
            shadow(self.surf, rect, rad, 7, 30, 3)
            pygame.draw.rect(self.surf, mix(PANEL, color, 0.10 * hov), rect, border_radius=rad)
            pygame.draw.rect(self.surf, mix(color, PANEL, 0.35), rect, 2, border_radius=rad)
            tcol = INK
        elif enabled:
            rect = rect.move(0, -2 if hov else 0)
            shadow(self.surf, rect, rad, 8, 44 + (26 if hov else 0), 4)
            pygame.draw.rect(self.surf, mix(color, PANEL, 0.10 * hov), rect, border_radius=rad)
            pygame.draw.rect(self.surf, mix(color, INK, 0.18), rect, 2, border_radius=rad)
            pygame.draw.rect(self.surf, mix(color, PANEL, 0.22), (rect.x + 6, rect.y + 3, rect.w - 12, max(2, rect.h // 3)), border_radius=rad)
            tcol = INK if color == AMBER else (255, 255, 255)
        else:
            pygame.draw.rect(self.surf, (238, 232, 222), rect, border_radius=rad)
            pygame.draw.rect(self.surf, SOFT, rect, 2, border_radius=rad)
            tcol = GREY
        img = f.render(txt, True, tcol)
        self.surf.blit(img, img.get_rect(center=rect.center))
        if enabled:
            self.hits.append((key, self.X(x1), self.Y(y1), self.X(x2), self.Y(y2), cb))

    def dim(self):
        """Dim everything behind a popup and stop clicks reaching it."""
        v = pygame.Surface((W, H), pygame.SRCALPHA)
        v.fill((60, 44, 70, 110))
        self.surf.blit(v, (0, 0))
        self.hits = [h for h in self.hits if h[0] in ("restart_top", "hub")]

    # ---- icons drawn with shapes
    def icon(self, kind, cx, cy, r, col):
        w = 3
        if kind == "person":
            self.oval(cx, cy - r * .35, r * .32, outline=col, width=w)
            self.arc(cx, cy + r * .625, r * .7, r * .575, 0, 180, col, w)
        elif kind == "lock":
            self.rr(cx - r * .55, cy - r * .05, cx + r * .55, cy + r * .75, 5, outline=col, width=w)
            self.arc(cx, cy - r * .325, r * .35, r * .425, 0, 180, col, w)
            self.oval(cx, cy + r * .3, r * .1, fill=col)
        elif kind == "key":
            self.oval(cx - r * .4, cy, r * .3, outline=col, width=w)
            self.line(cx - r * .1, cy, cx + r * .7, cy, col, w)
            self.line(cx + r * .45, cy, cx + r * .45, cy + r * .3, col, w)
            self.line(cx + r * .7, cy, cx + r * .7, cy + r * .25, col, w)
        elif kind == "warn":
            self.poly([(cx, cy - r * .75), (cx + r * .8, cy + r * .6), (cx - r * .8, cy + r * .6)], outline=col, width=w)
            self.line(cx, cy - r * .25, cx, cy + r * .15, col, w)
            self.oval(cx, cy + r * .4, r * .06, fill=col)
        elif kind == "phone":
            self.rr(cx - r * .5, cy - r * .85, cx + r * .5, cy + r * .85, 6, outline=col, width=w)
            self.line(cx - r * .15, cy - r * .62, cx + r * .15, cy - r * .62, col, 2)
            self.oval(cx, cy + r * .62, r * .08, fill=col)
            self.line(cx - r * .3, cy - r * .2, cx + r * .3, cy - r * .2, col, 2)
            self.line(cx - r * .3, cy + r * .1, cx + r * .1, cy + r * .1, col, 2)

    def check(self, cx, cy, r, col):
        self.oval(cx, cy, r, outline=col, width=2)
        self.line(cx - r * .45, cy, cx - r * .1, cy + r * .4, col, 3)
        self.line(cx - r * .1, cy + r * .4, cx + r * .5, cy - r * .4, col, 3)

    def cross(self, cx, cy, r, col):
        self.oval(cx, cy, r, outline=col, width=2)
        self.line(cx - r * .4, cy - r * .4, cx + r * .4, cy + r * .4, col, 3)
        self.line(cx + r * .4, cy - r * .4, cx - r * .4, cy + r * .4, col, 3)

    def trophy(self, cx, cy, z, col):
        self.poly([(cx - z * .6, cy - z * .8), (cx + z * .6, cy - z * .8), (cx + z * .4, cy), (cx - z * .4, cy)], fill=col)
        self.arc(cx - z * .65, cy - z * .35, z * .35, z * .4, 90, 180, col, 4)
        self.arc(cx + z * .65, cy - z * .35, z * .35, z * .4, -90, 180, col, 4)
        self.rr(cx - z * .1, cy, cx + z * .1, cy + z * .5, 1, fill=col)
        self.rr(cx - z * .45, cy + z * .5, cx + z * .45, cy + z * .7, 3, fill=col)

    def fingerprint(self, cx, cy, r, color, width=2):
        """A fingerprint made of concentric broken arcs."""
        for i in range(1, 6):
            rad = r * i / 5
            self.arc(cx, cy, rad, rad * 1.15, 25 + (i * 47) % 70, 290 - (i % 2) * 45, color, width)
        self.line(cx, cy - r * .12, cx, cy + r * .5, color, width)

    def person_icon(self, cx, cy, r, color):
        self.arc(cx, cy - r * .6, r * .4, r * .4, 0, 360, color, 2)
        self.arc(cx, cy + r * .9, r, r * .9, 0, 180, color, 2)

    # ---- main loop
    def update(self):
        pass

    def render(self):
        pass

    def run(self):
        clock = pygame.time.Clock()
        while True:
            clock.tick(FPS)
            self.now = pygame.time.get_ticks() / 1000 - self.t0
            self.mouse = self.to_canvas(pygame.mouse.get_pos())
            self.hover = None
            for key, x1, y1, x2, y2, _ in reversed(self.hits):
                if x1 <= self.mouse[0] <= x2 and y1 <= self.mouse[1] <= y2:
                    self.hover = key
                    break
            try:
                want = pygame.SYSTEM_CURSOR_HAND if self.hover else pygame.SYSTEM_CURSOR_ARROW
                if want != self._cursor:
                    pygame.mouse.set_cursor(want)
                    self._cursor = want
            except Exception:
                pass
            for e in pygame.event.get():
                if e.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                elif e.type == pygame.KEYDOWN and e.key == pygame.K_ESCAPE:
                    raise BackToHub()
                elif e.type == pygame.MOUSEBUTTONDOWN and e.button == 1:
                    mx, my = self.to_canvas(e.pos)
                    for key, x1, y1, x2, y2, cb in reversed(self.hits):      # top-most clickable first
                        if x1 <= mx <= x2 and y1 <= my <= y2:
                            self.snd.play("click")
                            cb()
                            break
            self.update()
            self.canvas.blit(self.bg, (0, 0))
            self.hits = []
            self.render()
            self.present()

# =====================================================================================================
#  BRIGHT SCENES  (drawn once with shapes - inspired by a sunny Indian student room and a classroom)
# =====================================================================================================
def _sky(r, win, top=(120, 188, 246), bottom=(226, 242, 252)):
    for y in range(win.h):
        pygame.draw.line(r, mix(top, bottom, y / win.h), (win.x, win.y + y), (win.right, win.y + y))


def build_room_bright():
    """Simran's sunny bedroom/study: cream wall, window with city view, printed curtains, wooden desk, laptop.
    Object positions are the same as the old night scene, so every mission draws on top of it correctly."""
    r = pygame.Surface((W, H))
    for y in range(H):                                                       # warm cream wall
        pygame.draw.line(r, mix((253, 243, 227), (243, 226, 202), y / 340), (0, y), (W, y))
    pygame.draw.rect(r, (232, 206, 176), (0, 300, W, 40))                    # skirting / wainscot band
    # window with a sunny skyline
    win = pygame.Rect(110, 55, 300, 230)
    _sky(r, win)
    pygame.draw.circle(r, (255, 244, 196), (350, 105), 30)
    pygame.draw.circle(r, (255, 252, 226), (350, 105), 20)
    for i, (x, h) in enumerate([(0, 70), (40, 105), (95, 64), (140, 120), (200, 80), (250, 108)]):
        pygame.draw.rect(r, (170, 192, 222), (win.x + x, win.bottom - h, 46, h))
        pygame.draw.rect(r, (150, 174, 208), (win.x + x, win.bottom - h, 46, h), 2)
        for wy in range(win.bottom - h + 10, win.bottom - 8, 16):
            if (wy + i * 7) % 3:
                pygame.draw.rect(r, (236, 244, 252), (win.x + x + 10, wy, 7, 8))
    for px in (win.x + 20, win.x + 270):                                     # palm trees
        pygame.draw.line(r, (96, 120, 70), (px, win.bottom), (px + 4, win.bottom - 46), 5)
        for a in (-60, -25, 15, 50):
            ex, ey = px + 4 + 30 * math.cos(math.radians(a - 90)), win.bottom - 46 + 18 * math.sin(math.radians(a - 90)) * -1
            pygame.draw.line(r, (60, 150, 84), (px + 4, win.bottom - 46), (ex, win.bottom - 52 - abs(a) // 8), 5)
    pygame.draw.rect(r, (58, 48, 46), win, 8)                                # dark window frame + grills
    pygame.draw.line(r, (58, 48, 46), (win.centerx, win.y), (win.centerx, win.bottom), 6)
    for gy in range(win.y + 30, win.bottom, 32):
        pygame.draw.line(r, (58, 48, 46), (win.x, gy), (win.right, gy), 3)
    pygame.draw.rect(r, (210, 176, 140), (95, 285, 330, 14), border_radius=3)
    pygame.draw.line(r, (96, 62, 44), (62, 38), (440, 38), 5)                # curtain rod
    for cx in (62, 440):
        pygame.draw.circle(r, (176, 120, 60), (cx, 38), 7)
    for x in (78, 392):                                                      # printed cream curtains
        pygame.draw.rect(r, (250, 232, 206), (x, 40, 50, 262))
        pygame.draw.rect(r, (214, 178, 150), (x, 40, 50, 262), 2)
        for yy in range(54, 290, 34):
            for xx in (x + 12, x + 38):
                pygame.draw.ellipse(r, (170, 52, 66), (xx - 5, yy + (6 if xx > x + 20 else 0), 10, 18))
        pygame.draw.rect(r, (170, 52, 66), (x, 270, 50, 32))
    # cyber-security poster + sticky note
    poster = pygame.Rect(560, 70, 120, 95)
    shadow(r, poster, 8, 6, 36, 3)
    pygame.draw.rect(r, (255, 255, 255), poster, border_radius=6)
    pygame.draw.rect(r, CYAN, poster, 3, border_radius=6)
    draw_icon(r, "lock", poster.centerx, poster.y + 38, 46)
    text(r, "STAY ALERT", font(14, True), CYAN, (poster.centerx, poster.bottom - 16), center=True)
    note = pygame.Rect(700, 86, 62, 56)
    pygame.draw.rect(r, (255, 236, 150), note)
    text(r, "Think", font(13, True), (120, 96, 20), (note.centerx, note.y + 20), center=True)
    text(r, "twice :)", font(13, True), (120, 96, 20), (note.centerx, note.y + 38), center=True)
    # shelf with books and a small plant
    pygame.draw.rect(r, (150, 98, 62), (780, 150, 320, 9), border_radius=3)
    pygame.draw.rect(r, (116, 74, 46), (780, 159, 320, 4))
    x = 792
    for i, c in enumerate([(176, 60, 70), (60, 120, 190), (236, 176, 60), (60, 150, 100), (140, 80, 170), (214, 100, 56)]):
        h = 38 + (i * 13) % 22
        pygame.draw.rect(r, c, (x, 150 - h, 24, h), border_radius=2)
        x += 27
    pygame.draw.rect(r, (190, 110, 70), (990, 126, 30, 24), border_radius=4)
    for a in (-30, 0, 30):
        pygame.draw.ellipse(r, (56, 150, 82), (1005 + a // 2 - 7, 92 - abs(a) // 4, 14, 40))
    for (fx, fy, fc) in ((1130, 80, (255, 153, 51)), (1130, 126, (80, 150, 210))):   # little wall frames
        pygame.draw.rect(r, (255, 255, 255), (fx, fy, 54, 38))
        pygame.draw.rect(r, (150, 98, 62), (fx, fy, 54, 38), 3)
        pygame.draw.rect(r, fc, (fx + 6, fy + 6, 42, 26))
    # wooden desk
    pygame.draw.rect(r, (214, 152, 96), (0, 335, W, 14))
    pygame.draw.rect(r, (176, 118, 72), (0, 349, W, H))
    for dx in range(0, W, 220):
        pygame.draw.line(r, (150, 98, 60), (dx, 349), (dx, H), 2)
    # books and pencil cup on the desk
    for i, c in enumerate([(60, 100, 170), (190, 70, 80), (80, 150, 100)]):
        pygame.draw.rect(r, c, (1100 + i * 5, 311 - i * 12, 120 - i * 10, 12), border_radius=2)
        pygame.draw.rect(r, (250, 250, 255), (1105 + i * 5, 314 - i * 12, 110 - i * 10, 6))
    pygame.draw.rect(r, (86, 100, 140), (600, 305, 26, 30), border_radius=4)
    for k, c in enumerate([(240, 200, 60), (230, 80, 90), (90, 190, 240)]):
        pygame.draw.line(r, c, (606 + k * 7, 305), (602 + k * 9, 284), 3)
    # mesh chair back, Simran (side view, facing the laptop), laptop
    pygame.draw.rect(r, (52, 58, 78), (484, 262, 18, 110), border_radius=6)
    pygame.draw.rect(r, (196, 60, 112), (498, 255, 70, 100), border_radius=18)          # raspberry kurta
    for ky in range(268, 346, 18):
        for kx in (512, 538):
            pygame.draw.circle(r, (252, 224, 232), (kx + (9 if (ky // 18) % 2 else 0), ky), 3)
    pygame.draw.line(r, (196, 60, 112), (555, 285), (690, 322), 15)
    pygame.draw.circle(r, (226, 176, 146), (696, 324), 8)
    pygame.draw.ellipse(r, (86, 50, 40), (493, 188, 36, 70))             # brown ponytail
    pygame.draw.circle(r, (86, 50, 40), (531, 222), 27)
    pygame.draw.circle(r, (226, 176, 146), (545, 227), 21)
    pygame.draw.circle(r, (60, 36, 30), (552, 224), 2)
    pygame.draw.rect(r, (196, 202, 216), (690, 328, 300, 10), border_radius=3)            # silver laptop
    pygame.draw.rect(r, (214, 220, 232), (715, 175, 250, 154), border_radius=8)
    pygame.draw.rect(r, (170, 178, 196), (715, 175, 250, 154), 3, border_radius=8)
    pygame.draw.rect(r, (30, 38, 66), (724, 184, 232, 136), border_radius=5)              # screen (stays dark like a real display)
    # lamp
    pygame.draw.ellipse(r, (120, 128, 150), (1005, 328, 70, 12))
    pygame.draw.line(r, (150, 156, 176), (1040, 332), (1048, 250), 5)
    pygame.draw.line(r, (150, 156, 176), (1048, 250), (1020, 222), 5)
    pygame.draw.polygon(r, (244, 170, 50), [(985, 212), (1050, 192), (1062, 232), (1000, 246)])
    # soft sunlight streaks across wall and desk
    ov = pygame.Surface((W, H), pygame.SRCALPHA)
    for x0, w in ((440, 120), (620, 60), (780, 150)):
        pygame.draw.polygon(ov, (255, 246, 214, 44), [(x0, 0), (x0 + w, 0), (x0 + w - 220, H), (x0 - 220, H)])
    r.blit(ov, (0, 0))
    return r


def build_cafe_bright():
    """Daytime campus cafe (860x590): light wood floor, cream wall, chalkboard menu, maroon chairs, marigold lamps."""
    r = pygame.Surface((860, 590))
    for y in range(590):                                                        # light wooden floor
        pygame.draw.line(r, mix((226, 182, 132), (206, 158, 108), y / 590), (0, y), (860, y))
    for y in range(150, 590, 30):
        pygame.draw.line(r, (184, 138, 94), (0, y), (860, y), 1)
        for x in range((y // 30 % 2) * 60, 860, 120):
            pygame.draw.line(r, (184, 138, 94), (x, y), (x, y + 30), 1)
    pygame.draw.rect(r, (252, 240, 222), (0, 0, 860, 150))                      # cream back wall
    pygame.draw.rect(r, (170, 56, 70), (0, 100, 860, 44))                       # maroon wainscot
    for x in range(0, 860, 70):
        pygame.draw.line(r, (150, 44, 58), (x, 100), (x, 144), 2)
    pygame.draw.rect(r, (150, 98, 62), (0, 144, 860, 8))
    for wx in (30, 250):                                                        # windows with a bright sky
        win = pygame.Rect(wx, 14, 190, 100)
        _sky(r, win, (130, 196, 248), (232, 246, 253))
        for bx, bh in ((10, 34), (50, 52), (100, 30), (140, 46)):
            pygame.draw.rect(r, (176, 198, 226), (win.x + bx, win.bottom - bh, 36, bh))
        pygame.draw.rect(r, (58, 48, 46), win, 6)
        pygame.draw.line(r, (58, 48, 46), (win.centerx, win.y), (win.centerx, win.bottom), 4)
    menu = pygame.Rect(495, 8, 230, 66)                                         # chalkboard menu
    pygame.draw.rect(r, (38, 92, 76), menu, border_radius=5)
    pygame.draw.rect(r, (170, 112, 66), menu, 4, border_radius=5)
    text(r, "TODAY'S MENU", font(13, True), (250, 246, 230), (menu.centerx, menu.y + 16), center=True)
    for i in range(3):
        pygame.draw.line(r, (225, 236, 228), (menu.x + 24, menu.y + 32 + i * 10), (menu.right - 24 - i * 28, menu.y + 32 + i * 10), 2)
    pygame.draw.ellipse(r, (176, 62, 76), (190, 400, 480, 160))                 # woven rug under Simran's table
    pygame.draw.ellipse(r, (244, 220, 190), (190, 400, 480, 160), 6)
    pygame.draw.ellipse(r, (196, 96, 84), (230, 420, 400, 120), 3)
    glow = pygame.Surface((860, 590), pygame.SRCALPHA)                           # marigold pendant lamps
    for lx in (130, 340, 560, 760):
        pygame.draw.line(r, (90, 70, 60), (lx, 0), (lx, 34), 2)
        pygame.draw.polygon(r, (244, 170, 50), [(lx - 18, 52), (lx + 18, 52), (lx + 8, 34), (lx - 8, 34)])
        for rad, a in ((110, 10), (70, 14), (38, 22)):
            pygame.draw.circle(glow, (255, 214, 130, a), (lx, 54), rad)
    r.blit(glow, (0, 0))
    ctr = pygame.Rect(470, 104, 380, 66)                                         # counter
    pygame.draw.rect(r, (140, 90, 58), (ctr.x, ctr.y + 22, ctr.w, 44))
    pygame.draw.rect(r, (214, 160, 106), (ctr.x - 6, ctr.y, ctr.w + 12, 24), border_radius=4)
    pygame.draw.rect(r, (110, 70, 44), (ctr.x + 8, ctr.y + 32, ctr.w - 16, 28), 2)
    pygame.draw.rect(r, (186, 192, 206), (770, 70, 54, 36), border_radius=5)     # espresso machine
    pygame.draw.rect(r, (222, 60, 70), (780, 78, 8, 6))
    tables = [(430, 395, 120, 40), (130, 238, 72, 24), (720, 424, 96, 32), (150, 524, 82, 26),
              (560, 534, 88, 28), (140, 392, 88, 28)]
    chairs = [(552, 300, 20, 100), (130, 164, 80, 12), (770, 312, 20, 108), (150, 438, 80, 12),
              (560, 448, 80, 12), (50, 330, 14, 60), (232, 330, 14, 60)]
    for c in chairs:
        pygame.draw.rect(r, (170, 56, 70), c, border_radius=6)
    for tx, ty, rx, ry in tables:                                                # round wooden tables
        pygame.draw.rect(r, (110, 74, 50), (tx - 6, ty, 12, ry + 34))
        pygame.draw.ellipse(r, (110, 74, 50), (tx - rx // 2, ty + ry + 22, rx, 22))
        pygame.draw.ellipse(r, (222, 170, 112), (tx - rx, ty - ry, rx * 2, ry * 2))
        pygame.draw.ellipse(r, (176, 124, 78), (tx - rx, ty - ry, rx * 2, ry * 2), 3)
    pygame.draw.rect(r, (190, 110, 70), (26, 536, 40, 34), border_radius=6)      # plant
    for a in range(-2, 3):
        pygame.draw.ellipse(r, (56, 150, 82), (46 + a * 12 - 8, 480 + abs(a) * 10, 18, 60))
    return r
