import pandas as pd
import matplotlib.pyplot as plt

# CSV読み込み
df = pd.read_csv('fanpare.csv')

print(df)

# 散布図（戦力 vs ターン）
plt.scatter(df['combat_power'], df['turn'])

plt.xlabel('Combat Power')
plt.ylabel('Turn')
plt.title('Combat Power vs Turn')

plt.show()

# ターンが早い順に並べる
print(df.sort_values('turn'))

# 平均ターン
print("平均ターン:", df['turn'].mean())

# キャラ出現回数
all_chars = pd.concat([
    df['main1'], df['main2'], df['main3'], df['main4'], df['main5']
])

print(all_chars.value_counts())