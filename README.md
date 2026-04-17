# Monitoramento de Vendas

Script em Python para monitorar planilhas mensais (`.xlsx`) e identificar vendedores que bateram a meta de vendas.  
Quando encontra um resultado acima da meta, o programa manda a mensagem SMS para um usuário determinado via Twilio.

## Como funciona

- Lê todos os arquivos `.xlsx` da pasta atual.
- Para cada arquivo, espera as colunas `Vendas` e `Vendedor`.
- Considera como meta o valor fixo `55_000`.
- Se houver vendas acima da meta, notifica no terminal.
- Se as credenciais do Twilio estiverem definidas, envia SMS com o resultado.

## Pré-requisitos

- Python 3.10+
- Dependências Python:
  - `pandas`
  - `twilio`
  - `openpyxl` (leitura de `.xlsx` no pandas)

## Configuração do Twilio (opcional)

Defina as variáveis de ambiente abaixo para habilitar envio de SMS:

- `TWILIO_ACCOUNT_SID`
- `TWILIO_AUTH_TOKEN`
- `TWILIO_TO` (número de destino)
- `TWILIO_FROM` (número Twilio remetente)

Se alguma delas não for definida, o script apenas mostra os alertas no terminal.

## Formato esperado das planilhas

Cada arquivo `.xlsx` deve conter, somente, as colunas:

- `Vendedor`
- `Vendas`

Arquivos sem essas colunas são ignorados.

## Exemplo de saída

```text
No mes janeiro alguem bateu a meta. Vendedor: Maria, Vendas: 62000
SMS enviado. SID: SMxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxxx
```

## Observações

- A meta está definida no código como `META_VENDAS = 55_000`.
- O script usa apenas o primeiro registro encontrado acima da meta em cada arquivo.
