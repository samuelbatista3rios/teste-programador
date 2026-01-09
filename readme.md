# Teste Técnico – Programador Sênior (Node.js / React)

Este repositório contém a solução do teste técnico proposto. A ideia foi montar algo próximo do que eu faria no dia a dia: simples, funcional e fácil de entender, sem overengineering.

Não foquei em deixar tudo "perfeito", mas sim em entregar algo que funcione, seja legível e demonstre entendimento de arquitetura, microserviços e integrações.

---

## 📁 Estrutura do projeto

```
teste-senior/
├─ backend/            # Microserviço NestJS (GraphQL)
├─ operator/           # Operator Kubernetes (Python)
├─ backup/             # Script de backup Aurora
├─ plantuml/           # Diagramas
├─ docker-compose.yml
└─ README.md
```

---

## 1) Diagrama de componentes

Arquivo:

```
plantuml/componentes.puml
```

O diagrama mostra a integração entre:

* React
* Redux Toolkit
* Apollo Client
* NestJS (GraphQL)
* PostgreSQL
* Redis
* RabbitMQ
* Kubernetes

A ideia foi representar o fluxo de ponta a ponta, desde o front até a infraestrutura.

---

## 2) Microserviço GraphQL (NestJS)

### Tecnologias usadas

* NestJS
* GraphQL (Apollo)
* PostgreSQL
* Redis

### O que ele faz

Foi criado um endpoint GraphQL:

```graphql
query {
  order(id: "123") {
    id
    status
    total
  }
}
```

Fluxo interno:

1. Recebe o ID do pedido
2. Verifica se existe no Redis
3. Se não existir, busca no banco
4. Salva no cache
5. Retorna a resposta

---

## Como rodar o projeto

### Subir a infraestrutura


docker-compose up -d


Isso sobe:

* PostgreSQL
* Redis
* RabbitMQ

### Subir o backend


cd backend
npm install
npm run start


A API fica disponível em:

👉 [http://localhost:3000/graphql](http://localhost:3000/graphql)

---

## Teste do cache

Execute a query duas vezes:

Na primeira:


buscando do banco


Na segunda:


buscando do cache


Isso comprova que o Redis está funcionando.

---

## 3) Operator Kubernetes

Foi criado um Operator simples em Python que monitora um CRD chamado `PaymentJob`.

Quando um recurso desse tipo é criado, o operator automaticamente cria um Job no cluster.

Arquivos:

```
operator/
├─ crd.yaml
├─ sample-paymentjob.yaml
└─ k8s_operator.py
```

### Como testar


kubectl apply -f operator/crd.yaml
python operator/k8s_operator.py


Em outro terminal:


kubectl apply -f operator/sample-paymentjob.yaml
kubectl get jobs


---

## 4) Script de backup Aurora

Arquivo:

```
backup/backup_aurora.py
```

O script:

* Cria snapshots do cluster
* Remove snapshots com mais de 30 dias

Observação:

> Script preparado para ambiente AWS real.
> Não executei localmente por não possuir credenciais AWS configuradas.

---

## 5) Saga – Cancelamento de transação

Fluxo modelado de forma conceitual:

```
Cliente → API → Order Service
Order → Payment → Banco
Banco → Payment → Order

Eventos:
- REFUND_OK
- ORDER_CANCELLED

Serviços impactados:
- Estoque
- Entrega

Se algum passo falhar:
- Evento compensatório é disparado
- Ações anteriores são revertidas (Saga Pattern)
```

---

## Checklist do teste

| Requisito               | Status |
| ----------------------- | ------ |
| Diagrama de componentes | ✅      |
| GraphQL order(id)       | ✅      |
| Cache Redis             | ✅      |
| Operator Kubernetes     | ✅      |
| Script de backup        | ✅      |
| Saga pattern            | ✅      |

---

## Considerações finais

Tentei manter o projeto o mais próximo possível de um cenário real, mas sem complicar demais. A ideia foi mostrar domínio dos conceitos pedidos no teste, organização de código e boas práticas.

Se fosse um projeto real, os próximos passos seriam:

* Autenticação
* Observabilidade (logs, métricas)
* CI/CD
* Deploy em Kubernetes
* Helm charts

---

Obrigado pela oportunidade.
