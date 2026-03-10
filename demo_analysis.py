import seaborn as sns
import pandas as pd
from plotnine import *
from plotnine.data import mpg


tips = sns.load_dataset("tips")
print("Tips数据集前5行：")
print(tips.head())


sns.jointplot(
    x="total_bill",
    y="tip",
    data=tips,
    kind="reg",
    truncate=False,
    height=7
)

(ggplot(mpg, aes(x="displ", y="hwy", color="class"))
 + geom_point()
 + theme_minimal()
 + labs(title="课件示范：排量vs高速油耗", x="排量", y="高速油耗"))
