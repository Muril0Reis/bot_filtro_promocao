import os
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, MessageHandler, filters

# === CONFIGURAÇÕES ===
BOT_TOKEN = os.environ.get("BOT_TOKEN") 
CANAL = os.environ.get("CANAL", "@lobaopromo")
KEYWORDS = ["insider", "t-shirt", "camiseta tech", "2 por 100"]

USER_ID_INT = None 

# === LÓGICA ===
async def monitorar(update: Update, context: ContextTypes.DEFAULT_TYPE):
    global USER_ID_INT
    
    if not USER_ID_INT:
        print("ERRO: ID do Usuário não está disponível. Alerta não enviado.")
        return

    if update.channel_post:
        msg = update.channel_post.text.lower() if update.channel_post.text else ""
        
        if any(k in msg for k in KEYWORDS):
            texto = f"🔥 Promoção encontrada no {CANAL}:\n\n{update.channel_post.text}"
            await context.bot.send_message(chat_id=USER_ID_INT, text=texto)

def main():
    global USER_ID_INT

    # 1. VERIFICAÇÃO CRÍTICA DO TOKEN
    if not BOT_TOKEN:
        print("ERRO CRÍTICO: BOT_TOKEN não está configurado. Verifique as variáveis de ambiente.")
        return

    # 2. CONVERSÃO CRÍTICA DO ID DO USUÁRIO
    user_id_str = os.environ.get("SEU_ID") 
    if not user_id_str:
        print("ERRO CRÍTICO: Variável SEU_ID não encontrada. Configure o nome correto.")
        return
        
    try:
        USER_ID_INT = int(user_id_str)
    except ValueError:
        print(f"ERRO CRÍTICO: O valor '{user_id_str}' em SEU_ID não é um número válido.")
        return

    # 3. CRIA E INICIA APLICAÇÃO
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    
    # SOLUÇÃO PARA O CONFLITO (Chama a função delete_webhook() antes de iniciar)
    # Isso garante que não há conexões antigas ativas, resolvendo o erro 'Conflict'
    import asyncio
    asyncio.run(app.bot.delete_webhook())
    
    app.add_handler(MessageHandler(filters.UpdateType.CHANNEL_POST, monitorar))
    
    print("✅ Bot rodando... monitorando promoções do canal.")
    
    # Rodar o polling sem argumentos para evitar o TypeError
    app.run_polling() 

if __name__ == "__main__":
    main()
    