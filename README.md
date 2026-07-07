# Projeto-MongoDB
Projeto de Sistemas Distribuidos apresentado em sala, cujo objetivo consiste em apresentar o SGBD NoSQL MongoDB aplicado em sisteams distribuidos. Expecificamente, o projeto apresenta uma simulação de sistema distribuido utilizando containers Docker, com o objetivo principal de demonstrar a aplicação de tal sistema com o uso de MongoDB e seu recurso de replicação de bancos (onde os BDs distribuidos criados consistem em clones de um mesmo banco de dados), Além de demonstrar a redundancia oferecida pela aplicação deste recurso, através de uma falha proposital a qual pode ser ativada por meio da interface web presente no sistema.

## Estrutura do Sistema distribuido:

<img width="1326" height="625" alt="Captura de tela de 2026-07-06 21-28-42" src="https://github.com/user-attachments/assets/42cd6d0d-7055-410e-bdb5-2e8467c294b4" />

  - O servidor primário consiste no servidor original que armazena os dados e no qual todos se baseiam;
  - Os servidores secundários atuam como backup pro primário, copiando seu conteudo e quaisquer atualizações que ocorrerem;
  - O servidor arbitro não armazena nada, existindo apenas para auxiliar na eleição de um novo servidor primário entre os secundários no caso do primário original falhar.

## Tecnologias utilizadas:

 - Docker;
 - Flask e Flask-cors;
 - Mongopy;
 - Python;
 - JavaScript;
 - HTML;
 - CSS.

## Como configurar:
**OBS:** O sistema foi originalmente projetado e testado em um dispositívo utilizando sistema operacional Linux (Linux Mint 22.3) por meio do ambiente de desenvolvimento VSCode.

Após baixar o código do sistema em seu ambiente de desenvolvimeto, deve-se preparar o ambiente virtual venv, o qual já vem inserido no Python. O venv possui duas formas de preparo dependendo se está sendo utilizado um sistema Linux ou Python. Abaixo, encontram-se as instruçoes para ambos:

### Windows
No seu ambiente, abra o terminal e certifiquisse de que está interagindo com a pasta raiz do sistema (projeto-MongoDB). Em seguida, insira no terminal:

```bash
python -m venv venv
```
Após isso, insira o código abaixo para ativar o ambiente virtual venv, devendo aparecer (venv) escrito em seu terminal quando for ativado:

```bash
venv\Scripts\activate.bat
```

### Linux
No seu ambiente, abra o terminal e certifiquisse de que está interagindo com a pasta raiz do sistema (projeto-MongoDB). Em seguida, insira no terminal:

```bash
python3 -m venv venv
```
Após isso, insira o código abaixo para ativar o ambiente virtual venv, devendo aparecer (venv) escrito em seu terminal quando for ativado:

```bash
source venv/bin/activate
```

### Desativar venv
Em ambos os casos, você pode desativar o venv usando o seguinte comando no terminal:

```bash
deactivate
```

## Bibliotecas
Para instalar as bibliotecas utilizadas no sistema, utilize o comando abaixo no terminal:

```bash
pip install flask pymongo flask-cors
```

## Iniciar containers Docker
Para iniciar os containers Docker que serão usados para simular o sistema distribuido, utilize o comando abaixo:

```bash
docker compose up -d
```
Você pode verificar se os contairers estão funcionando corretamente utilizando o comando abaixo

```bash
docker compose ps
```

Para parar os containers do Docker, utilize este comando:

```bash
docker compose down
```
Caso você deseje apagar o conetudo presente nos containers junto a sua parada, adicione o comando -v, da segunte maneira:

```bash
docker compose down -v
```

## Configurar replicação

```bash
docker exec -it mongo1 mongosh
```

```bash
rs.initiate({
  _id: "rs0",
  members: [
    { _id: 0, host: "mongo1:27017", priority: 1 },
    { _id: 1, host: "mongo2:27017", priority: 1 },
    { _id: 2, host: "mongo3:27017", priority: 1 },
    { _id: 3, host: "arbiter:27017", arbiterOnly: true }
  ]
})
```
verifique { ok: 1 }

```bash
rs.status()
```

```bash
exit
```

```bash
docker compose restart backend
```

## Popular banco MongoDB
```bash
docker exec -it backend python seed.py
```
## Acessar interface


<http://localhost:5000/> ou <http://127.0.0.1:5000/>

<img width="1919" height="897" alt="Captura de tela de 2026-07-06 21-56-34" src="https://github.com/user-attachments/assets/d97a7506-e934-4216-9744-d28e68f881ae" />
