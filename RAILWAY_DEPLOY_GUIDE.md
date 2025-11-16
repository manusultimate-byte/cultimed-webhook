# 🚀 GUÍA DE DESPLIEGUE EN RAILWAY

## ¿Qué es Railway?
Railway es una plataforma que te permite desplegar aplicaciones gratis con SSL incluido.
Perfecto para webhooks de Instagram.

---

## PASO 1: Crear cuenta en Railway

1. Ve a: https://railway.app
2. Click en "Start a New Project"
3. Inicia sesión con GitHub (gratis)

---

## PASO 2: Desplegar el webhook

### Opción A: Desde GitHub (Recomendado)

1. **Sube estos archivos a un repositorio de GitHub:**
   - webhook_server.py
   - requirements.txt
   - Procfile

2. **En Railway:**
   - Click en "New Project"
   - Selecciona "Deploy from GitHub repo"
   - Elige tu repositorio
   - ¡Listo! Railway lo despliega automáticamente

### Opción B: Desde CLI

```bash
# Instalar Railway CLI
npm i -g @railway/cli

# Login
railway login

# Inicializar proyecto
railway init

# Desplegar
railway up
```

---

## PASO 3: Configurar variables de entorno

En Railway, ve a tu proyecto → Variables:

```
VERIFY_TOKEN=cultimed_webhook_token_2025
PAGE_ACCESS_TOKEN=[tu_token_de_meta]
COMPOSIO_API_KEY=[tu_api_key_de_composio]
```

### ¿Cómo obtener PAGE_ACCESS_TOKEN?

1. Ve a: https://developers.facebook.com
2. Selecciona tu app de Instagram
3. Graph API Explorer → Get Token → Get Page Access Token
4. Copia el token

### ¿Cómo obtener COMPOSIO_API_KEY?

1. Ve a: https://app.composio.dev/settings/api-keys
2. Copia tu API Key

---

## PASO 4: Obtener la URL de tu webhook

Railway te da una URL automática tipo:
```
https://tu-proyecto.up.railway.app
```

Tu webhook estará en:
```
https://tu-proyecto.up.railway.app/webhook/instagram
```

---

## PASO 5: Configurar webhook en Meta/Facebook

1. Ve a: https://developers.facebook.com
2. Tu app → Instagram → Webhooks
3. Click en "Add Callback URL"

**Callback URL:**
```
https://tu-proyecto.up.railway.app/webhook/instagram
```

**Verify Token:**
```
cultimed_webhook_token_2025
```

4. Click en "Verify and Save"

5. En "Webhook Fields", subscribe a:
   - ✅ messages
   - ✅ messaging_postbacks (opcional)

6. ¡Listo! Webhook configurado

---

## PASO 6: Probar el webhook

1. Envía un mensaje a tu Instagram: "hola"
2. Deberías recibir respuesta en < 2 segundos
3. Verifica logs en Railway → Deployments → View Logs

---

## ALTERNATIVAS A RAILWAY

Si Railway no funciona, puedes usar:

### Render.com (Gratis)
- URL: https://render.com
- Proceso similar
- Incluye SSL gratis

### Heroku (Gratis con límites)
- URL: https://heroku.com
- Proceso similar
- 550 horas gratis/mes

### Fly.io (Gratis)
- URL: https://fly.io
- Muy rápido
- Gratis hasta 3 apps

---

## TROUBLESHOOTING

### Error: "Webhook verification failed"
**Solución:** Verifica que VERIFY_TOKEN sea exactamente igual en Railway y Meta

### Error: "This message is sent outside of allowed window"
**Solución:** Normal, solo puedes responder mensajes recientes (< 24h)

### Error: "Invalid OAuth token"
**Solución:** Regenera PAGE_ACCESS_TOKEN en Facebook Developers

### No recibo mensajes en el webhook
**Solución:** 
1. Verifica que webhook esté subscrito a "messages"
2. Revisa logs en Railway
3. Prueba el endpoint: https://tu-url.railway.app/health

---

## MONITOREO

### Ver logs en tiempo real:
```bash
railway logs
```

### Health check:
```
https://tu-proyecto.up.railway.app/health
```

Debería responder:
```json
{
  "status": "healthy",
  "service": "Cultimed Instagram Webhook",
  "timestamp": "2025-11-15T23:45:00Z"
}
```

---

## COSTOS

**Railway Free Tier:**
- ✅ $5 USD de crédito gratis/mes
- ✅ Suficiente para ~10,000 mensajes/mes
- ✅ SSL incluido
- ✅ No requiere tarjeta de crédito

**Si excedes:**
- Pagar solo lo que usas (~$0.000002 por segundo)
- O migrar a Render/Fly.io gratis

---

¡Tu webhook está listo! 🎉
