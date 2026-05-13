# 🐿️ Squirrel Census Data Analysis  
Análise de dados do Central Park Squirrel Census usando Python e **pandas**.

## 📌 Objetivo  
O projeto analisa um ficheiro CSV contendo registos do *Central Park Squirrel Census* e produz um resumo com o número de esquilos por cor de pelagem. É uma introdução prática à **análise de dados** e ao uso de tabelas com pandas para transformar dados reais em informação estruturada.

---

## 📁 Dados utilizados  
O ficheiro **2018_Central_Park_Squirrel_Census_-_Squirrel_Data.csv** contém várias colunas sobre observações de esquilos, incluindo:

- Localização  
- Comportamentos  
- Cor da pelagem  
- Condições da observação  

O projeto utiliza especificamente a coluna **Primary Fur Color** para identificar e contar as cores existentes.

---

## 🔍 Funcionalidades

### **1. Leitura do dataset**
O programa carrega o ficheiro CSV e converte-o numa tabela estruturada para análise.  
### **2. Identificação das cores de pelagem**
Extrai todas as cores de pelagem registadas, removendo valores nulos e duplicados.

### **3. Contagem de esquilos por cor**
Conta quantos esquilos existem para cada cor identificada, criando um resumo estatístico simples. 

### **4. Exportação dos resultados**
Gera um novo ficheiro CSV (**squirrel_count.csv**) contendo:

- Cor da pelagem  
- Número de esquilos observados  

---

## 🧠 Aprendizagens  
Este projeto reforça conceitos essenciais de:

- Manipulação de ficheiros CSV  
- Estruturas tabulares com pandas  
- Limpeza e filtragem de dados  
- Extração de valores únicos  
- Contagem e agregação de informação  
- Exportação de resultados para novos ficheiros  