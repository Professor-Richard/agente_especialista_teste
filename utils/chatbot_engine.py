responses = {
    'phishing': 'Possível tentativa de phishing. Nunca informe senhas ou dados bancários.',

    'malware': 'Seu caso indica possível malware. Utilize antivírus atualizado.',

    'ransomware': 'Possível ransomware detectado. Faça backup regularmente e evite links suspeitos.',

    'wifi': 'Evite utilizar redes Wi-Fi públicas sem VPN.',

    'senha': 'Utilize senhas fortes com letras, números e símbolos.'
}


def get_response(category):
    return responses.get(category, 'Não consegui identificar o problema com precisão.')