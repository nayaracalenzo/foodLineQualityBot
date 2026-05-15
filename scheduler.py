import schedule
import time
import logging
from main import main
from gerador_csv import gerar_csv_producao

logging.basicConfig(
    filename="logs/automacao.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    encoding="utf-8"
)

def executar_bot():
  logging.info("Bot agendado iniciado às 17h")

  caminho_csv = gerar_csv_producao()
  main(caminho_csv)

  logging.info("Bot agendado finalizado")

# schedule.every(1).minutes.do(executar_bot)
schedule.every().day.at("17:00").do(executar_bot)

print("Bot ativo. Aguardando execução diária às 17:00...")

while True:
    schedule.run_pending()
    time.sleep(60)