import os
from pathlib import Path

import pandas as pd
from twilio.rest import Client

META_VENDAS = 55_000


def criar_cliente_twilio() -> Client | None:
    account_sid = os.getenv("TWILIO_ACCOUNT_SID")
    auth_token = os.getenv("TWILIO_AUTH_TOKEN")

    if not account_sid or not auth_token:
        return None

    return Client(account_sid, auth_token)


def main() -> None:
    arquivos_excel = sorted(Path(".").glob("*.xlsx"))

    if not arquivos_excel:
        print("Nenhum arquivo .xlsx foi encontrado na pasta atual.")
        return

    twilio_client = criar_cliente_twilio()
    twilio_to = os.getenv("TWILIO_TO")
    twilio_from = os.getenv("TWILIO_FROM")

    for arquivo in arquivos_excel:
        mes = arquivo.stem
        tabela_vendas = pd.read_excel(arquivo)

        if "Vendas" not in tabela_vendas.columns or "Vendedor" not in tabela_vendas.columns:
            print(
                f"Arquivo {arquivo.name} ignorado: colunas obrigatorias "
                f"'Vendas' e 'Vendedor' nao encontradas."
            )
            continue

        acima_meta = tabela_vendas[tabela_vendas["Vendas"] > META_VENDAS]
        if acima_meta.empty:
            continue

        vendedor = acima_meta.iloc[0]["Vendedor"]
        vendas = acima_meta.iloc[0]["Vendas"]
        mensagem = (
            f"No mes {mes} alguem bateu a meta. "
            f"Vendedor: {vendedor}, Vendas: {vendas}"
        )
        print(mensagem)

        if twilio_client and twilio_to and twilio_from:
            resultado = twilio_client.messages.create(
                to=twilio_to,
                from_=twilio_from,
                body=mensagem,
            )
            print(f"SMS enviado. SID: {resultado.sid}")
        else:
            print(
                "SMS nao enviado: configure TWILIO_ACCOUNT_SID, "
                "TWILIO_AUTH_TOKEN, TWILIO_TO e TWILIO_FROM."
            )


if __name__ == "__main__":
    main()
