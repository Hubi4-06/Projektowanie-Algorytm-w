import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

# Zad2
from sklearn.datasets import load_breast_cancer
from sklearn.decomposition import PCA
from sklearn.preprocessing import StandardScaler

# Zad3
from sklearn.datasets import load_digits
from sklearn.manifold import TSNE

# Zad4
from sklearn.datasets import fetch_lfw_people
from sklearn.decomposition import NMF

# Zad5
from sklearn.datasets import load_wine
from sklearn.decomposition import TruncatedSVD

# =======================================================================================================================
# ZADANIE_2

cancer = load_breast_cancer()
X = cancer.data
y = cancer.target
target_names = cancer.target_names

# Standaryzacja
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Redukcja 30 wymiarów do 2 głównych składowych
pca = PCA(n_components=2)
X_pca = pca.fit_transform(X_scaled)

# Obliczenie ile procent wariancji tłumaczą nasze nowe składowe
var_ratio = pca.explained_variance_ratio_

df_pca = pd.DataFrame(data=X_pca, columns=['Główna Składowa 1', 'Główna Składowa 2'])
# Zamiana numerycznych etykiet (0, 1) na nazwy tekstowe ('malignant', 'benign')
df_pca['Diagnoza'] = [target_names[i] for i in y]

plt.figure(figsize=(10, 7))

# Rysowanie punktów dla każdej klasy z użyciem Matplotlib
colors_zad2 = {'malignant': 'crimson', 'benign': 'dodgerblue'}
for diag in df_pca['Diagnoza'].unique():
    subset = df_pca[df_pca['Diagnoza'] == diag]
    plt.scatter(
        subset['Główna Składowa 1'],
        subset['Główna Składowa 2'],
        color=colors_zad2[diag],
        label=diag,
        alpha=0.8,
        edgecolors='w',
        s=60
    )

plt.title('Redukcja wymiarowości PCA (30D -> 2D)')
plt.xlabel(f'Główna Składowa 1 ({var_ratio[0]*100:.1f}% wariancji)')
plt.ylabel(f'Główna Składowa 2 ({var_ratio[1]*100:.1f}% wariancji)')
plt.grid(True, linestyle='--', alpha=0.6)
plt.legend(title='Typ nowotworu')
plt.tight_layout()
plt.show()

# =======================================================================================================================
# ZADANIE_3

digits = load_digits()
X = digits.data  # 1797 przykładów, 64 cechy (piksele 8x8)
y = digits.target # Etykiety: cyfry od 0 do 9

# n_components=2 2 składowe główne - wykres 2D.
# random_state=42 zapewnia powtarzalność wyników
tsne = TSNE(n_components=2, random_state=42)
X_tsne = tsne.fit_transform(X)

df_tsne = pd.DataFrame(data=X_tsne, columns=['Wymiar 1', 'Wymiar 2'])
df_tsne['Cyfra'] = y
df_tsne['Cyfra'] = df_tsne['Cyfra'].astype(str)

cyfry_kolejnosc = [str(i) for i in range(10)]

plt.figure(figsize=(10, 7))

# Rysowanie z Matplotlib z paletą tab10
cmap = plt.get_cmap('tab10')
for i, cyfra in enumerate(cyfry_kolejnosc):
    subset = df_tsne[df_tsne['Cyfra'] == cyfra]
    plt.scatter(
        subset['Wymiar 1'],
        subset['Wymiar 2'],
        color=cmap(i),
        label=cyfra,
        alpha=0.8,
        edgecolors='w',
        s=50
    )

