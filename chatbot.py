# ==================== NAFS CHATBOT - Python ====================
# Service Python simple avec reponses predefinies
# Installer: pip install flask flask-cors

from flask import Flask, request, jsonify
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=["https://therapie-maroc-frontend.vercel.app", "http://localhost:3000"])

# ==================== BASE DE CONNAISSANCES ====================
responses = {
    # Salutations
    "bonjour": "Bonjour ! Je suis l'assistant Nafs. Comment puis-je vous aider aujourd'hui ?",
    "salut": "Salut ! Je suis ici pour vous aider. Que voulez-vous savoir ?",
    "bonsoir": "Bonsoir ! Comment puis-je vous aider ?",
    "salam": "Wa alaykoum salam ! Comment puis-je vous aider ?",
    "hello": "Hello! How can I help you today?",

    # A propos de l'app
    "nafs": "Nafs est une plateforme marocaine de sante mentale en ligne. Elle connecte patients et therapeutes qualifies pour des seances video, messagerie et suivi d'humeur.",
    "application": "Nafs est une application de sante mentale qui permet de consulter un therapeute depuis chez vous, en francais, arabe ou darija.",
    "comment fonctionne": "Nafs fonctionne en 3 etapes : 1) Inscrivez-vous, 2) Choisissez un therapeute, 3) Envoyez une demande et commencez vos seances !",
    "gratuit": "L'inscription sur Nafs est gratuite. Les seances sont facturees selon le tarif du therapeute choisi.",

    # Inscription
    "inscrire": "Pour vous inscrire : 1) Cliquez sur S'inscrire, 2) Choisissez Patient ou Therapeute, 3) Remplissez le formulaire. C'est simple et rapide !",
    "inscription": "L'inscription prend moins de 2 minutes ! Allez sur la page S'inscrire et choisissez votre role.",
    "compte": "Pour creer un compte, cliquez sur S'inscrire en haut de la page. Choisissez Patient ou Therapeute selon votre profil.",
    "register": "To register, click on S'inscrire and choose your role: Patient or Therapeute.",

    # Connexion
    "connecter": "Pour vous connecter, cliquez sur Se connecter et entrez votre email et mot de passe.",
    "connexion": "La connexion se fait via l'email et le mot de passe choisis lors de l'inscription.",
    "mot de passe": "Si vous avez oublie votre mot de passe, contactez l'administrateur a admin@therapie-maroc.ma",
    "login": "To login, click Se connecter and enter your email and password.",

    # Therapeutes
    "therapeute": "Nos therapeutes sont tous verifies par notre equipe admin. Vous pouvez les filtrer par specialite, langue et prix.",
    "therapeutes": "Vous trouverez la liste des therapeutes dans la section Therapeutes. Chaque profil montre la specialite, les langues et le prix par seance.",
    "specialite": "Nos therapeutes couvrent plusieurs specialites : psychologie clinique, therapie cognitive, psychanalyse, therapie familiale et bien d'autres.",
    "tarif": "Les tarifs varient selon le therapeute. Vous pouvez voir le prix par seance sur chaque profil de therapeute.",
    "prix": "Chaque therapeute fixe son propre tarif. Les prix sont affiches sur leur profil en DH par seance.",

    # Demande de connexion
    "demande": "Pour contacter un therapeute : 1) Allez sur son profil, 2) Cliquez Envoyer une demande, 3) Attendez son acceptation.",
    "contacter": "Pour contacter un therapeute, visitez son profil et cliquez sur Envoyer une demande. Il recevra votre demande et pourra l'accepter.",
    "accepter": "Une fois votre demande acceptee par le therapeute, vous pourrez commencer a echanger des messages et planifier des seances.",

    # Messages
    "message": "Vous pouvez envoyer des messages a votre therapeute depuis la section Messages. La conversation est confidentielle.",
    "messages": "La messagerie est disponible apres acceptation de votre demande. Allez dans la section Messages pour commencer.",
    "chat": "Le chat avec votre therapeute est disponible dans la section Messages. Vos echanges sont prives et securises.",

    # Seances video
    "video": "Les seances video utilisent Jitsi Meet, une technologie gratuite et securisee. Cliquez sur Rejoindre pour commencer votre seance.",
    "seance": "Une seance video se fait via Jitsi Meet. Votre therapeute planifie la seance et vous recevez un lien pour la rejoindre.",
    "seances": "Vos seances sont visibles dans la section Seances. Cliquez sur Rejoindre pour demarrer une seance video.",
    "jitsi": "Nafs utilise Jitsi Meet pour les seances video. C'est gratuit, securise et ne necessite aucune installation.",
    "visio": "Les consultations video se font via Jitsi Meet. Assurez-vous d'avoir une bonne connexion internet et une camera.",

    # Humeur
    "humeur": "Le suivi d'humeur vous permet de noter votre etat quotidien de 1 a 10. Vous pouvez aussi noter vos emotions et ajouter des notes.",
    "suivi": "Le suivi d'humeur est disponible dans la section Humeur. Vous pouvez voir l'evolution de votre bien-etre avec des graphiques.",
    "graphique": "Les graphiques de suivi d'humeur vous montrent l'evolution de votre bien-etre sur 7 ou 30 jours.",

    # Langues
    "langue": "Nafs est disponible en francais, arabe et darija. Nos therapeutes parlent ces langues.",
    "arabe": "Plusieurs therapeutes sur Nafs parlent arabe. Filtrez par langue pour les trouver.",
    "darija": "Certains therapeutes parlent darija. Utilisez le filtre de langue pour les trouver facilement.",
    "francais": "Nafs est principalement disponible en francais. La plupart de nos therapeutes parlent francais.",

    # Confidentialite
    "confidentiel": "Toutes vos conversations et informations sur Nafs sont strictement confidentielles. Votre vie privee est notre priorite.",
    "prive": "Nafs garantit la confidentialite de toutes vos donnees et conversations. Seul votre therapeute a acces a vos echanges.",
    "securite": "Nafs utilise des technologies de securite avancees pour proteger vos donnees personnelles et medicales.",

    # Problemes techniques
    "probleme": "En cas de probleme technique, verifiez votre connexion internet. Si le probleme persiste, contactez admin@therapie-maroc.ma",
    "bug": "Si vous rencontrez un bug, veuillez contacter notre support a admin@therapie-maroc.ma en decrivant le probleme.",
    "erreur": "En cas d'erreur, essayez de rafraichir la page. Si le probleme continue, contactez notre support.",

    # Detresse emotionnelle
    "mal": "Je suis desole d'entendre que vous ne vous sentez pas bien. N'hesitez pas a consulter un de nos therapeutes. Vous n'etes pas seul(e).",
    "triste": "Je comprends que vous traversez une periode difficile. Nos therapeutes sont la pour vous aider. Prenez soin de vous.",
    "anxieux": "L'anxiete peut etre difficile a vivre. Nos therapeutes specialises peuvent vous aider. Voulez-vous trouver un therapeute ?",
    "deprime": "Je suis la pour vous ecouter. Nos therapeutes peuvent vous aider a traverser cette periode. Voulez-vous consulter ?",
    "aide": "Je suis ici pour vous aider ! Vous pouvez me poser des questions sur Nafs ou parler a un therapeute pour un soutien professionnel.",
    "stress": "Le stress peut impacter votre bien-etre. Nos therapeutes peuvent vous aider a mieux le gerer. Consultez notre liste de therapeutes.",

    # Admin
    "admin": "Pour contacter l'administration, envoyez un email a admin@therapie-maroc.ma",
    "contact": "Vous pouvez nous contacter a admin@therapie-maroc.ma. Notre equipe repond dans les 24 heures.",
    "support": "Notre support est disponible a admin@therapie-maroc.ma. Nous sommes la pour vous aider !",

    # Au revoir
    "merci": "De rien ! N'hesitez pas si vous avez d'autres questions. Prenez soin de vous !",
    "au revoir": "Au revoir ! Bonne journee et prenez soin de vous !",
    "bye": "Goodbye! Take care of yourself!",
    "bonne journee": "Merci ! Bonne journee a vous aussi !",
}

# Reponse par defaut
DEFAULT_RESPONSE = "Je ne suis pas sur de comprendre votre question. Vous pouvez me demander : comment s'inscrire, trouver un therapeute, contacter le support, ou comment fonctionnent les seances video."

# ==================== ROUTE CHATBOT ====================
@app.route('/chat', methods=['POST'])
def chat():
    try:
        data = request.json
        message = data.get('message', '').lower().strip()

        if not message:
            return jsonify({'response': 'Veuillez ecrire un message.'})

        # Chercher une reponse
        response = None
        for keyword, answer in responses.items():
            if keyword in message:
                response = answer
                break

        if not response:
            response = DEFAULT_RESPONSE

        return jsonify({
            'success': True,
            'response': response,
            'message': message
        })

    except Exception as e:
        return jsonify({'success': False, 'response': 'Une erreur est survenue.'}), 500

# ==================== HEALTH CHECK ====================
@app.route('/health', methods=['GET'])
def health():
    return jsonify({'status': 'healthy', 'service': 'Nafs Chatbot Python'})

# ==================== DEMARRAGE ====================
if __name__ == '__main__':
    import os
    port = int(os.getenv('PORT', 5000))
    app.run(host='0.0.0.0', port=port, debug=False)
