
from database import Base, engine, SessionLocal
from models import BotProduct

Base.metadata.create_all(bind=engine)

products = [
    {
        "name": "Bot de Ticket",
        "slug": "bot-ticket",
        "price": 9.90,
        "description": "Sistema de atendimento por tickets para Discord.",
        "features": [
            "Abertura de tickets por botão",
            "Atendimento privado",
            "Fechamento de tickets",
            "Painel de configuração"
        ]
    },
    {
        "name": "Bot de Cargos",
        "slug": "bot-cargos",
        "price": 5.90,
        "description": "Sistema para organizar e entregar cargos no Discord.",
        "features": [
            "Cargos por botões",
            "Painel de cargos",
            "Configuração de permissões"
        ]
    },
    {
        "name": "Bot de Moderação",
        "slug": "bot-moderacao",
        "price": 9.90,
        "description": "Ferramentas de administração e moderação.",
        "features": [
            "Sistema de avisos",
            "Comandos de moderação",
            "Registro de ações"
        ]
    },
    {
        "name": "Bot de Boas-vindas",
        "slug": "bot-boas-vindas",
        "price": 5.90,
        "description": "Recepcione automaticamente novos membros.",
        "features": [
            "Mensagens personalizadas",
            "Configuração de boas-vindas",
            "Canal configurável"
        ]
    },
    {
        "name": "Bot de Economia",
        "slug": "bot-economia",
        "price": 12.90,
        "description": "Sistema de economia e atividades para servidores.",
        "features": [
            "Saldo de usuários",
            "Comandos de economia",
            "Ranking"
        ]
    },
    {
        "name": "Bot de Música",
        "slug": "bot-musica",
        "price": 9.90,
        "description": "Bot para recursos de música no Discord.",
        "features": [
            "Comandos de música",
            "Controles de reprodução",
            "Fila de músicas"
        ]
    },
    {
        "name": "Bot de Logs",
        "slug": "bot-logs",
        "price": 5.90,
        "description": "Registro de atividades do servidor.",
        "features": [
            "Registro de eventos",
            "Canal de logs configurável",
            "Histórico de atividades"
        ]
    },
    {
        "name": "Bot de Sugestões",
        "slug": "bot-sugestoes",
        "price": 4.90,
        "description": "Receba e organize sugestões da comunidade.",
        "features": [
            "Envio de sugestões",
            "Votação",
            "Painel de sugestões"
        ]
    },
    {
        "name": "Bot de Sorteios",
        "slug": "bot-sorteios",
        "price": 5.90,
        "description": "Gerencie sorteios no Discord.",
        "features": [
            "Criar sorteios",
            "Participação por botão",
            "Seleção de ganhadores"
        ]
    },
    {
        "name": "Bot de Verificação",
        "slug": "bot-verificacao",
        "price": 7.90,
        "description": "Sistema de verificação de membros.",
        "features": [
            "Verificação por botão",
            "Entrega de cargo",
            "Canal configurável"
        ]
    }
]

db = SessionLocal()

try:
    for item in products:
        existing = (
            db.query(BotProduct)
            .filter(BotProduct.slug == item["slug"])
            .first()
        )

        if existing:
            continue

        product = BotProduct(
            name=item["name"],
            slug=item["slug"],
            price=item["price"],
            description=item["description"],
            features=item["features"],
            billing_period="monthly",
            active=True
        )

        db.add(product)

    db.commit()
    print("BOT STORE inicializado com sucesso!")

finally:
    db.close()
