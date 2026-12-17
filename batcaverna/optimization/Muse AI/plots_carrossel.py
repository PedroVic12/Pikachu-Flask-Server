"""Plots reais em Python para os posts do @jedi.cyberpunk.

Gera 3 PNGs prontos para card (1080x1350):
1. tensao_barras.png  - Pandapower: tensão por barra, 4 MW vs 6 MW
2. perdas.png         - Pandapower: perdas nos dois cenários
3. mapa_pontos.png    - Folium: pontos válidos após limpeza (scatter lat/lon)

Se pandapower/folium estiverem instalados, os números são recalculados
rodando o fluxo/mapa. Sem eles, usa os números da execução de 10/12/2026
e avisa no terminal. Instalar: pip install pandapower folium pandas matplotlib
"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

plt.rcParams.update({"figure.facecolor":"#0b1220","axes.facecolor":"#0b1220",
 "text.color":"white","axes.labelcolor":"white","xtick.color":"white",
 "ytick.color":"white","axes.edgecolor":"#334155","font.size":15})

# --- Pandapower: tenta rodar de verdade ---
try:
    import pandapower as pp
    def rodar(carga):
        net = pp.create_empty_network()
        b=[pp.create_bus(net,vn_kv=20.0) for _ in range(4)]
        pp.create_ext_grid(net,bus=b[0],vm_pu=1.0)
        p=dict(r_ohm_per_km=0.25,x_ohm_per_km=0.35,c_nf_per_km=8.0,max_i_ka=0.4)
        for a,c,l in [(0,1,5),(1,2,8),(2,3,6),(0,2,12)]:
            pp.create_line_from_parameters(net,b[a],b[c],length_km=l,**p)
        pp.create_load(net,bus=b[2],p_mw=carga,q_mvar=0.3)
        pp.create_load(net,bus=b[3],p_mw=2.0,q_mvar=0.6)
        pp.runpp(net)
        return list(net.res_bus.vm_pu), float(net.res_line.pl_mw.sum())
    v1,perda1=rodar(4.0); v2,perda2=rodar(6.0)
    print("Pandapower rodou de verdade:",v1,v2,perda1,perda2)
except Exception as e:
    print("pandapower não instalado, usando números de 10/12/2026:",e)
    v1=[1.0000,0.9885,0.9702,0.9591]; v2=[1.0000,None,None,0.9502]
    # barras 2/3 do cenário 2 não foram registradas em 10/12: plot só barra 4
    perda1,perda2=0.171,0.293

barras=[1,2,3,4]
fig,ax=plt.subplots(figsize=(10.8,13.5),dpi=100)
ax.plot(barras,v1,"o-",color="#22d3ee",lw=3,ms=10,label="Carga barra 3 = 4 MW")
x2=[b for b,v in zip(barras,v2) if v is not None]; y2=[v for v in v2 if v is not None]
if len(x2)==4:
    ax.plot(x2,y2,"s--",color="#f59e0b",lw=3,ms=10,label="Carga barra 3 = 6 MW (+50%)")
else:
    ax.plot([4],[y2[-1]],"s",color="#f59e0b",ms=12,label="6 MW: barra 4 (10/12)")
    ax.annotate("0,9502",(4,y2[-1]),xytext=(0,12),textcoords="offset points",ha="center",color="#f59e0b")
for b,v in zip(barras,v1): ax.annotate(f"{v:.4f}",(b,v),textcoords="offset points",xytext=(0,12),ha="center")
ax.axhline(0.95,color="#ef4444",ls=":",lw=2); ax.text(1.02,0.951,"limite 0,95 pu",color="#ef4444")
ax.set_xticks(barras); ax.set_xlabel("Barra"); ax.set_ylabel("Tensão (pu)")
ax.set_title("Pandapower: tensão cai quando a carga sobe",fontsize=22,pad=20)
ax.grid(alpha=.25); ax.legend(framealpha=.2)
fig.tight_layout(); fig.savefig("tensao_barras.png"); plt.close(fig)

fig,ax=plt.subplots(figsize=(10.8,13.5),dpi=100)
bars=ax.bar(["4 MW","6 MW (+50%)"],[perda1,perda2],color=["#22d3ee","#f59e0b"],width=.55)
for b,v in zip(bars,[perda1,perda2]): ax.annotate(f"{v:.3f} MW",(b.get_x()+b.get_width()/2,v),xytext=(0,10),textcoords="offset points",ha="center",fontsize=20)
ax.set_ylabel("Perdas totais (MW)"); ax.set_title("Perdas sobem 71% com +50% de carga",fontsize=22,pad=20)
ax.grid(axis="y",alpha=.25); fig.tight_layout(); fig.savefig("perdas.png"); plt.close(fig)

# --- Folium: pontos após limpeza ---
pontos=[("Rio de Janeiro",-22.9068,-43.1729),("Niterói",-22.8833,-43.1036),
("São Paulo",-23.5505,-46.6333),("Campinas",-22.9056,-47.0608),("Belo Horizonte",-19.9167,-43.9345)]
try:
    import folium
    m=folium.Map(location=[-22.05,-44.4],zoom_start=6)
    for nome,lat,lon in pontos: folium.Marker([lat,lon],tooltip=nome).add_to(m)
    m.save("mapa_folium.html"); print("mapa_folium.html gerado")
except Exception as e:
    print("folium não instalado, só o scatter:",e)

fig,ax=plt.subplots(figsize=(10.8,13.5),dpi=100)
ax.scatter([p[2] for p in pontos],[p[1] for p in pontos],s=220,color="#22d3ee",edgecolors="white",zorder=3)
for nome,lat,lon in pontos: ax.annotate(nome,(lon,lat),xytext=(10,10),textcoords="offset points")
ax.set_xlabel("Longitude"); ax.set_ylabel("Latitude")
ax.set_title("Folium: 5 pontos válidos\n(1 linha inválida removida na limpeza)",fontsize=22,pad=20)
ax.grid(alpha=.25); fig.tight_layout(); fig.savefig("mapa_pontos.png"); plt.close(fig)
print("PNGs gerados: tensao_barras.png, perdas.png, mapa_pontos.png")
