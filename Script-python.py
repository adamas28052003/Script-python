import requests
from bs4 import BeautifulSoup
from concurrent.futures import ThreadPoolExecutor
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

# Liste des URLs des offres d'emploi
urls = [
    "https://www.itmafrica.com/fr/cd",
    # Ajoute ici d'autres liens d'offres d'emploi
]

def fetch_job_titles(url):
    """Récupère tous les titres <h2> d'une page donnée"""
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
    except requests.exceptions.RequestException as e:
        return f"Erreur pour {url} : {e}"
    
    soup = BeautifulSoup(response.text, "lxml")
    titles = soup.find_all("h2")
    if not titles:
        return f"Aucun titre trouvé sur {url}"
    
    result = f"Offres pour {url}:\n"
    for i, title in enumerate(titles, 1):
        result += f"{i}. {title.text.strip()}\n"
    return result

def send_email(sender_email, sender_password, receiver_email, subject, body):
    """Envoie un email avec le compte-rendu"""
    message = MIMEMultipart()
    message["From"] = sender_email
    message["To"] = receiver_email
    message["Subject"] = subject
    message.attach(MIMEText(body, "plain"))

    try:
        with smtplib.SMTP("smtp.gmail.com", 587) as server:
            server.starttls()
            server.login(sender_email, sender_password)
            server.send_message(message)
        print("Email envoyé avec succès !")
    except Exception as e:
        print("Erreur lors de l'envoi de l'email :", e)

def main():
    report = ""
    # Utilisation de ThreadPoolExecutor pour requêtes parallèles
    with ThreadPoolExecutor(max_workers=5) as executor:
        results = executor.map(fetch_job_titles, urls)

    for res in results:
        report += res + "\n" + "-"*50 + "\n"

    sender_email = "adresse@gmail.com"
    sender_password = "mot_passe_application"
    receiver_email = "adresse@gmail.com"
    
    send_email(
        sender_email, 
        sender_password, 
        receiver_email,
        "Compte-rendu des offres d'emploi",
        report
    )

if __name__ == "__main__":
    main()
