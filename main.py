from pybaseball import statcast_batter
from pybaseball import playerid_lookup
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

pd.set_option('display.max_columns', None)

judge_df = playerid_lookup('judge', 'aaron')

data = statcast_batter('2025-03-01', '2025-10-25', player_id=judge_df.loc[0, 'key_mlbam'])

print(data)

fig, ax = plt.subplots(figsize=(8, 8))
sns.despine(fig, left=True, bottom=True)
sns.scatterplot(x="plate_x",
                y="plate_z",
                hue='pitch_type',
                palette='Paired',
                data=data, ax=ax)
ax.set_title('Aaron Judge Pitch Locations 2025 Season')
ax.set_xlabel('Horizontal Location (ft)')
ax.set_ylabel('Vertical Location (ft)')
plt.axhline(y=data.loc[0, 'sz_top'], color='red', linestyle='--')
plt.axhline(y=data.loc[0, 'sz_bot'], color='red', linestyle='--')
plt.axvline(x=-(8.5/12), color='red', linestyle='--')
plt.axvline(x=(8.5/12), color='red', linestyle='--')
plt.show()

