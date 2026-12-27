"""Render the descriptive chart directly from profiles.csv."""
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
import pandas as pd
data=pd.read_csv('profiles.csv')
fig,axes=plt.subplots(1,2,figsize=(11,4.6),sharey=True)
fig.subplots_adjust(left=.08,right=.98,bottom=.20,top=.76,wspace=.15)
fig.text(.035,.91,"What changes as the last group has less room?",fontsize=17,weight='bold',color='#17354B')
fig.text(.035,.835,"1,177 continuing lines  /  119 pages  /  44 physical sheets",fontsize=11,color='#4A6878')
for ax,arm,title,color in zip(axes,['curl','short'],['Ends in m or g','Three or fewer EVA characters'],['#A64725','#006B66']):
    vals=data[data.arm==('primary' if arm=='curl' else arm)].iloc[::-1]
    ax.bar(range(3),vals.rate_pct,color=color,width=.58)
    ax.set_title(title,fontsize=12,color='#17354B',weight='bold')
    ax.set_xticks(range(3),['Most room','Middle','Least room'])
    ax.set_ylim(0,65);ax.set_yticks(range(0,61,15),[str(i)+'%' for i in range(0,61,15)])
    for i,r in enumerate(vals.itertuples()):
        ax.text(i,r.rate_pct+1.2,f'{r.rate_pct:.1f}%',ha='center',fontsize=12,color=color,weight='bold')
    ax.set_axisbelow(True);ax.yaxis.grid(True,color='#D6E1E4');ax.spines[:].set_visible(False)
    ax.tick_params(length=0,labelsize=10,colors='#354E60',pad=7)
fig.text(.035,.046,'Exploratory  •  Room ranked within page and hand before the last group. Both charts use the same lines.',color='#4A6878',fontsize=10)
fig.savefig('room.png',dpi=150)
