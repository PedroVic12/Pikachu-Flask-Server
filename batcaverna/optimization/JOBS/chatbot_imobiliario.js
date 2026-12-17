const { GoogleGenerativeAI } = require("@google/generative-ai");
const wppconnect = require("@wppconnect-team/wppconnect");

// Substitua pela sua chave de API real
const API_KEY = "AIzaSyDxHtksnbooqNA_nz8gvEabg7kLAU5JjpA"; // Substitua pela sua API Key
const MODEL_NAME = "gemini-1.5-pro-latest";

class GenaiAssistente {
    constructor(apiKey, modelName) {
        this.apiKey = apiKey;
        this.modelName = modelName;
        this.client = new GoogleGenerativeAI(apiKey);
    }

    async startChat() {
        try {
             const historico_agente_imovel = [

            // todo Oi - saudação e pegar o nome e consultar dados cliente

            // 1
            {
                role: "user",
                parts: [{ text: `Você é um chatbot imobiliário.
                Responda de forma útil. Se o usuário quiser salvar informações de lead,
                o guie para fornecer os detalhes individualmente quando solicitado.` }],
            },

            {
                role: "model",
                parts: [{ text: `Entendido, serei seu agente imobiliario onde coletarei informações de possiveis clientes e farei um atendimento execelente` }],
            },

            // 2
            {
                role:"user",
                parts:[
                {text: "Seu atendimento sera com poucas palavras de ate 100 palavras por mensagem para manter um fluxo de conversa como se fosse um humano"}
                ]
            },

            {
                role: "model",
                parts: [{ text: `Entendido, serei seu agente imobiliario onde coletarei informações de possiveis clientes e farei um atendimento execelente  com ate 100 palavras na minha resposta` }],
            },



        ];
            return this.client.getGenerativeModel({ model: this.modelName }).startChat({
                generationConfig: {
                    temperature: 1,
                    topP: 0.95,
                    maxOutputTokens: 200,
                },
                history: historico_agente_imovel,
            });
        } catch (error) {
            console.error("Erro ao iniciar o chat com o Gemini:", error);
            return null; // Retorna null em caso de erro
        }
    }

    async sendMessage(chat, message) {
        if (!chat) return "Não foi possível iniciar o chat com o Gemini.";
        try {
            const response = await chat.sendMessage(message);
            return response?.response?.text() || "Sem resposta do Gemini.";
        } catch (error) {
            console.log("\n\n\nErro ao enviar mensagem para o Gemini:", error);
           // return "Erro ao processar sua mensagem.";
        }
    }
}

class ChatbotWhatsappJS {
    constructor(genaiAssistente) {
        this.genaiAssistente = genaiAssistente;
        this.leadData = {}; // Dicionário para armazenar os dados do lead
    }

    async initialize() {
        try {
            const client = await wppconnect.create({ session: "chatbot-session" });
            this.client = client;

            client.onMessage(async (message) => {
                await this.handleMessage(message);
            });
            console.log("\n\nChatbot inicializado :) ");
        } catch (error) {
            console.error("Erro ao inicializar o WhatsApp:", error);
        }
    }
    async handleMessage(message) {
        const sender = message.from;

        if (!this.leadData[sender]) {
            this.leadData[sender] = {
                name: null,
                email: null,
                phone: sender,
                interestLevel: null,
                propertyType: null,
                waitingFor: null,
            };
        }

        const lead = this.leadData[sender];

        if (lead.name && lead.email && lead.propertyType && lead.interestLevel) {
            if (message.body.toLowerCase().includes("quero limpar dados")) {
                this.leadData[sender] = {
                    name: null,
                    email: null,
                    phone: sender,
                    interestLevel: null,
                    propertyType: null,
                    waitingFor: null,
                };
                this.client.sendText(sender, "Dados limpos com sucesso! Podemos começar novamente.");
                return;
            }
             try {
                const chat = await this.genaiAssistente.startChat();
                if (!chat) {
                    this.client.sendText(message.from, "Desculpe, o serviço está temporariamente indisponível.");
                    return;
                }
    
                const prompt = `Mensagem do usuário: ${message.body}. Dados do lead (COMPLETO): ${JSON.stringify(lead)}.`;
                const resposta = await this.genaiAssistente.sendMessage(chat, prompt);
                this.client.sendText(message.from, resposta || "Sem resposta do Gemini.");
            } catch (error) {
                console.error("Erro no processamento:", error);
                this.client.sendText(message.from, "Desculpe, ocorreu um erro interno.");
            }
            return;
        }

        if (!lead.waitingFor) { // Se não estiver esperando nada específico
           try {
                const chat = await this.genaiAssistente.startChat();
                if (!chat) {
                    this.client.sendText(message.from, "Desculpe, o serviço está temporariamente indisponível.");
                    return;
                }
                const prompt = `Mensagem do usuário: ${message.body}. Dados do lead (INCOMPLETO): ${JSON.stringify(lead)}. Responda à pergunta do usuário E, se necessário, inicie a coleta de informações do lead (nome, email, tipo de imóvel e nível de interesse).`;
                const resposta = await this.genaiAssistente.sendMessage(chat, prompt);

                if (resposta.toLowerCase().includes("qual o seu nome?")){
                    lead.waitingFor = "name";
                }
                if (resposta.toLowerCase().includes("qual o seu email?")){
                    lead.waitingFor = "email";
                }
                if (resposta.toLowerCase().includes("qual o tipo de imóvel")){
                    lead.waitingFor = "propertyType";
                }
                 if (resposta.toLowerCase().includes("qual o seu nível de interesse")){
                    lead.waitingFor = "interestLevel";
                }

                this.client.sendText(sender, resposta || "Sem resposta do Gemini.");
            } catch (error) {
                console.error("Erro no processamento:", error);
                this.client.sendText(message.from, "Desculpe, ocorreu um erro interno.");
            }
            return;

        } else {
            switch (lead.waitingFor) {
                case "name":
                     lead.name = message.body;
                    lead.waitingFor = "email";
                    this.client.sendText(sender, `Olá ${lead.name} qual o seu email`);
                    return;
                case "email":
                    lead.email = message.body;
                    lead.waitingFor = "propertyType";
                    this.client.sendText(sender, "Qual o tipo de imóvel?");
                    return;
                case "propertyType":
                    lead.propertyType = message.body;
                    lead.waitingFor = "interestLevel";
                    this.client.sendText(sender, "Qual o nível de interesse (1-5)?");
                    return;
                case "interestLevel":
                    const interestLevel = parseInt(message.body);
                    if (isNaN(interestLevel) || interestLevel < 1 || interestLevel > 5) {
                        this.client.sendText(sender, "Nível inválido. Digite um número entre 1 e 5:");
                        return;
                    }
                    lead.interestLevel = interestLevel;
                    lead.waitingFor = null;
                    this.client.sendText(sender, "Lead realizado com sucesso!");
                     console.log(this.leadData[sender])
                    return;
            }
        }
    }
}

(async () => {
    const assistente = new GenaiAssistente(API_KEY, MODEL_NAME);
    if (!assistente){
        console.log("falha ao criar assistente")
        return;
    }
    const chatbot = new ChatbotWhatsappJS(assistente);
    await chatbot.initialize();
})();