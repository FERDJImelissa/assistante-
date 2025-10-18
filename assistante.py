import datetime
import webbrowser
import os

def assistante():
    print("🤖 Bonjour ! Je suis votre assistante virtuelle Python.")
    print("Tapez 'aide' pour voir les commandes disponibles.")
    
    while True:
        commande = input("👉 Vous : ").lower()
        
        if "heure" in commande:
            print("🕒 Il est :", datetime.datetime.now().strftime("%H:%M:%S"))
        elif "date" in commande:
            print("📅 Nous sommes le :", datetime.date.today())
        elif "ouvre youtube" in commande:
            webbrowser.open("https://www.youtube.com")
            print("🎬 Ouverture de YouTube...")
        elif "ouvre google" in commande:
            webbrowser.open("https://www.google.com")
            print("🌐 Ouverture de Google...")
        elif "aide" in commande:
            print("Commandes disponibles : heure, date, ouvre youtube, ouvre google, stop")
        elif "stop" in commande or "quitte" in commande:
            print("👋 À bientôt !")
            break
        else:
            print("❓ Je n'ai pas compris, tapez 'aide' pour la liste des commandes.")

if __name__ == "__main__":
    assistante()
