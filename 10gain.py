import os 
import matplotlib.ticker as mticker 
import codecs
import csv
import numpy as np
import matplotlib.pyplot as plt







dir_path = os.path.dirname(os.path.realpath(__file__))

networkFilePath = dir_path+r"/data/10 gain ingen last.csv"

dataFile = codecs.open(networkFilePath, encoding="utf-8", errors="ignore")


skipLinesStart = 29
skipLinesEnd = -1
t,vo,vi= np.array(list(csv.reader(dataFile.readlines()[skipLinesStart:skipLinesEnd]))).T
dataFile.close()

vi = np.array([element for element in vi],dtype=float)
vo = np.array([element for element in vo],dtype=float)
t = np.array([element for element in t],dtype=float)




A = np.mean((vo-np.mean(vo))/(vi-np.mean(vi)))

noise = vo-vi*A-np.mean(vo)
print(np.mean(vo))
print(np.mean(vi))
print(A)


# f = np.array([element.replace(" kHz","") for element in f],dtype=float)
# rms = np.array([element.replace(" Ṽ","").replace(" mṼ","e-3") for element in rms],dtype=float)
plt.grid(True, linestyle="--", alpha=0.6)
plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)

# plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter("%.0f dB"))
# plt.gca().xaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f hz"))

# plt.xlabel("Frekvens [Hz]", fontsize=12)
# plt.ylabel("Amplituderespons [dB]", fontsize=12)

# plt.xscale("log")
# plt.title(
#     f"Amplituderespons til bufferkrets", fontweight="bold"
# )
# plt.plot(
#     f,
#     amplitude,
#     linewidth=2,
#     color="royalblue",
#     label="Amplituderespons"
# )
# plt.axvline(x=35,color="crimson",linestyle="--",label="Knekkfrekvens 35Hz")

# plt.plot(
#     t * 1000, signal * 1000, linewidth=2, color="crimson", label="Faktisk signal"
# )
#    linestyle="--",


vo = vo[3600:4800]-np.mean(vo)
t = t[3600:4800]
vi = vi[3600:4800]
noise = noise[3600:4800]


startIndex = np.where(vo<0)[0][0]
endIndex = np.where(vo>0)[0][-1]
print(startIndex)
vo = vo[startIndex:endIndex]
t = t[startIndex:endIndex]-t[startIndex]
vi = vi[startIndex:endIndex]
noise = noise[startIndex:endIndex]


plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f mV"))
plt.gca().xaxis.set_major_formatter(mticker.FormatStrFormatter("%.2f ms"))

# plt.axhline(y=-200)
# plt.yticks([-200,-100,0,100,200])

plt.plot(
    t*1000,
    vi*1000,
    linewidth=2,
    color="royalblue",
    label="v-"
)
plt.plot(
    t*1000,
    vo*1000,
    linewidth=2,
    color="crimson",
    label="vo",
   
)

plt.legend(frameon=True, edgecolor="dimgray", facecolor="lavender", fontsize=12)

plt.xlabel("Tid [ms]", fontsize=12)
plt.ylabel("Inn og utgangspenning [mV]", fontsize=12)

plt.title(
    f"Inn og utgangsignal med negativ tilbakekobling", fontweight="bold"
)

plt.tight_layout()



plt.savefig("./bilder/10gainNoLast.png")
plt.show()

# plt.plot(
#     np.linspace(0,len(vo),len(vo)),
#     vo,
#     linewidth=2,
#     color="crimson",
#     label="vo"
# )
# plt.show()