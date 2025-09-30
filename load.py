import os 
import matplotlib.ticker as mticker 
import codecs
import csv
import numpy as np
import matplotlib.pyplot as plt







dir_path = os.path.dirname(os.path.realpath(__file__))

# 100k
networkFilePath = dir_path+r"/data/100 kohm last open loop.csv"

dataFile = codecs.open(networkFilePath, encoding="utf-8", errors="ignore")
skipLinesStart = 29
skipLinesEnd = -1
t100k,vo100k,vi100k= np.array(list(csv.reader(dataFile.readlines()[skipLinesStart:skipLinesEnd]))).T
dataFile.close()

vi100k = np.array([element for element in vi100k],dtype=float)
vo100k = np.array([element for element in vo100k],dtype=float)
t100k = np.array([element for element in t100k],dtype=float)


# 100

networkFilePath = dir_path+r"/data/100 ohm last open loop.csv"

dataFile = codecs.open(networkFilePath, encoding="utf-8", errors="ignore")
skipLinesStart = 29
skipLinesEnd = -1
t100,vo100,vi100= np.array(list(csv.reader(dataFile.readlines()[skipLinesStart:skipLinesEnd]))).T
dataFile.close()




vi100 = np.array([element for element in vi100],dtype=float)
vo100 = np.array([element for element in vo100],dtype=float)
t100 = np.array([element for element in t100],dtype=float)


# null
dataFile = codecs.open(networkFilePath, encoding="utf-8", errors="ignore")
networkFilePath = dir_path+r"/data/100 kohm last open loop.csv"

skipLinesStart = 29
skipLinesEnd = -1
t,vo,vi= np.array(list(csv.reader(dataFile.readlines()[skipLinesStart:skipLinesEnd]))).T
dataFile.close()

vi = np.array([element for element in vi],dtype=float)
vo = np.array([element for element in vo],dtype=float)
t = np.array([element for element in t],dtype=float)



plt.grid(True, linestyle="--", alpha=0.6)
plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)

# vo = vo[3600:4800]-np.mean(vo)
# t = t[3600:4800]
# vi = vi[3600:4800]
# noise = noise[3600:4800]


# startIndex = np.where(vo<0)[0][0]
# endIndex = np.where(vo>0)[0][-1]
# print(startIndex)
# vo = vo[startIndex:endIndex]
# t = t[startIndex:endIndex]-t[startIndex]
# vi = vi[startIndex:endIndex]
# noise = noise[startIndex:endIndex]



vo = vo[2300:6000]
t = t[2300:6000]
vi = vi[2300:6000]

vo100k = vo100k[2300:6000]
t100k = t100k[2300:6000]
vi100k = vi100k[2300:6000]

vo100 = vo100[2300:6000]
t100 = t100[2300:6000]
vi100 = vi100[2300:6000]


plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f V"))
plt.gca().xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f ms"))

plt.plot(
    t100k*1000,
    vo100k-0.4,#offset i måling med uhell. se fil
    linewidth=2,
    color="royalblue",
    label="100kΩ Last"
)
plt.plot(
    t100*1000,
    vo100,
    linewidth=2,
    color="crimson",
    label="100Ω Last",
   
)
plt.plot(
    t*1000,
    vo,
    linewidth=2,
    color="mediumorchid",
    label="ingen last",
   
)

plt.legend(frameon=True, edgecolor="dimgray", facecolor="lavender", fontsize=12)

plt.xlabel("Tid [ms]", fontsize=12)
plt.ylabel("utgangspenning [V]", fontsize=12)

plt.title(
    f"Utgangsignal med åpen løkkeforsterking og forskjellig last", fontweight="bold"
)

plt.tight_layout()



plt.savefig("./bilder/LAST.png")
plt.show()

# plt.plot(
#     np.linspace(0,len(vo),len(vo)),
#     vo,
#     linewidth=2,
#     color="mediumorchid",
#     label="ingen last",
   
# )

# plt.show()







