Voici un fichier **README.md** complet et professionnel pour votre application Streamlit.

# 📈 Trigger Order Calculator

Un outil interactif développé avec **Streamlit** pour calculer automatiquement les prix de prise de profit (*Take Profit*) et les prix de déclenchement (*Trigger Price*) basés sur un prix pivot et un ratio de trading.

## ✨ Fonctionnalités

*   **Calcul de Take Profit** : Détermine le prix de vente cible et le nombre de tokens à vendre pour réaliser un bénéfice basé sur un pourcentage donné.
*   **Calcul de Trigger Price** : Calcule le prix d'achat de déclenchement (souvent utilisé pour les ordres stop-loss ou d'entrée) et le nombre de tokens à acheter.
*   **Interface Intuitive** : Saisie simplifiée du nombre de tokens, du prix pivot et du ratio en pourcentage.
*   **Temps Réel** : Résultats affichés instantanément après calcul.

## 🚀 Installation

Assurez-vous d'avoir Python installé sur votre machine.

1.  **Cloner le projet ou créer un fichier** `app.py` avec le code source.
2.  **Installer les dépendances** :
    Créez un fichier `requirements.txt` contenant :
    ```text
    streamlit
    ```
    Puis exécutez :
    ```bash
    pip install -r requirements.txt
    ```

## 💻 Utilisation

Lancez l'application Streamlit avec la commande suivante :

```bash
streamlit run trigger_order_calculator.py
```

Une fois lancé, ouvrez votre navigateur à l'adresse indiquée (généralement `http://localhost:8501`).

### Mode d'emploi
1.  Entrez le **nombre de tokens** que vous souhaitez trader.
2.  Définissez le **prix pivot** (prix actuel ou prix d'entrée).
3.  Indiquez le **ratio de trading** en pourcentage (ex: 5 pour 5%).
4.  Cliquez sur **Calculate** pour voir les résultats :
    *   *Take profit price* : Prix cible pour vendre.
    *   *Number of token to sell* : Quantité à vendre à ce prix.
    *   *Trigger price* : Prix de déclenchement pour acheter ou se protéger.
    *   *Number of token to buy* : Quantité estimée à ce niveau.

## 🧮 Logique de Calcul

L'application utilise les formules suivantes :

*   **Take Profit** :
    $$ \text{Prix Cible} = \text{Prix Pivot} + (\text{Prix Pivot} \times \frac{\text{Ratio}}{100}) $$
*   **Trigger Price** :
    $$ \text{Prix Déclenchement} = \text{Prix Pivot} - (\text{Prix Pivot} \times \frac{\text{Ratio}}{100}) $$

*Note : Les calculs de quantité de tokens (`sell` et `buy`) sont dérivés de la valeur totale du trade divisée par le nouveau prix unitaire.*

## 📄 Structure du projet

```text
.
├── app.py              # Code source principal de l'application
├── requirements.txt    # Dépendances Python
└── README.md           # Ce fichier
```

## ⚠️ Avertissement

Cet outil est fourni à titre éducatif et informatif uniquement. Les calculs financiers comportent des risques. Vérifiez toujours les résultats avant d'exécuter des ordres réels sur les marchés financiers.

## 🤝 Contribuer

Les contributions sont les bienvenues ! N'hésitez pas à ouvrir une *issue* ou à soumettre une *pull request* pour améliorer les fonctionnalités ou corriger des bugs.


