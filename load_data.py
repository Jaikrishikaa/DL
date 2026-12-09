##1
import pandas as pd
from scipy.io import arff
from sklearn.preprocessing import MinMaxScaler
df_machine=pd.read_csv('machine.data',header=None)
df_phishing=pd.DataFrame(arff.loadarff('Training Dataset.arff')[0])
##2
print(df_machine.head())
print(df_phishing.head())
##3
print("Machine shape: ",df_machine.shape)
print("Phishing shape: ",df_phishing.shape)

print("Machine Info: ")
df_machine.info()
print("Phishing Info: ")
df_phishing.info()

print("Machine Summary: ",df_machine.describe())
print("Phishing Summary: ",df_phishing.describe())
#4
print("Machine Missing Values: ",df_machine.isnull().sum())
print("Phishing Misiing Values: ",df_phishing.isnull().sum())
#5
df_machine=df_machine.dropna()
df_phishing=df_phishing.dropna()
#6
df_machine=df_machine.drop_duplicates()
df_phishing=df_phishing.drop_duplicates()
#7
df_machine=pd.get_dummies(df_machine,dtype=int)
df_phishing=pd.get_dummies(df_phishing,dtype=int)
#8
scaler=MinMaxScaler()
df_machine_scaled=scaler.fit_transform(df_machine)
df_phishing_scaled=scaler.fit_transform(df_phishing)
#9
num_machine=df_machine.select_dtypes(include='number')
print("Machine Dataset Statistics")
print("Mean: ",num_machine.mean())
print("\nMedian: ",num_machine.median())
print("\nStandard Deviation: ",num_machine.std())
print("\nQuartiles: ",num_machine.quartiles([0.25,0.5,0.75]))

num_phishing=df_phishing.select_dtypes(include='number')
print("Phishing Dataset Statistics")
print("Mean: ",num_phishing.mean())
print("\nMedian: ",num_phishing.median())
print("\nStandard Deviation: ",num_phishing.std())
print("\nQuartiles: ",num_phishing.quartiles([0.25,0.5,0.75]))