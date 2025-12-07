import os 
import matplotlib.ticker as mticker 
import codecs
import csv
import numpy as np
import matplotlib.pyplot as plt







dir_path = os.path.dirname(os.path.realpath(__file__))

networkFilePath = dir_path+r"/data/openloop rampup 2.csv"

dataFile = codecs.open(networkFilePath, encoding="utf-8", errors="ignore")


skipLinesStart = 60
skipLinesEnd = 200
t,vo,vi= np.array(list(csv.reader(dataFile.readlines()[skipLinesStart:skipLinesEnd]))).T
dataFile.close()

vi = np.array([element for element in vi],dtype=float)
vo = np.array([element for element in vo],dtype=float)
t = np.array([element for element in t],dtype=float)



vivo = np.array([vi,vo])

sort_index = np.argsort(vivo[0])
vivo = vivo[:,sort_index]



V0 = np.mean(vivo[1])




print(V0)
print((2.440+2.984)/(0.00083+0.00554))
print(np.mean(vivo[1][0:50]-V0))
print(np.mean(vivo[1][70:130]-V0))

# f = np.array([element.replace(" kHz","") for element in f],dtype=float)
# rms = np.array([element.replace(" Ṽ","").replace(" mṼ","e-3") for element in rms],dtype=float)
plt.grid(True, linestyle="--", alpha=0.6)
plt.axhline(0, color="black", linewidth=1)
plt.axvline(0, color="black", linewidth=1)



plt.plot(
    vivo[0][30:100],
    vivo[1][30:100]-V0,
    linewidth=2,
    color="royalblue",
    label="vi"
)
# plt.plot(
#     t,
#     noise,
#     linewidth=2,
#     color="crimson",
#     label="vo"
# )

plt.gca().yaxis.set_major_formatter(mticker.FormatStrFormatter("%.1f V"))
plt.gca().xaxis.set_major_formatter(mticker.FormatStrFormatter("%.3f V"))



plt.xlabel("Inngangspenning v+ [V]", fontsize=12)
plt.ylabel("Utgangspenning vo [V]", fontsize=12)

plt.title(
    f"Åpen løkke forsterkning", fontweight="bold"
)


# plt.legend(frameon=True, edgecolor="dimgray", facecolor="lavender", fontsize=12)

plt.tight_layout()




# plt.show()
# plt.plot(
#     np.linspace(0,len(vivo[1]),len(vivo[1])),
#     vivo[1]-V0,
#     linewidth=2,
#     color="royalblue",
#     label="vi"
# )
# plt.savefig("./bilder/Aprespons.png")
plt.show()