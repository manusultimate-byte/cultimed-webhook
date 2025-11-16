
# ========================================
# CULTIMED INSTAGRAM WEBHOOK SERVER
# Respuestas automáticas instantáneas con IA
# ========================================

from flask import Flask, request, jsonify
import requests
import os
from datetime import datetime

app = Flask(__name__)

# ========================================
# CONFIGURACIÓN
# ========================================

# Instagram
VERIFY_TOKEN = os.environ.get('VERIFY_TOKEN', 'cultimed_webhook_token_2025')
PAGE_ACCESS_TOKEN = os.environ.get('PAGE_ACCESS_TOKEN', '')  # Obtener de Meta

# Composio/Rube
RECIPE_ID = 'rcp_tFAsyTgVofiT'
COMPOSIO_API_KEY = os.environ.get('COMPOSIO_API_KEY', '')  # Tu API key
COMPOSIO_ENDPOINT = f'https://backend.composio.dev/api/v1/cli/recipe-execute/{RECIPE_ID}'

# Instagram API
INSTAGRAM_API_URL = 'https://graph.instagram.com/v21.0/me/messages'

# ========================================
# VERIFICACIÓN DEL WEBHOOK (Setup inicial)
# ========================================

@app.route('/webhook/instagram', methods=['GET'])
def verify_webhook():
    """
    Facebook/Instagram llama esto para verificar el webhook
    """
    mode = request.args.get('hub.mode')
    token = request.args.get('hub.verify_token')
    challenge = request.args.get('hub.challenge')

    if mode == 'subscribe' and token == VERIFY_TOKEN:
        print(f'✅ Webhook verificado exitosamente')
        return challenge, 200
    else:
        print(f'❌ Verificación fallida')
        return 'Forbidden', 403

# ========================================
# RECEPCIÓN DE MENSAJES
# ========================================

@app.route('/webhook/instagram', methods=['POST'])
def receive_message():
    """
    Instagram envía notificación cada vez que llega un mensaje nuevo
    """
    try:
        data = request.json
        print(f'[{datetime.utcnow().isoformat()}] 📨 Webhook recibido')

        # Validar estructura
        if 'entry' not in data:
            return 'OK', 200

        for entry in data['entry']:
            if 'messaging' not in entry:
                continue

            for messaging_event in entry['messaging']:
                # Extraer datos del mensaje
                sender_id = messaging_event.get('sender', {}).get('id')
                recipient_id = messaging_event.get('recipient', {}).get('id')

                # Verificar que sea un mensaje (no otros eventos)
                if 'message' not in messaging_event:
                    continue

                message_data = messaging_event['message']
                message_text = message_data.get('text', '')
                message_id = message_data.get('mid')

                # Ignorar mensajes sin texto
                if not message_text:
                    continue

                print(f'[{datetime.utcnow().isoformat()}] 💬 Mensaje de {sender_id}: {message_text[:50]}...')

                # Procesar mensaje con el bot
                process_and_respond(sender_id, message_text)

        return 'OK', 200

    except Exception as e:
        print(f'[{datetime.utcnow().isoformat()}] ❌ Error: {str(e)}')
        return 'OK', 200  # Siempre retornar 200 para que Instagram no reintente

# ========================================
# PROCESAMIENTO CON IA Y RESPUESTA
# ========================================

def process_and_respond(sender_id, message_text):
    """
    1. Ejecuta el bot AI (recipe)
    2. Obtiene respuesta generada
    3. Envía respuesta por Instagram
    """
    try:
        print(f'[{datetime.utcnow().isoformat()}] 🤖 Ejecutando bot AI...')

        # 1. Llamar al recipe (sistema AI)
        response = requests.post(
            COMPOSIO_ENDPOINT,
            headers={
                'Content-Type': 'application/json',
                'X-API-Key': COMPOSIO_API_KEY
            },
            json={
                'canal': 'instagram',
                'usuario_id': sender_id,
                'mensaje': message_text
            },
            timeout=30
        )

        if response.status_code != 200:
            raise Exception(f'Recipe error: {response.status_code} - {response.text}')

        result = response.json()
        bot_response = result.get('respuesta', 'Hola, gracias por tu mensaje 🌿')

        print(f'[{datetime.utcnow().isoformat()}] ✅ Respuesta generada: {bot_response[:50]}...')

        # 2. Enviar respuesta por Instagram
        send_instagram_message(sender_id, bot_response)

        # 3. Si necesita enviar PDF
        if result.get('requiere_envio_pdf') and result.get('pdf_url'):
            send_instagram_message(sender_id, f'📄 Aquí está tu documento: {result["pdf_url"]}')

        print(f'[{datetime.utcnow().isoformat()}] ✅ Mensaje enviado exitosamente')

    except Exception as e:
        print(f'[{datetime.utcnow().isoformat()}] ❌ Error procesando: {str(e)}')
        # Enviar mensaje de error genérico
        send_instagram_message(
            sender_id, 
            'Disculpa, tuve un problema técnico. Por favor intenta de nuevo en un momento 🌿'
        )

# ========================================
# ENVÍO DE MENSAJE POR INSTAGRAM
# ========================================

def send_instagram_message(recipient_id, message_text):
    """
    Envía mensaje de texto por Instagram usando Graph API
    """
    try:
        response = requests.post(
            INSTAGRAM_API_URL,
            params={'access_token': PAGE_ACCESS_TOKEN},
            json={
                'recipient': {'id': recipient_id},
                'message': {'text': message_text}
            },
            timeout=10
        )

        if response.status_code != 200:
            raise Exception(f'Instagram API error: {response.status_code} - {response.text}')

        return response.json()

    except Exception as e:
        print(f'[{datetime.utcnow().isoformat()}] ❌ Error enviando mensaje: {str(e)}')
        raise

# ========================================
# HEALTH CHECK
# ========================================

@app.route('/health', methods=['GET'])
def health_check():
    return jsonify({
        'status': 'healthy',
        'service': 'Cultimed Instagram Webhook',
        'timestamp': datetime.utcnow().isoformat()
    }), 200

@app.route('/', methods=['GET'])
def home():
    return '''
    <html>
        <head><title>Cultimed Instagram Webhook</title></head>
        <body style="font-family: Arial; padding: 50px; text-align: center;">
            <h1>🌿 Cultimed Instagram Webhook</h1>
            <p>Sistema de respuestas automáticas activo</p>
            <p>Powered by Rube AI</p>
        </body>
    </html>
    '''

# ========================================
# INICIO DEL SERVIDOR
# ========================================

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    print(f'\n🚀 Cultimed Webhook Server iniciando en puerto {port}...')
    print(f'📱 Instagram webhook: /webhook/instagram')
    print(f'🏥 Health check: /health')
    print(f'\n✅ Servidor listo para recibir mensajes\n')

    app.run(host='0.0.0.0', port=port, debug=False)
