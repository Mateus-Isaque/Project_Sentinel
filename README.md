# COMPUTATIONAL-THINKING-USING-PYTHON

# Project Sentinel

## System of Environmental, Tracking and Natural Events Log

Project Sentinel é um sistema desenvolvido em Python para monitoramento ambiental e avaliação de riscos de alagamento.

O projeto permite o cadastro de usuários e localidades, análise de indicadores ambientais e geração de alertas com base em níveis de risco calculados a partir da quantidade de chuva e do índice de lixo da região monitorada.

## Funcionalidades

* Cadastro de usuários;
* Cadastro de localidades;
* Consulta de dados por CPF;
* Cálculo de risco de alagamento;
* Histórico de alertas;
* Emissão de alertas preventivos.

## Regras de Negócio

O cálculo de risco considera:

### Nível de Chuva

| Faixa          | Pontos |
| -------------- | ------ |
| 0 a 30 mm      | 1      |
| 31 a 70 mm     | 2      |
| Acima de 70 mm | 3      |

### Índice de Lixo

| Faixa     | Pontos |
| --------- | ------ |
| 0 a 3     | 1      |
| 4 a 7     | 2      |
| 8 ou mais | 3      |

### Classificação de Risco

| Pontuação | Risco |
| --------- | ----- |
| 2 a 3     | Baixo |
| 4 a 5     | Médio |
| 6         | Alto  |

## Tecnologias

* Python 3
* Estruturas de Dados
* Listas
* Dicionários
* Funções
* Condicionais
* Laços de Repetição

## Objetivo

Projeto acadêmico desenvolvido para aplicar conceitos de programação e modelagem de regras de negócio voltadas ao monitoramento ambiental e prevenção de eventos naturais.
