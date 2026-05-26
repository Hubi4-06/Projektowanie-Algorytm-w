from sklearn.datasets import load_breast_cancer
from sklearn.preprocessing import StandardScaler
from sklearn.decomposition import PCA
import matplotlib.pyplot as plt

print("zad 2")
#Wczytanie danych
data = load_breast_cancer()
X = data.data
y = data.target
#Standaryzacja
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)
#PCA
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)
#Wykres
plt.figure()
plt.scatter(X_pca[:, 0], X_pca[:, 1], c=y)
plt.xlabel("Pierwsza składowa główna (PC1)")
plt.ylabel("Druga składowa główna (PC2)")
plt.title("PCA - Breast Cancer zbiór danych")
# legenda
plt.colorbar(label="Klasa (0 = złośliwy, 1 = łagodny)")
plt.show()