plt.title('Redukcja wymiarowości t-SNE - Zestaw danych Digits (64D -> 2D)', fontsize=15)
plt.xlabel('t-SNE Wymiar 1', fontsize=12)
plt.ylabel('t-SNE Wymiar 2', fontsize=12)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend(title='Cyfra', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.tight_layout()
plt.show()

# =======================================================================================================================
# ZADANIE_4

print("Pobieranie/wczytywanie danych LFW...")
lfw_people = fetch_lfw_people(min_faces_per_person=10, resize=0.4)

X = lfw_people.data
n_samples, h, w = lfw_people.images.shape

print(f"Liczba próbek: {n_samples}")
print(f"Wymiary pojedynczego zdjęcia: {h} x {w} pikseli")
print(f"Liczba cech (wymiarów) przed redukcją: {X.shape[1]}")

n_components = 16
print(f"Rozpoczęcie analizy NMF ({n_components} składowych)...")

nmf = NMF(n_components=n_components, random_state=42, init='nndsvda', max_iter=500)
nmf.fit(X)

components = nmf.components_

fig, axes = plt.subplots(4, 4, figsize=(10, 10),
                         subplot_kw={'xticks': [], 'yticks': []},
                         gridspec_kw=dict(hspace=0.1, wspace=0.1))

fig.suptitle('Składowe bazowe wykryte przez algorytm NMF', fontsize=16)

for i, ax in enumerate(axes.flat):
    comp_image = components[i].reshape((h, w))
    ax.imshow(comp_image, cmap='gray')
    ax.set_title(f'Cecha {i + 1}', fontsize=10)

plt.show()

# =======================================================================================================================
# ZADANIE_5

wine = load_wine()
X = wine.data
y = wine.target
target_names = wine.target_names

print(f'Kształt oryginalnych danych: {X.shape}')

scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

svd_test = TruncatedSVD(n_components=12, random_state=42)
svd_test.fit(X_scaled)

explained_variance = svd_test.explained_variance_ratio_
cumulative_variance = np.cumsum(explained_variance)

optimal_components = np.argmax(cumulative_variance >= 0.95) + 1
variance_at_optimal = cumulative_variance[optimal_components - 1] * 100

print(f"Optymalna liczba komponentów dla min. 95% wariancji: {optimal_components}")
print(f"Wyjaśniona wariancja dla {optimal_components} komponentów: {variance_at_optimal:.2f}%")

svd_optimal = TruncatedSVD(n_components=optimal_components, random_state=42)
X_reduced = svd_optimal.fit_transform(X_scaled)

print(f"Kształt danych po redukcji SVD: {X_reduced.shape}")

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 6))

# Panel 1: Skumulowana wariancja
ax1.plot(range(1, 13), cumulative_variance, marker='o', linestyle='-', color='b')
ax1.axhline(y=0.95, color='r', linestyle='--', label='Próg 95% wariancji')
ax1.axvline(x=optimal_components, color='g', linestyle='--', label=f'Wybrano {optimal_components} komponentów')
ax1.set_title('Skumulowana wyjaśniona wariancja przez komponenty SVD', fontsize=12)
ax1.set_xlabel('Liczba komponentów SVD')
ax1.set_ylabel('Skumulowana wariancja')
ax1.set_xticks(range(1, 13))
ax1.grid(True, alpha=0.5)
ax1.legend()

# Panel 2: Wizualizacja z Matplotlib
df_svd = pd.DataFrame(data=X_reduced[:, :2], columns=['SVD Komponent 1', 'SVD Komponent 2'])
df_svd['Odmiana Wina'] = [target_names[i] for i in y]

colors_zad5 = ['#1f77b4', '#ff7f0e', '#2ca02c']
for i, target_name in enumerate(target_names):
    subset = df_svd[df_svd['Odmiana Wina'] == target_name]
    ax2.scatter(
        subset['SVD Komponent 1'],
        subset['SVD Komponent 2'],
        color=colors_zad5[i],
        label=target_name,
        alpha=0.8,
        edgecolors='w',
        s=80
    )

ax2.set_title(f'Rozkład odmian wina w przestrzeni 2D (SVD 1 vs SVD 2)', fontsize=12)
ax2.set_xlabel(f'SVD Komponent 1 ({explained_variance[0]*100:.1f}% wariancji)')
ax2.set_ylabel(f'SVD Komponent 2 ({explained_variance[1]*100:.1f}% wariancji)')
ax2.grid(True, linestyle='--', alpha=0.6)
ax2.legend(title='Klasa wina')
plt.tight_layout()
plt.show()