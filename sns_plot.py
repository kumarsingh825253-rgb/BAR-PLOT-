#   SEABORN 
# LINEPLOT
# import seaborn as sns
# import matplotlib.pyplot as plt
# import pandas as pd 
# data =pd.DataFrame({"var" :[1,2,3,4,5,6,7],"var_2" :[2,3,4,1,5,6,7]})  # error in this code becausee not taking he file from sreaborn '

# sns.lineplot(x="var",y="var_2" , data=data ,hue="sex",style="sex")
# plt.show()

#HISTOGRAM 

'''import matplotlib.pyplot as plt
import seaborn as sns 
import pandas as pd 
var = sns.load_dataset("penguins")
print(var)
sns.displot(var['flipper_length_mm'],bins=[170,180,190,200,210,220,230], kde=True ,rug=True , color="r")# log_scale=True = graph log ke form me aajayega 
plt.show()'''

#  BAR PLOT 
import matplotlib.pyplot as plt
import seaborn as sns 
import pandas as pd 
var = sns.load_dataset("penguins")
print(var)
sns.barplot(x=var.island , y =var.bill_length_mm)
plt.show()


#SCATTERED PLOT
# import matplotlib.pyplot as plt
# import seaborn as sns 
# import pandas as pd 
# var = sns.load_dataset("penguins")
# print(var)
# sns.scatterplot(x="bill_depth_mm" , y = "bill_length_mm", data=var,hue="sex",style ="sex")
# plt.show()


#  HEAT MAP
# import matplotlib.pyplot as plt
# import seaborn as sns 
# import pandas as pd 
# import numpy as np
# var =np.linspace(1,10,20).reshape(4,5)
# print(var)
# data = sns.load_dataset("penguins")
# print(data)
# sns.heatmap(var,vmin=0,vmax=20 ,cmap="gist_heat",annot =True)
# plt.show()

# COUNTPLOT 
# import matplotlib.pyplot as plt
# import seaborn as sns 
# import pandas as pd 
# var = sns.load_dataset("tips")
# print(var)
# sns.countplot(var)
# plt.show()

